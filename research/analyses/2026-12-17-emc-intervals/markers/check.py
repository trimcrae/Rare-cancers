"""Offline ledger checks. Optional public source cache enables independent extraction."""

import csv
import hashlib
import io
import json
import math
import sys
import zipfile
from collections import Counter
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET

BASE = Path(__file__).resolve().parent


def readcsv(k):
    with (BASE / (k + ".csv")).open() as f:
        return list(csv.DictReader(f))


def text(e):
    return " ".join("".join(e.itertext()).split())


def exact(a, b, c, d):
    x = [
        math.comb(a + b, j) * math.comb(c + d, a + c - j)
        for j in range(min(a + b, a + c) + 1)
    ]
    return sum(y for y in x if y <= x[a]) / sum(x)


def sheet(path, n=1):
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            shared = [text(e) for e in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        t = ET.fromstring(z.read(f"xl/worksheets/sheet{n}.xml"))
        cells = {}
        formulas = {}
        for c in t.findall(".//{*}c"):
            r = c.get("r")
            v = c.findtext("{*}v", "")
            if c.get("t") == "s":
                v = shared[int(v)]
            if c.get("t") == "inlineStr":
                v = text(c)
            cells[r] = v
            if c.find("{*}f") is not None:
                formula = c.find("{*}f")
                formulas[r] = (formula.text, formula.get("si"))
        return cells, formulas


book = json.loads((BASE / "sources.json").read_text())
checks = readcsv("checks")
cov = readcsv("coverage")
passages = readcsv("passages")
index = readcsv("citations")
ids = {r["record"].split(":")[1] for r in cov}
assert len(ids) == 14
for i in ids:
    assert {r["area"] for r in cov if r["record"] == "PMID:" + i} == {
        "text",
        "results",
        "tables",
        "figures",
        "supplements",
        "linked sources",
    }
    assert book["identifiers"][i]["doi"][16:] in {r["report"] for r in checks}
assert len(checks) == 95
for j, row in enumerate(checks, 1):
    assert len(row) == 10 and all(row.values())
    assert row["id"] == f"markers-{j:02}" and row["root"].startswith("markers-")
    assert row["status"] in [
        "compatible",
        "conditional",
        "unresolved",
        "conflict_as_printed",
    ]
    assert sum(x["locator"].startswith(row["id"] + " ") for x in cov) == 1
assert all(a["outcome"] in ["Checked", "Unresolved", "Not applicable"] for a in cov)
assert {r["pmid"] for r in index} == ids | {"37921028", "28141799", "36316541"}
assert 404 - 383 - 11 == 10 and 28 + 23 + 28 + 12 + 46 == 137
assert math.isclose(0.05 / 22215, 2.25e-6, rel_tol=0.001)
assert round(597.7266453141285 / math.sqrt(7), 2) == 225.92
assert 156 + 344 == 240 + 260 == 500 and 170 / 1500 > 0.1
assert 7 + 5 + 4 + 4 + 3 == 23 and round(100 * 5 / 7) == 71
assert 39 / 16 > 1.8 and round(3 / 82 * 100, 1) == 3.7
assert round(exact(4, 5, 15, 0), 5) == 0.00296
assert round(exact(4, 5, 13, 2), 5) == 0.06056
assert round(exact(5, 1, 5, 25), 5) == 0.00347
assert round(exact(5, 1, 5, 26), 5) == 0.00302
assert 24 + 11 + 5 + 4 + 6 + 5 + 17 == 72 and 49 + 22 == 71
assert [round(100 * a / b, 1) for a, b in [(9, 12), (18, 29), (18, 21), (9, 20)]] == [
    75,
    62.1,
    85.7,
    45,
]
assert [round(100 * a / b) for a, b in [(15, 62), (9, 62), (9, 22), (9, 19)]] == [
    24,
    15,
    41,
    47,
]
assert round(14 / 182 * 100, 1) == 7.7 and round(100 * 124 / 1225, 2) == 10.12
assert round(123 / 1225 * 100, 2) == 10.04
assert round((10.04 + 1.63 + 16.08), 2) == 27.75
assert [round(100 * a / 118, 1) for a in (25, 7, 12)] == [21.2, 5.9, 10.2]
assert 20 + 20 + 3 == 43 and 21 + 18 + 3 == 42
assert 10 + 38 - 7 == 41 and 33 + 73 - 94 == 12


def verify(raw):
    for k, v in book["items"].items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    t = {i: ET.parse(raw / i) for i in ids}

    def tab(i, n=1):
        return [
            [text(x) for x in r]
            for r in t[str(i)].findall(".//table-wrap")[n - 1].findall(".//tr")
        ]

    anchors = {
        "31020999": "170/1500",
        "18855877": "383 were higher",
        "38339014": "1977 reads",
        "33738448": "EWSR1-CREB1",
        "19194275": "lack of strong, diffuse S100",
        "19594492": "positive for CD17",
        "32860002": "3/82 (6.7%)",
        "35650682": "13/15",
        "32411236": "UNALIGNED",
        "22567163": "18 of 21",
        "34367342": "678 genetic alterations",
        "40755265": "14.3%",
        "36288393": "15/62",
        "37643131": "124/1225",
    }
    for i in ids:
        assert anchors[i] in text(t[i].getroot()), i
        assert t[i].findtext('.//article-id[@pub-id-type="pmid"]') == i
        assert (
            t[i].findtext('.//article-id[@pub-id-type="doi"]').lower()
            == json.loads((raw / ("cross" + i)).read_text())["message"]["DOI"].lower()
        )
        for e in t[i].findall(".//graphic") + t[i].findall(".//media"):
            assert e.get("{http://www.w3.org/1999/xlink}href") in book["items"]
    pm = {
        e.findtext("PMID"): e
        for k in ["pub", "pub2", "pub3", "refs", "refs2"]
        for e in ET.parse(raw / k).findall(".//MedlineCitation")
    }
    for i in ids:
        assert (
            pm[i].find('.//CommentsCorrections[@RefType="ErratumIn"]') is not None
        ) == (i == "31020999")
    assert "PRJNA692081" in (raw / "correction").read_text()
    for r in index:
        obj = json.loads((raw / r["receipt"]).read_text())
        assert obj["request"]["id"] == r["pmid"]
        assert (
            obj["hitCount"]
            == int(r["returned_count"])
            == len(obj["citationList"]["citation"])
        )
        for edge in [a for a in passages if a["receipt"] == r["receipt"]]:
            assert edge["body"] in {a["id"] for a in obj["citationList"]["citation"]}
            doc = ET.parse(raw / edge["body"])
            assert doc.find('.//xref[@rid="' + edge["ref"] + '"]') is not None
            assert r["pmid"] in text(doc.find('.//ref[@id="' + edge["ref"] + '"]'))
    b = tab(31020999)[1:]
    h = tab(31020999, 3)[1:]
    assert [a[:2] for a in b] == [a[:2] for a in h]
    assert Counter(a[1] for a in b) == {"EWSR1": 7, "TAF15": 5}
    assert sum(a[2] == "−" for a in h) == 7
    ena = list(csv.DictReader((raw / "sra").open(), delimiter="\t"))
    assert len(ena) == 23 and all(
        a["tissue_type"] == "EMC" and not a["cell_line"] for a in ena
    )
    path = raw / "PATH-249-90-s005.xlsx"
    a, f = sheet(path, 8)
    assert a["C4"] == "TPM MEAN" and a["D4"] == "SE"
    for j in range(5, 31):
        expr, group = f[f"D{j}"]
        if expr is None:
            first = 5 if j < 24 else 24
            assert group is not None and f[f"D{first}"] == (f"C{first}/SQRT(7)", group)
        else:
            assert expr == f"C{j}/SQRT(7)"
        assert math.isclose(float(a[f"D{j}"]), float(a[f"C{j}"]) / math.sqrt(7))
        assert (float(a[f"F{j}"]) < float(a[f"C{j}"])) == (
            a[f"A{j}"] in ["SEMA3C", "SEMA3G", "RELN", "EPHA6"]
        )
    # S2 i bound and one-decimal sensitivity
    model, _ = sheet(raw / "PATH-249-90-s006.xlsx", 9)
    for i, gene in [(12, "SEMA6D"), (19, "ROBO2")]:
        assert model[f"A{i}"] == gene
        assert 0.05 < float(model[f"I{i}"]) < float(model[f"J{i}"]) == 0.1
    for file in [path, raw / "PATH-249-90-s006.xlsx"]:
        a, _ = sheet(file, 2)
        for x, y in [("C", "D"), ("J", "K")]:
            assert (
                sum(
                    abs(float(a[x + str(i)])) > 0.6 and float(a[y + str(i)]) < 0.05
                    for i in range(5, 105)
                )
                == 100
            )
    for n in [1, 2]:
        u = tab(18855877, n)[1:]
        assert len(u) == (25 if n == 1 else 20)
        assert all(float(x[1]) >= 2 and float(x[2]) < 0.05 for x in u)
    assert len({x[3] for x in u}) == 20
    assert "BEND2" in tab(38339014)[1][2] and "NR4A2" in tab(38339014)[3][2]
    assert "Extraskeletal" in tab(38339014, 2)[1][5]
    with zipfile.ZipFile(next(raw.glob("ijms*zip"))) as z:
        a, _ = sheet(io.BytesIO(z.read(z.namelist()[0])))
        assert a["C4"] == "16" and a["G4"] == "11"
    assert min(int(x[1]) for x in tab(33738448)[1:16]) == 9
    for j, row in enumerate(tab(19194275, 4)[1:], 1):
        x = [int(a[j].split("/")[0]) for a in tab(19194275, 3)[1:]]
        tp = x.pop(2)
        tn = 93 - sum(x)
        assert [
            round(10 * tp),
            round(tn / 93 * 100),
            round((tp + tn) / 103 * 100),
        ] == list(map(int, row[1:]))
    assert tab(19594492, 2)[1][-1] == "2++"
    assert "2/2 (100%) extraskeletal" in text(t["32860002"].getroot())
    assert sum(int(x[1]) for x in tab(35650682)[2:]) == 200
    assert tab(35650682)[8][2] == "0 (0)"
    u = tab(32411236, 2)[1:]
    assert len(u) == 25 and [int(x[0]) for x in u if "," in x[5].rstrip(",")] == [
        9,
        13,
        20,
    ]
    assert all("TPM3" in x[5] for x in u[:2])
    with zipfile.ZipFile(raw / "4659062.f1.docx") as z:
        cells = [
            text(x)
            for x in ET.fromstring(z.read("word/document.xml"))
            .find(".//{*}tbl")
            .findall(".//{*}tc")
            if text(x)
        ]
        assert len(cells) == 35 and len(set(cells)) == 34
    assert [sum(int(x[j]) for x in tab(22567163, 2)[7:17]) for j in [1, 2]] == [49, 22]
    a, _ = sheet(next(raw.glob("sj-xlsx-1*")))
    for label, expected in [
        ("komplex karyotype", (46, 678, 5, 13, 49)),
        ("specific translocation", (35, 406, 5, 10, 29)),
    ]:
        c = Counter(
            a["A" + str(i)]
            for i in range(2, 1088)
            if a.get("D" + str(i)) == label and a.get("A" + str(i))
        )
        assert (
            len(c),
            sum(c.values()),
            min(c.values()),
            median(c.values()),
            max(c.values()),
        ) == expected
    assert len({a["M" + str(i)] for i in range(2, 1088) if a.get("A" + str(i))}) == 370
    assert [sum(x[j].count("::") for x in tab(40755265)[1:]) for j in [-2, -1]] == [
        10,
        32,
    ]
    a, _ = sheet(next(raw.glob("CAM*s002.xlsx")))
    assert [a["D" + str(k)] for k in [29, 112, 129]] == ["PMS2", "AXIN1", "CUL4B"]
    assert tab(36288393, 2)[12][1] == "3"
    assert "Nine (15%" in text(pm["33035459"]) and "22 IMTs from 19 patients" in text(
        pm["11406658"]
    )
    a, _ = sheet(raw / "gs2.xlsx")
    assert [a[k + "47"] for k in "BDFHJLO"] == ["14", "1", "0", "0", "1", "1", "0"]
    assert a["X47"] == "NTRK3 fusion"


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print(
    "Verified",
    len(ids),
    "reports and",
    len(checks),
    "checks",
    "with receipts" if len(sys.argv) > 1 else "offline",
)
