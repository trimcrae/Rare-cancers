"""Verify derived aggregates offline or replay the source comparisons with the receipt cache."""

import csv
import hashlib
import json
import sys
from collections import Counter
from math import comb, erfc, exp
from pathlib import Path
from statistics import median

base = Path(__file__).resolve().parent
design = [(1006, 1007), (6, 7, 8), (494, 495, 496), (825, 826, 828)]
printed = [(62.6, 63.9), (100, 81, 81.5), (100, 82.6, 81.5), (100, 72.8, 83.6)]


def rows(file):
    with (base / file).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def fisher(a, b, n=677, m=369):
    k = a + b
    w = [comb(n, i) * comb(m, k - i) if k - i <= m else 0 for i in range(min(k, n) + 1)]
    return sum(i for i in w if i <= w[a]) / sum(w)


def landmarks(e, c, t):
    n = e.total() + c.total()
    y = 1
    for x in sorted(e + c):
        if x > t:
            break
        y *= 1 - e[x] / n
        n -= e[x] + c[x]
    return round(100 * y, 3), n


def curves(raw):
    import fitz
    import numpy as np

    outputs = {}
    delta = []
    for key in ("s004.pdf", "s010.pdf"):
        with fitz.open(raw / key) as d:
            v = d[0].get_drawings()
        for k, (i, j) in enumerate(
            [(2, 6), (490, 494), (821, 825)] if key == "s004.pdf" else [(2, 6)]
        ):
            a, b = v[i]["rect"], v[i + 2]["rect"]

            def tick(x, a=a, b=b):
                f = (x - a.x0) / b.width * 480
                delta.append(abs(f - round(f)))
                return round(f)

            limits = [489, 820, 988] if key == "s004.pdf" else [487]
            for m in [j, j + 1, j + 2 + (k == 2)] if key == "s004.pdf" else [6, 7]:
                col = v[m]["color"]
                c = Counter(
                    tick((w["rect"].x0 + w["rect"].x1) / 2)
                    for w in v[i : limits[k]]
                    if w["type"] == "fs"
                    and (w["color"] == col or m == 496 and w["color"][1] > 0.56)
                )
                levels = {0: 1}
                for _, _, r in v[m]["items"]:
                    levels[tick(r.x)] = 1 - (r.y - a.y0) / a.height
                drops = {
                    t: (prev, y)
                    for (t, y), prev in zip(list(levels.items())[1:], levels.values())
                    if y < prev
                }
                for terminal in range(1, 7) if min(levels.values()) < 0.0001 else [1]:
                    events = Counter()
                    for t in sorted(drops, reverse=True):
                        prev, y = drops[t]
                        n = sum(a for b, a in c.items() if b >= t) + events.total()
                        events[t] = (
                            round(n * (prev / y - 1)) if y > 0.0001 else terminal
                        )
                    n = c.total() + events.total()
                    times = events + c
                    errors = []
                    km = 1
                    for t in sorted(times):
                        if n == 0:
                            break
                        km *= 1 - events[t] / n
                        n -= times[t]
                        if t in levels:
                            errors.append(abs(km - levels[t]))
                    assert (max(errors) < 0.00038) == (
                        terminal == 1 or (m == 494 and terminal == 4)
                    )
                    if terminal == 1:
                        mid = m if key == "s004.pdf" else m + 1000
                        outputs[mid] = (events, c)
                        cut = 360 if mid > 1000 else 180
                        plateau = levels[max(t for t in levels if t <= cut)]
                        assert abs(100 * plateau - landmarks(events, c, cut)[0]) < 0.04
    for typ in [0, 1]:
        for combi in [
            (1006, 494, 495, 496),
            (1007, 825, 826, 828),
            (6, 494, 825),
            (7, 495, 826),
            (8, 496, 828),
        ]:
            assert outputs[combi[0]][typ] == sum(
                (outputs[m][typ] for m in combi[1:]), Counter()
            )
    for z, p_expected in zip(design, [0.802, 0.3815, 0.98634, 0.07374]):
        groups = [outputs[m] for m in z]
        total = sum((e + c for e, c in groups), Counter())
        if z == design[0]:
            assert (min(total), median(list(total.elements())), max(total)) == (
                16,
                132.5,
                424,
            )
        w = len(z)
        obs = np.zeros(w)
        v = np.zeros((w, w))
        for t in sorted(total):
            n = np.array(
                [sum(a for b, a in (e + c).items() if b >= t) for e, c in groups]
            )
            d = np.array([e[t] for e, c in groups])
            p = n / n.sum()
            obs += d - d.sum() * p
            v += (
                (np.diag(p) - np.outer(p, p))
                * d.sum()
                * ((n.sum() - d.sum()) / (n.sum() - 1) if n.sum() > 1 else 1)
            )
        x = obs[:-1] @ np.linalg.solve(v[:-1, :-1], obs[:-1])
        q = exp(-x / 2) if w == 3 else erfc((x / 2) ** 0.5)
        assert abs(q - p_expected) < 0.0001
    for t in range(165, 196):
        assert any(
            abs(landmarks(*outputs[m], t)[0] - y) > 0.10
            for group, claims in zip(design[1:], printed[1:])
            for m, y in zip(group, claims)
        )
    assert max(delta) < 0.21
    return outputs


