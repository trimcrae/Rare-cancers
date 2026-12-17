"""Replay the aggregate, stage-design and alignment checks. Run without arguments or give raw directory."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from math import comb
from pathlib import Path
from zipfile import ZipFile

D = Path(__file__).resolve().parent


def rows(f):
    with (D / f).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def read(f):
    return json.loads(f.read_bytes())


meta = read(D / "sources.json")
p = "PMC13396634"
n, t, c = "NCT00401388", "NCT02601950", "NCT02601937"
den = [32, 33, 32, 14, 18]
bor = [
    [1, 0, 0, 0, 0],
    [2, 0, 3, 0, 1],
    [9, 12, 15, 5, 11],
    [16, 21, 10, 6, 1],
    [4, 0, 4, 3, 5],
]
deaths = [23, 28, 22, 12, 10]
mort = [9, 2, 5, 3, 2]


def pmf(i, n, p):
    return comb(n, i) * p**i * (1 - p) ** (n - i)


def design(p, start, needed):
    stop = sum(pmf(i, 15, p) for i in range(start))
    reject = sum(
        pmf(i, 15, p) * pmf(j, 15, p)
        for i in range(start, 16)
        for j in range(16)
        if i + j >= needed
    )
    fixed = sum(pmf(i, 30, p) for i in range(needed, 31))
    return round(stop, 3), round(reject, 6), round(fixed, 6)


def exact(success, total):
    # Equal-tailed Clopper-Pearson limits by binomial tail inversion.
    def bound(first, target):
        lo, hi = 0.0, 1.0
        for _ in range(65):
            mid = (hi + lo) / 2
            if sum(pmf(j, total, mid) for j in range(first, total + 1)) < target:
                lo = mid
            else:
                hi = mid
        return 100 * (lo + hi) / 2

    return (
        0.0 if not success else bound(success, 0.025),
        100.0 if success == total else bound(success + 1, 0.975),
    )


def audit():
    # Probability of an early stop, success under stated interim rule, success ignoring it.
    for p, cut, need, answer in [
        (0.05, 1, 5, (0.463, 0.015351, 0.015636)),
        (0.20, 1, 5, (0.035, 0.738988, 0.744767)),
        (0.15, 2, 9, (0.319, 0.027630, 0.027778)),
        (0.35, 2, 9, (0.014, 0.773810, 0.775304)),
    ]:
        assert design(p, cut, need) == answer
    assert sum(den) == 129 and [sum(r) for r in zip(*bor)] == den
    assert [round(v, 1) for v in exact(3, 32)] == [2.0, 25.0]
    assert [round(v, 1) for v in exact(5, 33)] == [5.1, 31.9]
    assert (sum(deaths), sum(mort)) == (95, 21)
    assert [round(100 * x / 32) for x in (1, 23, 8, 30)] == [3, 72, 25, 94]
    assert [
        sum(r)
        for r in [
            [21, 3, 6, 1, 1],
            [26, 5, 1, 1],
            [22, 4, 3, 1, 1, 1],
            [11, 2, 1],
            [7, 5, 1, 2, 1, 1, 1],
        ]
    ] == den
    # Manual symbol transcription Fig 1C, where '-' is an unmarked bar
    m = "D" * 8 + "S-SSDD" + "S" * 11 + "PSPP"
    assert (
        len(m) == 29
        and m[14] == m[22] == "S"
        and [m.count(a) for a in "PSD-"] == [3, 15, 10, 1]
    )
    j = rows("intake.csv")
    assert len(j) == len({r["identifier"] for r in j}) == 242
    assert all(
        r["file"] in meta["items"] and r["identifier"] in meta["identifiers"] for r in j
    )
    checks = rows("checks.csv")
    assert all(
        r["id"] == f"perifosine-{i:02d}" and all(r.values())
        for i, r in enumerate(checks, 1)
    )
    assert {r["area"] for r in rows("coverage.csv")} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert sum(r["path"] == "forward" for r in rows("passages.csv")) == 8
    print(
        "Replay passed",
        len(checks),
        "checks,",
        len(j),
        "discovery identities, mixed cohort mortality 22 vs 5, nominal two-stage power 73.899%",
    )


def values(k, g):
    return [
        m
        for a in k["classes"]
        for b in a["categories"]
        for m in b.get("measurements", [])
        if m["groupId"] == g
    ]


def flow(d):
    return [
        [int(y["numSubjects"]) for y in s["milestones"][0]["achievements"]]
        for s in d["participantFlowModule"]["periods"]
    ]


def nums(a):
    return [float(v) for v in re.findall(r"\d+(?:\.\d+)?", a)]


def replay(R):
    import fitz

    for k, v in meta["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((R / k).read_bytes()).hexdigest() == v["sha256"], k
    assert read(R / "updates")["message"]["total-results"] == 0
    assert [read(R / k)["hitCount"] for k in ["ep0", "ep1", "eptaz", "jped"]] == [
        17,
        58,
        164,
        9,
    ]
    assert "Approval is withdrawn as of June 22, 2026." in (R / "fedtxt").read_text()
    a = read(R / n)
    assert a == read(R / "perias") and not a["hasResults"]
    assert a["protocolSection"]["designModule"]["enrollmentInfo"] == {
        "count": 72,
        "type": "ACTUAL",
    }
    assert "prior to 9/1/2006" in read(R / "cro1")["message"]["abstract"]
    assert "NCT02601937" in read(R / "chi")["message"]["abstract"]
    assert "Cohorts 5 and 6" in read(R / "asco60")["message"]["abstract"]
    assert "NCT02601950" in read(R / "asco60")["message"]["abstract"]
    assert [sum(g) for g in flow(read(R / c)["resultsSection"])] == [46, 63]
    z = read(R / t)["resultsSection"]
    assert flow(z) == [[32, 33, 32, 14, 62, 69, 18, 7]]
    idx = [0, 1, 2, 3, 6]
    ae = z["adverseEventsModule"]
    assert "All-cause mortality" in ae["timeFrame"] and "5.75 years" in ae["timeFrame"]
    assert [ae["eventGroups"][j]["deathsNumAffected"] for j in idx] == mort
    assert [ae["eventGroups"][j]["seriousNumAffected"] for j in idx] == [
        18,
        13,
        11,
        8,
        7,
    ]
    for typ in ["seriousEvents", "otherEvents"]:
        for e in ae[typ]:
            for v in e["stats"]:
                if v["groupId"] == "EG002":
                    assert 0 <= v["numAffected"] <= v["numAtRisk"] == 32
    xml = ET.parse(R / p)

    def txt(q):
        return " ".join("".join(q.itertext()).split())

    prose = txt(xml.getroot())
    for q in [
        "at least 18 years",
        "censored at the time of progression",
        "type II error rate of 0.2",
        "Source data are not provided",
        "129 patients across 28 sites in 8 countries",
    ]:
        assert q in prose, q
    tables = [
        [[txt(cell) for cell in r] for r in tab.findall(".//tr")]
        for tab in xml.findall(".//table-wrap")
    ]
    x, y, w = tables
    assert [nums(q) for q in x[-1][1:]][1::4] == [[1, 0, 11], [1, 0, 4]]
    mismatch = []
    for k, tab in enumerate(tables, 1):
        for i, r in enumerate(tab):
            if len(r) < 6 or not any(
                re.fullmatch(r"\d+ \(\d+\)[a-z]?", cell) for cell in r[1:]
            ):
                continue
            vs = [nums(q) or [0] for q in r[1:]]
            if len(vs) == 6:
                assert sum(a[0] for a in vs[:-1]) == vs[-1][0], (k, i, r)
            for j, (v, d) in enumerate(zip(vs, den + [129])):
                if len(v) == 2 and abs(v[0] * 100 / d - v[1]) > 1:
                    mismatch.append((k, i, j))
    assert mismatch == [(1, 20, 0), (1, 21, 0), (1, 22, 0), (1, 22, 2)], mismatch

    def counts(i):
        return [nums(m)[0] for m in y[i][1:]]

    for i in (5, 8, 12, 16, 24, 40):
        end = {5: 7, 8: 11, 12: 15, 16: 19, 24: 29, 40: 43}[i]
        assert [sum(nums(r[h])[0] for r in x[i:end]) for h in range(1, 7)] == den + [
            129
        ]
    for j, (suc, total) in enumerate(zip(counts(8), den)):
        assert all(
            abs(a - b) < 0.51 for a, b in zip(exact(int(suc), total), nums(y[9][j + 1]))
        )
    assert [counts(i) for i in range(3, 8)] == bor and counts(21) == deaths
    assert counts(11) == [sum(s) for s in zip(counts(12), counts(13))]
    assert counts(8) == [sum(s) for s in zip(*bor[:2])]
    assert [nums(r[-1])[0] for r in w[-5:]] == [13, 57, 2, 28, 6]
    ob = z["outcomeMeasuresModule"]["outcomeMeasures"]
    for j, k in enumerate(idx):
        for i, start, how in [(4, 14, 1), (5, 17, 3), (6, 22, 1), (7, 24, 3)]:
            assert len(values(ob[i], f"OG{k:03d}")) == how
            for off, v in enumerate(values(ob[i], f"OG{k:03d}")):
                assert off < how
                a = nums(y[start + off][j + 1])
                b = [
                    float(v[name])
                    for name in ["value", "lowerLimit", "upperLimit"][: len(a)]
                ]
                assert a == b, (k, i, a, b)
        dcr = values(ob[8], f"OG{k:03d}")[2]["value"]
        assert abs(float(dcr) - 100 * counts(27)[j] / den[j]) <= 0.051
    assert [float(values(ob[i], "OG002")[0]["value"]) for i in [3, 4, 6]] == [
        80.1,
        15.7,
        37.9,
    ]
    assert values(ob[0], "OG001")[0]["value"] == "9.4"
    assert values(ob[1], "OG000")[0]["value"] == "15.2"
    with ZipFile(next(R.glob("*MOESM1_ESM.docx"))) as archive:
        assert not any(
            "embeddings/" in k or k.endswith("xlsx") for k in archive.namelist()
        )
        assert "Supplementary Note 3" in "".join(
            ET.fromstring(archive.read("word/document.xml")).itertext()
        )
    with fitz.open(R / (p + ".1.pdf")) as doc:
        page = doc[3]
        xx = [
            s["origin"][0]
            for a in page.get_text("dict")["blocks"]
            for line in a.get("lines", [])
            for s in line["spans"]
            if "extraskeletal myxoid" in s["text"].lower()
        ]
        assert len(xx) == 2 and [round((u - 15) * 5) for u in xx] == [941, 1166], xx
        img = page.get_pixmap(
            matrix=fitz.Matrix(5, 5), clip=fitz.Rect(15, 343, 310, 668)
        )
        for u, v, h in [(937, 397, 406), (1159, 428, 418)]:
            for y0 in [v, 1222]:
                r, g, b = img.pixel(u, y0)
                assert r > 210 and g < 175 and b < 120
            assert all(175 < x < 230 for x in img.pixel(u, h))
    print(
        "Source hashes, figure alignment, table arithmetic, registry and file checks passed"
    )


if __name__ == "__main__":
    audit()
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]))
