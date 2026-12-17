"""Reconcile the Kawai 2022 HAL03T report. The optional second pass needs original receipts and PyMuPDF."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from decimal import ROUND_HALF_UP, Decimal
from math import ceil, erfc, log, sqrt
from pathlib import Path
from zipfile import ZipFile

here = Path(__file__).resolve().parent
doi = "10.1186/s12885-022-09527-y"


def read(key):
    with (here / (key + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def norm(node):
    return " ".join("".join(node.itertext()).split())


def pct(a, b):
    return float(
        (Decimal(a) * 100 / b).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    )


def counts(vals, n=254):
    return [[x for x in range(n + 1) if pct(x, n) == v] for v in vals]


def two_groups(a, b):
    p = (a + b) / 254
    d = abs(a / 146 - b / 108)
    # Equivalent two-sided score and one-df Pearson tests, no continuity correction.
    return round(d * 100, 2), round(
        erfc(d / sqrt(2 * p * (1 - p) * (1 / 146 + 1 / 108))), 3
    )


def pooled(n, total, a, b, c, d):
    # Sample SD from within- and between-group components.
    m = total - n
    return (
        (n * a + m * c) / total,
        sqrt(
            ((n - 1) * b * b + (m - 1) * d * d + (a - c) ** 2 * n * m / total)
            / (total - 1)
        ),
    )


def summary_check():
    # Algebraic witnesses inside rounding bins, not imputed patient histories.
    for n, total, means_sd, expected, places in [
        (
            146,
            254,
            [7381 / 146, 11.08, 7688 / 108, 5.18],
            [50.6, 11.1, 71.2, 5.2, 59.3, 13.6],
            1,
        ),
        (
            135,
            238,
            [3.568, 3.593, 4.738, 5.543],
            [3.57, 3.59, 4.74, 5.54, 4.07, 4.57],
            2,
        ),
        (146, 254, [695 / 146, 4.2, 536 / 108, 4.2], [4.8, 4.2, 5, 4.2, 4.8, 4.2], 1),
        (146, 254, [0.71, 0.19, 0.65, 0.21], [0.71, 0.19, 0.65, 0.21, 0.68, 0.20], 2),
        (146, 254, [0.76, 0.20, 0.69, 0.22], [0.76, 0.20, 0.69, 0.22, 0.73, 0.21], 2),
    ]:
        combined = pooled(n, total, *means_sd)
        assert [round(x, places) for x in [*means_sd, *combined]] == expected
    # Explore every possible split among those with known diagnosis times.
    possible = []
    for n in range(238 - 108, 147):
        avg, _ = pooled(n, 238, 3.57, 3.59, 4.74, 5.54)
        _, lo = pooled(n, 238, 3.575, 3.585, 4.735, 5.535)
        _, hi = pooled(n, 238, 3.565, 3.595, 4.745, 5.545)
        if abs(avg - 4.07) <= 0.010 and lo <= 4.575 and hi >= 4.565:
            possible.append(n)
    assert possible == [135]


def offline():
    assert [row["id"] for row in read("checks")] == [
        f"late-{i:02}" for i in range(1, 36)
    ]
    assert all(x["report"] == doi and all(x.values()) for x in read("checks"))
    assert {x["record"] for x in read("coverage")} == {"PMID:35546669"}
    assert {x["area"] for x in read("coverage")} == {
        "text",
        "figures",
        "tables",
        "results",
        "linked sources",
        "supplements",
    }
    assert [int(r["number"]) for r in read("references")] == list(range(1, 46))
    assert len({x["record"] for x in read("passages")}) == 9
    book = json.loads((here / "sources.json").read_text())
    assert all(
        key in book["items"]
        for r in read("references")
        for key in r["receipts"].split()
    )
    assert all(book["items"][x["receipt"]]["sha256"] for x in read("passages"))
    assert 256 - 1 - 1 == 254 and 254 - 2 == 252 and 252 - 235 == 17
    assert 146 + 108 == 254 and 99 + 114 == 213 and pct(213, 254) == 83.9
    assert [pct(x, 254) for x in (103, 71, 56, 93, 82, 68, 211)] == [
        40.6,
        28.0,
        22.0,
        36.6,
        32.3,
        26.8,
        83.1,
    ]
    assert sum((6, 18, 26, 4, 22)) == 76
    assert [
        round(100 * abs(a / 146 - b / 108), 2)
        for a, b in [(7, 11), (132, 79), (10, 25)]
    ] == [5.39, 17.26, 16.30]
    assert round(0.68 / (2 * 1.4 / 3), 2) == 0.73
    summary_check()
    assert ceil(log(0.05) / log(0.98)) == 149
    assert ceil(150 / 0.95) == 158
    assert [round(100 * (1 - (1 - p) ** 150), 2) for p in [0.02, 0.01]] == [
        95.17,
        77.85,
    ]
    assert [pct(n, 254) for n in [212, 48, 179]] == [83.5, 18.9, 70.5]
    assert counts([8.7, 7.9, 2.4, 1.6, 13.4, 4.3, 1.2, 0.8]) == [
        [x] for x in [22, 20, 6, 4, 34, 11, 3, 2]
    ]
    assert 11 + 11 + 3 + 5 * 2 == 35
    assert two_groups(120, 92) == (2.99, 0.526) and two_groups(103, 76) == (0.18, 0.976)
    assert round((3 / 108) / (2 / 146), 2) == 2.03 and pct(1, 108) == 0.9
    assert 1 + 18 + 81 + 129 + 6 == 235
    assert [pct(n, d) for d in (235, 229) for n in (19, 100)] == [8.1, 42.6, 8.3, 43.7]
    assert (
        110 - 100 == 10
        and sum([19, 14, 13, 12, 6, 5]) - sum([18, 13, 13, 11, 5, 5]) == 4
    )
    assert 40 - 35 == 1 + 1 + 3 and 10 - 4 - 5 == 1
    assert 110 - 69 - (40 - 1) == 2 and 100 - 65 - (35 - 1) == 1
    # With a single at-risk observation a censor contributes no step.
    assert [1 - events / 1 for events in (0, 1)] == [1, 0]
    assert 27.6 > 2 * 12 and 27.6 * 30.44 > 731
    for hr, lo, hi in [(2.01, 1.47, 2.76), (1.60, 1.23, 2.08)]:
        assert 1 < lo < hr < hi and abs(log(hr) - log(lo * hi) / 2) < 0.005
    assert 110 / 252 > 16 / 51 and pct(60, 227) == 26.4
    return book


def tables(doc, i):
    return [
        [norm(c) for c in row]
        for row in doc.findall(".//table-wrap")[i - 1].findall(".//tr")
    ]


def check_groups(doc):
    exceptions = []
    for i, ids in [
        (
            1,
            [
                1,
                *range(6, 11),
                *range(15, 28),
                *range(29, 43),
                *range(45, 52),
                *range(53, 58),
            ],
        ),
        (2, range(2, 6)),
        (5, [2, *range(4, 10), *range(11, 16), *range(17, 22)]),
    ]:
        rows = tables(doc, i)
        cols = [146, 108, 254] if i != 5 else [146, 146, 108, 108, 254, 254]
        results = {}
        for j in ids:
            a = []
            for cell, d in zip(rows[j][1:], cols, strict=True):
                if cell == "–":
                    assert (i, j) == (5, 13)
                    a.append(None)
                    continue
                vals = cell.replace(")", "").split(" (")
                n = int(vals[0])
                if pct(n, d) != (float(vals[1]) if len(vals) > 1 else 0):
                    exceptions.append((i, j, d, n, cell))
                a.append(n)
            results[j] = a
            if i == 5:
                assert a[0] + a[2] == a[4] and a[4] >= 8
                if a[1] is not None:
                    assert a[1] + a[3] == a[5] and all(
                        a[k] >= a[k + 1] for k in [0, 2, 4]
                    )
            else:
                assert a[0] + a[1] == a[2]
        if i == 1:
            for group in [range(6, 11), [29, 30, *range(36, 43)], range(45, 52)]:
                assert [sum(results[j][k] for j in group) for k in range(3)] == cols
            assert [
                sum(results[j][k] for j in range(31, 36)) for k in range(3)
            ] == results[30]
            for k in range(3):
                n = sum(results[j][k] for j in range(45, 51))
                assert (
                    results[45][k] + results[46][k]
                    < n / 2
                    < sum(results[j][k] for j in range(45, 48))
                )
            assert rows[12][1:] == ["3.57 ± 3.59", "4.74 ± 5.54", "4.07 ± 4.57"]
        if i == 2:
            assert [sum(r[k] for r in results.values()) for k in range(3)] == cols
        if i == 5:
            assert results[2] == [120, 103, 92, 76, 212, 179]
            for col, expect in [(0, [9]), (1, [9, 11, 20])]:
                assert [
                    k
                    for k, v in results.items()
                    if v[col] and v[col + 2] / 108 > 2 * v[col] / 146
                ] == expect
    assert exceptions == [(5, 12, 108, 1, "1 (1.0)")]


def check_intervals(cell):
    estimate, interval = cell.rstrip(")").split(" (")
    if interval.replace("–", "").strip() == "":
        return
    lo, hi = interval.split("–", 1)
    if estimate != "not reached":
        assert float(lo) <= float(estimate)
        if hi.strip() not in ["–", "not reached"]:
            assert float(estimate) <= float(hi)
    else:
        assert hi == "not reached"


def check_outcomes(doc, attach):
    t = tables(doc, 3)
    r = tables(doc, 4)
    with ZipFile(attach) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    assert "fewer than 5 patients" in norm(root)
    extra = [[norm(c) for c in tr.findall("{*}tc")] for tr in root.findall(".//{*}tr")][
        2:
    ]
    assert len(extra) == 28 and len(r) == 18 and len(t) == 17
    for y in t[1:]:
        for v in y[2:]:
            check_intervals(v)
    assert [x[0] for x in r[2:]] == [x[0] for x in t[1:]]
    assert t[7] == ["Myxoid", "12", "27.6 (4.1–27.6)", "5.0 (1.0–12.0)"]
    assert t[5][0] == "Liposarcoma" and t[8][3].startswith("9.9")
    assert t[9][1] == r[10][1] == "3"
    assert [int(y[1]) for y in t[1:4]] == [252, 142, 110]
    assert int(t[2][1]) == sum(int(v[1]) for v in t[4:6])
    assert all(
        int(surv[1]) >= int(resp[1]) for surv, resp in zip(t[1:], r[2:], strict=True)
    )
    abstract = norm(doc.find(".//abstract"))
    results = norm(doc.find(".//body/sec/sec[title='Effectiveness']"))
    for y in t[1:4]:
        for v in y[2:]:
            assert v in abstract and v in results
    assert [int(v) for v in r[2][1:8]] == [235, 1, 18, 81, 47, 129, 6]
    assert (t[2][1], r[3][1], t[3][1], r[4][1]) == ("142", "135", "110", "100")
    assert int(t[5][1]) == sum(int(v[1]) for v in t[6:11]) == 69
    for row in r[2:] + extra:
        if row[1] == "–":
            assert row[1:10] == ["–"] * 9
            continue
        n, cr, pr, sd, long, pd, ne = map(int, row[1:8])
        assert cr + pr + sd + pd + ne == n and long <= sd
        assert [pct(cr + pr, n), pct(cr + pr + sd, n)] == list(map(float, row[8:10]))
    assert sum(row[1] != "–" for row in extra) == 25
    assert extra[8][0] == "Extraskeletal myxoid chondrosarcoma" and extra[8][1:] == [
        "1",
        "0",
        "0",
        "1",
        "1",
        "0",
        "0",
        "0.0",
        "100.0",
        "1",
        "8.0 (– – –)",
    ]
    assert (
        extra[19][0] == t[11][0] == r[12][0] == "Undifferentiated pleomorphic sarcoma"
    )
    assert (t[11][1], r[12][1], extra[19][1], extra[19][6], extra[19][10]) == (
        "19",
        "18",
        "1",
        "1",
        "1",
    )
    for y in extra:
        check_intervals(y[11])
    assert [j for j, y in enumerate(extra, 1) if y[1] != y[10]] == [6, 8, 26, 27, 28]
    assert sum(int(y[10]) for y in extra) == 40
    assert sum(int(y[1]) for y in t[11:]) == 69
    for j in range(1, 8):

        def total(rows, j=j):
            return sum(int(x[j]) for x in rows if x[j] != "–")

        assert int(r[2][j]) == total(r[3:5])
        assert int(r[3][j]) == total(r[5:7])
        assert int(r[6][j]) == total(r[7:12])
        assert int(r[4][j]) == total(r[12:]) + total(extra)
    main = t[4:6] + t[11:]
    for j, max_label in [(2, "Liposarcoma"), (3, "Myxofibrosarcoma")]:
        ordered = sorted(main, key=lambda row, j=j: float(row[j].split()[0]))
        assert ordered[-1][0] == max_label and {x[0] for x in ordered[:2]} == {
            t[14][0],
            t[15][0],
        }


def verify(folder, book):
    import pymupdf

    def js(k):
        return json.loads((folder / k).read_text())

    for key, entry in book["items"].items():
        if entry.get("sha256"):
            assert (
                hashlib.sha256((folder / key).read_bytes()).hexdigest()
                == entry["sha256"]
            ), key
    doc = ET.parse(folder / "PMC9092704")
    prior = ET.parse(folder / "PMC6886464")
    assert doi in [norm(x) for x in doc.findall(".//article-id")]
    body = norm(doc.find("body"))
    assert (
        "maximum follow-up of 2 years" in body
        and "up to 2 years after treatment initiation" in body
    )
    assert "time from initiation of eribulin treatment to death from any cause" in body
    assert "maximum of 2 years" in norm(prior.find("body"))
    assert len(doc.findall(".//fig")) == 1
    assert (
        len(
            [
                y
                for y in ET.parse(folder / "9092704list").findall(".//{*}Key")
                if norm(y).endswith(".docx")
            ]
        )
        == 1
    )
    assert (folder / "fig1").read_bytes().startswith(b"\xff\xd8")
    pdf = pymupdf.open(folder / "9092704pdf", filetype="pdf")
    assert len(pdf) == 11

    def compact(n):
        return "".join(pdf[n - 1].get_text().split())

    assert (
        "27.6(4.1–27.6)" in compact(7)
        and "Stomatitis" in compact(8)
        and "1(1.0)" in compact(8)
    )
    assert "maximumfollow-upof2years" in compact(10)

    def pages(key, indices):
        with pymupdf.open(folder / key, filetype="pdf") as f:
            return "".join("".join(f[k].get_text().split()) for k in indices)

    ja = pages("interview", [26, 27])
    assert all(
        needle in ja
        for needle in [
            "212／254",
            "18.9％",
            "13.4％",
            "10.8ヵ月",
            "12.7ヵ月",
            "20.8ヵ月",
            "8.1ヵ月",
            "11.7ヵ月",
            "4.5ヵ月",
        ]
    )
    assert "骨外性粘液性軟骨肉腫対象外対象外" in pages("guide", [4])
    assert "160例" in pages("rmp", [17, 18])
    assert "unresectableormetastaticliposarcoma" in pages("hal", [0, 1, 2]).lower()
    check_groups(doc)
    check_outcomes(doc, folder / "supp")
    reg = js("ctg")["protocolSection"]
    assert reg["designModule"]["enrollmentInfo"] == {"type": "ACTUAL", "count": 256}
    assert "Adverse Events" in reg["outcomesModule"]["primaryOutcomes"][0]["measure"]
    assert (
        "Survival Rate at Year 2"
        == reg["outcomesModule"]["secondaryOutcomes"][0]["measure"]
    )
    assert not js("ctg")["hasResults"]
    severe = js("phase2")["resultsSection"]["adverseEventsModule"]["seriousEvents"]
    for term in ["Streptococcal infection", "Infectious pleural effusion"]:
        cell = next(x["stats"][0] for x in severe if x["term"] == term)
        assert (cell["numAffected"], cell["numAtRisk"]) == (1, 51)
    pal = js("pal")["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
    assert pal[1]["classes"][0]["categories"][0]["measurements"][1]["value"] == "12.6"
    assert pal[2]["denoms"][0]["counts"][1]["value"] == "246"
    assert [
        r["categories"][0]["measurements"][1]["value"]
        for r in pal[2]["classes"]
        if r["title"].startswith("PR,")
    ] == ["11", "23"]
    assert js("9092704updates")["message"]["total-results"] == 0
    assert not js("9092704cr")["message"].get("update-to")
    assert not ET.parse(folder / "pms").findall(".//CommentsCorrections")
    refs = {
        norm(z.find(".//PMID")): z
        for z in ET.parse(folder / "refs").findall(".//PubmedArticle")
    }
    for ref, row in zip(doc.findall(".//ref"), read("references"), strict=True):
        pm = ref.find('.//pub-id[@pub-id-type="pmid"]')
        if pm is None:
            continue
        x = refs[norm(pm)]
        assert norm(pm) in row["link"]
        v = ref.find('.//pub-id[@pub-id-type="doi"]')
        if v is not None:
            assert (
                norm(
                    x.find('./PubmedData/ArticleIdList/ArticleId[@IdType="doi"]')
                ).lower()
                == norm(v).lower()
            )
    assert set(js("9092704citing")["linksets"][0]["linksetdbs"][0]["links"]) == {
        r["record"][5:] for r in read("passages")
    }
    for x in read("passages"):
        path = folder / x["receipt"]
        if x["receipt"].startswith("PMC"):
            article = ET.parse(path)
            ref = next(y for y in article.findall(".//ref") if doi in norm(y))
            assert any(
                y.get("rid") == ref.get("id") for y in article.findall(".//body//xref")
            )
    cit = ET.parse(folder / "PMC10450752")
    for k, ttf in enumerate(["2.5", "2.8", "3.2", "3.7"], 7):
        t = cit.find(f'.//table-wrap[@id="T{k}"]')
        assert "M-PFS" in norm(
            t.find(".//thead")
        ) and "median progression-free survival" in norm(t)
        row = next(
            y for y in t.findall(".//tr") if y.find('.//xref[@rid="B94"]') is not None
        )
        assert ttf in [norm(z) for z in row]


if __name__ == "__main__":
    book = offline()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), book)
    print(
        "Kawai 2022 audit passed",
        "with source replay" if len(sys.argv) > 1 else "offline",
    )
