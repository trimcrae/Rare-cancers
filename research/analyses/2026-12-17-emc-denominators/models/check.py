"""Replay source-linked counts. The three confusion matrices are manual transcriptions."""

import csv
import hashlib
import json
import math
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as E

HERE = Path(__file__).resolve().parent
BOOK = json.loads((HERE / "sources.json").read_text())
IDS = [
    "35484289",
    "39899751",
    "43060903",
    "23318907",
    "28708850",
    "31416421",
    "40657459",
    "36995546",
    "38849448",
    "24726063",
    "37058010",
    "36741731",
]


def read(k):
    with (HERE / k).open() as f:
        return list(csv.DictReader(f))


def text(n):
    return " ".join(" ".join(n.itertext()).split())


def cells(t, i):
    return [
        [text(cell) for cell in row]
        for row in t.findall(".//table-wrap")[i - 1].findall(".//tr")
    ]


def sheet(path, num=1):
    with zipfile.ZipFile(path) as w:
        ss = [
            "".join(entry.itertext())
            for entry in E.fromstring(w.read("xl/sharedStrings.xml"))
        ]
        for row in E.fromstring(w.read(f"xl/worksheets/sheet{num}.xml")).findall(
            ".//{*}row"
        ):
            ret = {}
            for c in row.findall("{*}c"):
                val = c.findtext("{*}v")
                if val is not None:
                    ret[c.get("r").rstrip("0123456789")] = (
                        ss[int(val)] if c.get("t") == "s" else val
                    )
            yield ret


def audit_rows():
    checks = read("checks.csv")
    coverage = read("coverage.csv")
    links = read("passages.csv")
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
    assert list(coverage[0]) == ["record", "area", "locator", "assessment", "outcome"]
    assert all(
        all(v.strip() for v in row.values()) for row in checks + coverage + links
    )
    assert [x["id"] for x in checks] == [f"models-{i:02}" for i in range(1, 37)]
    assert {x["report"] for x in checks} == {"pmid:" + p for p in IDS}
    assert {x["status"] for x in checks} == {
        "compatible",
        "conditional",
        "unresolved",
        "conflict_as_printed",
    }
    assert all(
        x["outcome"] in {"Checked", "Unresolved", "Not applicable"} for x in coverage
    )
    assert {x["record"] for x in coverage} == {"PMID:" + p for p in IDS}
    for p in IDS:
        assert {x["area"] for x in coverage if x["record"] == "PMID:" + p} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        }
        assert BOOK["identifiers"][p]["doi"]
    assert len(links) == 14
    assert all(
        x["origin"][5:] in IDS and x["root"] in {r["root"] for r in checks}
        for x in links
    )
    for k, r in BOOK["items"].items():
        assert (
            k == r["key"]
            and r["url"].startswith("https://")
            and len(r["sha256"]) == 64
            and r["checked"]
        )
    print(
        len(checks),
        "checks",
        len(coverage),
        "coverage rows",
        len(links),
        "citation comparisons",
    )


def accuracy():
    matrices = [
        [
            [42, 0, 2, 1, 5],
            [0, 68, 9, 17, 1],
            [1, 0, 37, 12, 0],
            [0, 30, 20, 34, 6],
            [0, 0, 0, 2, 63],
        ],
        [
            [1611, 1, 0, 6, 2],
            [0, 1455, 0, 141, 0],
            [0, 0, 1267, 15, 1],
            [10, 227, 1, 877, 3],
            [8, 0, 1, 32, 1580],
        ],
        [
            [1609, 0, 0, 7, 4],
            [0, 1526, 0, 69, 1],
            [0, 1, 1279, 3, 0],
            [0, 105, 1, 1005, 7],
            [0, 6, 0, 11, 1604],
        ],
    ]
    assert 134217 + 14913 == 149130
    totals = []
    for j, m in enumerate(matrices):
        a = sum(m[0])
        b = sum(r[0] for r in m)
        tp = m[0][0]
        assert [round(v, 3) for v in [tp / a, tp / b, 2 * tp / (a + b)]] == [
            [0.840, 0.977, 0.903],
            [0.994, 0.989, 0.992],
            [0.993, 1, 0.997],
        ][j]
        totals.append((sum(r[i] for i, r in enumerate(m)), sum(map(sum, m))))
    assert totals == [(244, 350), (6790, 7238), (7023, 7238)]
    assert round(100 * (1 - (215 / 7238) / (106 / 350))) == 90
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        x, n = totals[i]
        y, m = totals[j]
        p = (x + y) / (n + m)
        z = abs(x / n - y / m) / math.sqrt(p * (1 - p) * (1 / m + 1 / n))
        assert math.erfc(z / math.sqrt(2)) < 1e-5
    assert round(sum([0.9999, 0.9828, 0.9999, 0.965, 0.9997]) / 5, 4) == 0.9895
    assert round(sum([1, 0.9957, 1, 0.9926, 0.9997]) / 5, 4) == 0.9976