def bars(raw):
    import fitz

    with fitz.open(raw / "s008.pdf") as doc:
        v = doc[0].get_drawings()
    result = []
    for axis, start, cases, scale in [
        (3, 2, 1046, 40),
        (28, 27, 677, 40),
        (17, 16, 369, 40),
        (67, 59, 1046, 25),
        (56, 48, 677, 25),
        (45, 44, 369, 25),
    ]:
        rects = sorted(
            [r for i in range(start, axis) for ty, r, _ in v[i]["items"] if ty == "re"],
            key=lambda r: r.x0,
        )
        points = [
            round(cases * scale * 0.01 * r.height / v[axis]["rect"].height)
            for r in rects
        ]
        result.append(points)
    return result


def source_checks(raw, book):
    from zipfile import ZipFile

    import openpyxl
    from lxml import etree as E

    for k, v in book["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k

    def txt(e):
        return " ".join("".join(e.itertext()).split())

    def doc(k):
        with ZipFile(raw / k) as z:
            d = E.fromstring(z.read("word/document.xml"))
        return [[txt(cell) for cell in row.iter("{*}tc")] for row in d.iter("{*}tr")]

    def xlsx(k):
        f = openpyxl.load_workbook(raw / k, data_only=True, read_only=True)
        assert len(f.sheetnames) == 1
        return [list(r) for r in f.active.values]

    def j(k):
        return json.loads((raw / k).read_text())

    assert not E.parse(raw / "linkmeta").xpath("//CommentsCorrections") and not j("cr")[
        "message"
    ].get("update-to")
    assert (
        j("opcites")["meta"]["count"] == j("ep")["hitCount"] == 0
        and j("oc") == j("sem")["data"] == []
    )
    article = E.parse(raw / "PMC12775561")
    assert len(article.xpath("//ref")) == 47
    assert len(article.xpath("//supplementary-material")) == 11
    # Specific supporting and limiting passages in earlier reports.
    support = {
        "PMC9200814": ["789 (10.5%)", "these changes were not confirmed"],
        "PMC5503611": ["sixteen (16%) received therapy directed by molecular profile"],
        "PMC9746060": ["0.0320", "51 (12.2%)"],
        "PMC11724041": [
            "EWSR1-NR3A3",
            "licensed for the treatment of unresectable DFSP",
        ],
        "PMC12320126": ["November 2019 and October 2024", "NR4A3::EWSR1"],
    }
    for key, snippets in support.items():
        passage = txt(E.parse(raw / key).getroot())
        for snippet in snippets:
            assert snippet in passage, (key, snippet)
    for number, ref in enumerate(article.xpath("//ref"), 1):
        target = rows("references.csv")[number - 1]
        assert (ref.findtext(".//pub-id[@pub-id-type='pmid']") or "NA") == target[
            "pmid"
        ]
    assert not E.parse(raw / "ukmeta").xpath("//CommentsCorrections")
    assert not j("ukcr")["message"].get("update-to")
    body = txt(article.find("body"))
    for phrase in [
        "10 of 231 patients, 4.3%",
        "7 of 464 patients, 1.5%",
        "4.3% vs. 2.6%, p = 0.03",
        "12 of 464 patients (2.6%)",
        "(p = 0.25)",
        "p = 0.076",
        "407 days",
        "81.5%",
        "83.6%",
    ]:
        assert phrase in body, phrase
    t1, t2, t3, t4 = [
        [[txt(c) for c in r] for r in a.iter("tr")]
        for a in article.xpath("//table-wrap")
    ]
    assert [len(x) for x in (t1, t2, t3, t4)] == [13, 10, 24, 26]
    assert sum(int(r[-1][0]) for r in t1[4:12]) == 11
    assert t1[9][1:3] == ["Synovial sarcoma", "ETV6::NTRK3"]
    assert [tuple(int(c.split()[0]) for c in r[1:3]) for r in t2[1:4] + t2[5:]] == [
        (650, 275),
        (493, 203),
        (488, 105),
        (96, 13),
        (0, 1),
        (139, 169),
        (7, 1),
        (242, 176),
    ]
    assert [(r[2], r[3]) for r in t3[2:] if r[0] == "Alveolar soft part sarcoma"] == [
        ("6 (7)", "0 (3)")
    ]
    assert len({r[0] for r in t4[1:]}) == 25
    assert len({tuple(r[1:5]) for r in t4[1:]}) == 24
    assert sum("ROS1" in r[0] for r in t4[1:]) == 2
    assert all(
        (r[4] == "GenMineTOP") == (r[5] == "RNA‐seq") == (r[6] != "—") for r in t4[1:]
    )
    assert all("extraskeletal" not in r[3].lower() for r in t4[1:])
    s1, s2, s4, s5, s6 = map(
        doc, ["s002.docx", "s001.docx", "s009.docx", "s007.docx", "s006.docx"]
    )
    s3, s7, s8 = map(xlsx, ["s005.xlsx", "s003.xlsx", "s011.xlsx"])
    assert "Adamantinoma" in s1[1] and s1[1][0] == "Soft tissue sarcoma"
    assert "455" in s2[-1][-1]
    assert [r[0] for r in s4[1:]] == list("ABCDEFR")
    for a, b in [(2, 4), (5, 8), (8, 11), (11, 17), (17, 23)]:
        group = s5[a:b]
        assert all(int(r[-3]) + int(r[-2]) == int(r[-1]) for r in group)
        assert [sum(int(r[i]) for r in group) for i in [-3, -2, -1]] == [677, 369, 1046]
    hist = [
        "ULMS",
        "DDLS",
        "LMS",
        "GIST",
        "SARCNOS",
        "ANGS",
        "UPS",
        "SYNS",
        "MPNST",
        "SFT",
        "MFS",
        "INTS",
        "ES_(Soft_tissue)",
        "EPIS",
        "CCS",
        "MRLS",
        "ARMS",
        "EHAE",
        "ERMS",
        "WDLS",
        "PLLS",
        "EMC",
        "PECOMA",
        "ASPS",
        "CIC",
        "PLRMS",
        "MYO",
        "DFSP",
        "DSRCT",
        "NTRK",
        "LGFMS",
        "MGT",
        "SCSRMS",
        "AFH",
        "FIBS",
        "IFS",
        "BCOR",
        "OS",
        "CHS",
        "ES_(Bone)",
        "CHDM",
        "MCHS",
        "ADMA",
        "LGCOS",
        "HGSOS",
        "PAOS",
        "PEOS",
        "PSU",
    ]
    s7 = s7[3:1049]
    assert len(s7) == 1046
    actual = Counter((r[1], r[2][0]) for r in s7)
    assert len(hist) == len(s6) - 2
    for name, row in zip(hist, s6[2:]):
        f, g = (actual[name.replace("_", " "), p] for p in "FG")
        assert [f, g, f + g] == list(map(int, row[-3:])), name
    assert [sum(int(r[-1]) for r in group) for group in [s6[2:39], s6[39:]]] == [
        915,
        131,
    ]
    assert Counter(r[2][0] for r in s7 if r[1] == "EMC" and any(r[3::2])) == {"F": 2}
    assert {g for r in s7 if r[1] == "EMC" for g in r[3::2] if g} == {
        "FANCA",
        "FAS",
        "U2AF1",
    }
    for a, b, num, pair in [
        (4, 36, 324, 1),
        (41, 114, 737, 1),
        (118, 163, 455, 2),
        (166, 166, 5, 0),
        (169, 171, 27, 0),
        (174, 177, 40, 0),
    ]:
        genes = [g.strip() for r in s3[a - 1 : b] for g in r if g]
        assert len(genes) == len(set(genes)) == num
        assert len(set(genes) & {"NR4A3", "EWSR1"}) == pair
        if pair == 1:
            assert "EWSR1" in genes
    s8 = [r for r in s8[3:] if r[3]]
    assert len(s8) == 21 and sum(bool(r[8]) for r in s8) == 15
    assert sum(r[6] == "Pathogenic" for r in s8) == 20
    assert sum(r[6] == "Likely pathogenic" for r in s8) == 1
    assert Counter(r[3] for r in s8) == Counter(
        {
            "TP53": 5,
            "NF1": 5,
            "BRCA2": 3,
            "PMS2": 2,
            "EPCAM": 1,
            "MEN1": 1,
            "PALB2": 1,
            "RB1": 1,
            "SDHB": 1,
            "WT1": 1,
        }
    )
    assert {r[3] for r in s8} <= set(genes)
    af = [r[4] for r in s8 if r[4]]
    assert (len(af), min(af), max(af)) == (19, 0.219, 0.552)
    assert (
        sum(c >= 4 for c in Counter(g for r in s7 for g in set(r[3::2]) if g).values())
        == 56
    )
    bdata = bars(raw)
    for i, p in enumerate(["", "F", "G", "", "F", "G"]):
        group = [r for r in s7 if r[2].startswith(p)]
        data = [r for r in rows("bars.csv") if r["panel"] == chr(65 + i)]
        assert bdata[i] == [int(r["plot_count_approx"]) for r in data]
        if i >= 3:
            continue
        for r in data:
            g = r["gene"]
            n = sum(g in a[3::2] for a in group)
            changes = sum(
                1 + str(v).count(",")
                for a in group
                for x, v in zip(a[3::2], a[4::2])
                if x == g
            )
            assert [n, changes] == [int(r["S7_people"]), int(r["S7_split_changes"])]
    o = curves(raw)
    for r in rows("survival.csv"):
        m = int(r["path_code"])
        e, c = o[m]
        y, n = landmarks(e, c, 360 if m > 1000 else 180)
        assert (y, n, e.total(), c.total()) == (
            float(r["replay_percent"]),
            int(r["observed_beyond"]),
            int(r["deaths"]),
            int(r["censored"]),
        )
        if m < 1000:
            assert landmarks(e, c, 183)[0] == float(r["tick183_percent"])


def verify():
    book = json.loads((base / "sources.json").read_text())
    checks = rows("checks.csv")
    assert len(checks) == 31
    assert list(checks[0]) == [
        "id",
        "report",
        "stream",
        "domain",
        "locator",
        "reported",
        "test",
        "status",
        "reader_guidance",
        "root",
    ]
    for i, r in enumerate(checks, 1):
        assert r["id"] == f"dualpanel-{i:02}" and r["report"] == "10.1111/cas.70214"
        assert r["status"] in {
            "compatible",
            "conditional",
            "conflict_as_printed",
            "unresolved",
        }
        assert r["stream"] in {"primary", "secondary", "mixed_context"}
        assert all(r.values())
    cov = rows("coverage.csv")
    assert list(cov[0]) == ["record", "area", "locator", "assessment", "outcome"]
    assert {r["area"] for r in cov} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "results",
        "linked sources",
    }
    assert all(
        r["record"] == "PMID:41128349" and r["outcome"] in {"Checked", "Unresolved"}
        for r in cov
    )
    refs = rows("references.csv")
    assert [int(r["number"]) for r in refs] == list(range(1, 48))
    assert all("sha256" in book["items"][r["available_source_key"]] for r in refs)
    assert all(r["pmid"] == "NA" or r["pmid"] in book["identifiers"] for r in refs)
    assert [677 - 71 - 464, 369 - 10 - 231] == [142, 128]
    assert 206 + 489 == 464 + 231 == 695 and 8 + 5 + 2 + 7 == 12 + 10 == 22
    assert [round(fisher(a, 10, 464, 231), 5) for a in [7, 12]] == [0.03443, 0.25115]
    assert [round(100 * a / 464, 1) for a in [7, 12]] == [1.5, 2.6]
    assert round(100 * 10 / 231, 1) == 4.3
    assert all(
        fisher(a, b) < 0.001
        for a, b in [(650, 275), (493, 203), (488, 105), (242, 176), (50, 75)]
    )
    for a, b, pa, pb in [
        (650, 275, 96, 74.5),
        (493, 203, 72.8, 55),
        (488, 105, 72.1, 28.5),
        (96, 13, 14.2, 3.5),
        (0, 1, 0, 0.3),
        (139, 169, 20.5, 45.8),
        (7, 1, 1, 0.3),
        (242, 176, 35.7, 47.7),
    ]:
        assert [round(a * 100 / 677, 1), round(b * 100 / 369, 1)] == [pa, pb]
    assert fisher(32, 62, 80, 80) < 0.001 and round(fisher(8, 13), 5) == 0.01846
    assert 65 - 6 + 2 < 62 and 85 - 7 + 2 == 80
    assert all(round(fisher(19, 3, 677 - i, 367 + i), 2) == 0.04 for i in range(3))
    assert [
        round(100 * a / b, 1)
        for a, b in [
            (5, 142),
            (4, 71),
            (2, 103),
            (2, 62),
            (2, 77),
            (2, 73),
            (22, 1044),
            (21, 369),
        ]
    ] == [3.5, 5.6, 1.9, 3.2, 2.6, 2.7, 2.1, 5.7]
    b = rows("bars.csv")
    assert [sum(r["panel"] == k for r in b) for k in "ABCDEF"] == [10, 13, 7, 23, 26, 9]
    assert [
        r["gene"] for r in b[:30] if r["plot_count_approx"] != r["S7_split_changes"]
    ] == ["TP53", "TP53"]
    assert round(100 * 69 / 677, 1) == 10.2 and round(100 * 99 / 677, 1) == 14.6
    s = rows("survival.csv")
    assert [int(r["path_code"]) for r in s] == [a for group in design for a in group]
    assert [float(r["printed_percent"]) for r in s] == [
        a for group in printed for a in group
    ]
    assert [
        r["path_code"]
        for r in s
        if abs(float(r["replay_percent"]) - float(r["printed_percent"])) > 0.1
    ] == ["8", "496"]
    for k in ["deaths", "censored"]:
        a = [int(r[k]) for r in s]
        assert a[0] == sum(a[5:8]) and a[1] == sum(a[8:])
        assert a[2:5] == [x + y for x, y in zip(a[5:8], a[8:])]
    assert [int(r["deaths"]) + int(r["censored"]) for r in s] == [
        389,
        185,
        22,
        160,
        392,
        12,
        134,
        243,
        10,
        26,
        149,
    ]
    if len(sys.argv) > 1:
        source_checks(Path(sys.argv[1]), book)
        print(
            "Hashes, article, supplemental workbooks, tables, vector bars and survival traces verified."
        )
    print(
        f"{len(checks)} checks, {len(cov)} coverage rows, 47 references, 88 bars and 11 survival curves. Human review pending."
    )


if __name__ == "__main__":
    verify()