def wilson(x, n):
    p = x / n
    z = 1.96
    return [
        round(
            100
            * (
                p
                + z * z / (2 * n)
                + s * z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
            )
            / (1 + z * z / n),
            1,
        )
        for s in [-1, 1]
    ]


def optical():
    assert 23 - 3 == 13 + 4 + 3 == sum([6, 3, 3, 2, 1, 1, 1, 1, 1, 1]) == 20
    assert 10 + 4 + 3 == 17 and 30 * 7 - 203 == 7
    tp = [5, 7, 13, 13, 13, 12, 13]
    tn = [7, 16, 16, 9, 16, 16, 6]
    assert sum(tp) == 76 and sum(tn) == 86
    for (x, n), ref in zip(
        [(76, 91), (86, 112), (76, 102), (86, 101), (162, 203)],
        [83.5, 76.8, 74.5, 85.1, 79.8],
        strict=True,
    ):
        assert round(100 * x / n, 1) == ref
    assert wilson(76, 91) == [74.6, 89.7] and wilson(86, 112) == [68.2, 83.6]
    assert [round(700 / n, 1) for n in (17, 16)] == [41.2, 43.8]


def lower(x, n):
    lo, hi = 0, 1
    for _ in range(55):
        p = (lo + hi) / 2
        if (
            sum(math.comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(x, n + 1))
            < 0.025
        ):
            lo = p
        else:
            hi = p
    return p


def tail():
    for (x, n), bounds in zip(
        [(28, 44), (30, 44), (34, 44), (41, 52), (43, 52), (47, 52)],
        [
            (0.49, 0.78),
            (0.54, 0.82),
            (0.65, 0.90),
            (0.68, 0.90),
            (0.72, 0.93),
            (0.82, 0.98),
        ],
        strict=True,
    ):
        p = x / n
        assert (
            tuple(round(p + s * 1.96 * math.sqrt(p * (1 - p) / n), 2) for s in (-1, 1))
            == bounds
        )
        exact = round(lower(x, n), 2), round(1 - lower(n - x, n), 2)
        assert exact != bounds
    assert exact == (0.79, 0.97)
    assert sum([3, 1, 0, 0, 1, 0, 0]) == 5
    assert round(47 / 52, 2) == 0.90


def summaries():
    assert sum([22, 20, 7, 7, 3, 3, 3]) == 65
    assert sum([26, 20, 5, 4, 4, 2, 5]) == sum([33, 23, 3, 4, 1, 1, 1]) == 66
    assert 84 + 110 + 69 == 263 and 66 + 7 == 73
    assert 29 + 27 == 56
    assert 16 + 7 + 1 + 2 == 26 and 16 > 7 + 2 and 18 - 15 == 3
    assert sum([9, 8, 4, 4, 1, 2, 1, 3, 1, 2, 1, 1, 2, 3, 2]) == 44
    assert sum([9, 8, 8, 5, 4, 4, 3, 2, 4, 1, 2, 1, 6, 1, 6, 3]) == 67
    assert sum([15, 37, 11, 1, 4, 1, 14, 25, 2]) == 67 + 43 == 110
    assert round(3300 / 64, 1) == 51.6
    assert 6 - 4 == 2 and 200 + 25 == 225
    assert 28 + 4 + 1 + 1 == 34 and 1 + 1 == 2 and 32 + 3 != 36
    assert 8 + 3 + 1 == 12 and 1 / 12 > 0.05
    assert 34 + 43 + 35 + 109 == 221 and 41 + 48 + 67 + 210 == 366
    assert round(7500 / 587, 1) == 12.8 and round(10900 / 221, 1) == 49.3
    assert sum([15, 4, 3, 3, 2, 2, 2, 1, 1, 1]) == 34 and 25 + 8 + 4 == 37
    assert 4 * 0.75 == 3 and 4 * 0.5 == 2


def workbooks(raw):
    r = [
        x
        for x in sheet(raw / "pone.0181339.s001.xlsx")
        if x.get("B") in ["malignant", "benign"]
    ]
    assert len({x["A"] for x in r}) == 40 and Counter(x["E"] for x in r) == {
        "m": 22,
        "f": 18,
    }

    def auc(col, precision):
        def scores(label):
            v = [float(x[col]) for x in r if x["B"] == label]
            return v if precision is None else [round(a, precision) for a in v]

        a = scores("malignant")
        b = scores("benign")
        assert len(a) == 17 and len(b) == 23
        if col == "S":
            assert (
                sum(x <= 57.199 for x in a) == 16 and sum(x > 57.199 for x in b) == 20
            )
        v = sum((x > y) + 0.5 * (x == y) for x in a for y in b) / 391
        return round(max(v, 1 - v), 3)

    assert [auc(k, 4) for k in "KPRTSU"] == [0.616, 0.575, 0.884, 0.847, 0.923, 0.752]
    assert [auc(k, None) for k in "KPRTSU"] == [
        0.616,
        0.570,
        0.882,
        0.847,
        0.923,
        0.752,
    ]
    f = raw / "1756-9966-33-33-S1.xlsx"
    data = list(sheet(f))
    r = [x for x in data if x.get("F") in ("wt", "mut")]
    assert len(r) == len({x["A"] for x in r}) == 343
    assert Counter(x["G"] for x in r) == {"-": 307, "C228T": 33, "C250T": 3}
    assert [x["G"] for x in r if x["B"] == "SS" and x["F"] == "mut"] == ["C250T"]
    assert [sum(x["B"] == k for x in r) for k in ("EMCS", "MPNST", "SS")] == [8, 36, 26]
    assert all(x["F"] == "wt" for x in r if x["B"] == "EMCS")
    assert all("EMCS" not in x.values() for i in (2, 3) for x in sheet(f, i))


def sources(raw):
    for k, r in BOOK["items"].items():
        s = (raw / k).read_bytes()
        assert hashlib.sha256(s).hexdigest() == r["sha256"] and int(r["bytes"]) == len(
            s
        ), k
    ts = []
    for i, p in enumerate(IDS):
        core = json.loads((raw / (p + "core")).read_text())["resultList"]["result"][0]
        assert core["id"] == p and not core.get("commentCorrectionList")
        t = E.parse(raw / core["pmcid"]).getroot()
        assert t.findtext('.//article-id[@pub-id-type="pmid"]') == p
        assert len(t.findall(".//fig")) == [5, 5, 3, 6, 4, 6, 6, 8, 5, 1, 4, 5][i]
        assert (
            len(t.findall(".//table-wrap")) == [0, 5, 2, 3, 5, 1, 0, 3, 4, 3, 2, 5][i]
        )
        ts.append(t)
        for n in t.findall(".//graphic") + t.findall(".//media"):
            assert n.attrib["{http://www.w3.org/1999/xlink}href"] in BOOK["items"]
    txt = [text(t) for t in ts]
    assert "NR4A3 translocation by FISH" in txt[0]
    b = cells(ts[1], 2)
    assert (
        sum(int(r[-1]) for r in b[1:8]) == 65 and sum(int(r[-1]) for r in b[9:]) == 66
    )
    assert b[13][-1] == "4" and "chondrosarcoma" in b[13][0]
    assert "41.2%" in txt[2] and "43.8%" in txt[2] and "retinal profile" in txt[2]
    z = cells(ts[3], 2)[2:]
    assert len(z) == 13
    assert [sum(int(r[j].split()[0]) for r in z) for j in range(1, 7)] == [
        11,
        41,
        9,
        43,
        5,
        47,
    ]
    assert [int(j.split()[0]) for j in z[2][1:]] == [0, 5] * 3
    assert "extraskeletal myxoid chondrosarcomas" in txt[4] and "57.199" in txt[4]
    assert "extraskeletal myxoid chondrosarcomas" in txt[5]
    assert "EMC; n = 3" in txt[6] and "43 cases" in txt[6]
    assert "33/64" in txt[7]
    assert "6/225" in txt[8] and "4/110" in txt[8]
    m = cells(ts[9], 1)
    assert [sum(int(r[j] or 0) for r in m[1:-1]) for j in (1, 2, 4, 5)] == [
        36,
        341,
        33,
        3,
    ]
    assert m[5][-2:] == ["", "1"] and "32 C228T" in txt[9]
    assert "75 (12.7%)" in txt[10]
    assert "extraskeletal myxoid chondrosarcoma" in txt[11].lower()
    assert "40 of the subjects were overlapped" in text(
        E.parse(raw / "PMC6427044").getroot()
    )
    assert re.search(
        "extraskeletal myxoid chondrosarcoma .{0,8}12",
        text(E.parse(raw / "PMC5977181").getroot()),
    )
    for k, n in [("killela2", "3"), ("saito", "0 (1)")]:
        content = " ".join(
            re.sub("<[^>]*>", " ", (raw / k).read_text()).split()
        ).lower()
        assert n in content.split("extraskeletal myxoid chondrosarcoma")[1][:25]
    assert "16 of 26 cases" in text(E.parse(raw / "PMC4015728").getroot())
    assert "all of our successfully tested EMCs" in text(
        E.parse(raw / "PMC3371325").getroot()
    )
    for source_id, targets in [
        ("25148158", {"25763749"}),
        ("25208274", {"25763749"}),
        ("25763749", {"25148158", "25208274"}),
    ]:
        record = json.loads((raw / (source_id + "core")).read_text())["resultList"][
            "result"
        ][0]
        assert {
            n["id"] for n in record["commentCorrectionList"]["commentCorrection"]
        } == targets
    for link in read("passages.csv"):
        p = link["origin"][5:]
        references = json.loads((raw / (p + "cit")).read_text())["citationList"][
            "citation"
        ]
        assert link["citing"][5:] in {r["id"] for r in references}
    workbooks(raw)
    print("Verified", len(BOOK["items"]), "source files")


if __name__ == "__main__":
    audit_rows()
    accuracy()
    optical()
    tail()
    summaries()
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]))
