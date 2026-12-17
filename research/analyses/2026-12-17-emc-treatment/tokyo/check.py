"""Use python -B check.py [raw]. Optional source replay uses PyMuPDF and openpyxl."""

import csv
import hashlib
import json
import math
import re
import sys
import tarfile
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from datetime import date
from pathlib import Path

here = Path(__file__).resolve().parent


def text(x):
    return " ".join("".join(x.itertext()).split())


def rows(key):
    with (here / (key + ".csv")).open(encoding="utf-8") as f:
        return list(csv.reader(f))[1:]


def exact(n, x, N, K):
    counts = [math.comb(K, j) * math.comb(N - K, n - j) for j in range(n + 1)]
    return sum(y for y in counts if y <= counts[x] * 1.0000001) / sum(counts)


def add(group):
    return [sum(int(r[i]) for r in group) for i in range(1, 7)]


def pair(vals):
    return [
        sum(
            int(re.fullmatch(r"(\d+) \((\d+)\)", v)[i])
            for v in vals
            if v not in ("", "—")
        )
        for i in (1, 2)
    ]


def plot(pdf):
    a = pdf[5].get_text().split("Gene\n")[-1].replace("−", "-")
    values = re.findall(r"^(-?\d+) \((-?\d+)-(-?\d+)\)$", a, re.MULTILINE)
    freq = re.findall(r"^(\d+) \(([\d.]+)%\)$", a, re.MULTILINE)
    assert rows("survival") == [
        [g, *p, *v] for g, p, v in zip(a.splitlines()[:30], freq, values, strict=True)
    ]
    assert list(map(int, a.split("12 (1.5%)\n")[-1].splitlines()[:36])) == [
        a for row in risk for a in row
    ]


totals = [(129, 14, 26), (245, 26, 54), (219, 25, 54), (478, 126, 141)]
pool = [
    "Alveolar soft part sarcoma",
    "Ewing sarcoma",
    "Myxoid/Round‐cell liposarcoma",
    "Solitary fibrous tumor",
    "Synovial sarcoma",
]
residuals = [[3, 0, 0, 0, 0, 3], [6, 0, 1, 1, 2, 2], [20, 2, 2, 3, 5, 8]]
seen = []
replay = []
tests = []
for j, key in enumerate(["1", "2", "3", "S3"]):
    rr = [r[1:] for r in rows("responses") if r[0] == key]
    replay.append(rr)
    assert len(rr) == [18, 18, 21, 15][j]
    full = add(rr[-1:])
    assert full == add(rr[: 13 + int(j >= 2)])
    N, C, D = totals[j]
    assert (full[0], sum(full[1:3]), sum(full[1:4])) == (N, C, D)
    for r in rr:
        n, a, b, c, d, e = map(int, r[1:7])
        if a + b + c + d + e != n:
            seen.append((key, r[0], "n"))
        for z, lbl in zip([a + b, a + b + c], r[7:], strict=True):
            if abs(z * 100 / n - int(lbl[:-1])) > 0.5:
                seen.append((key, r[0], "rate"))
    if j < 3:
        group = [r for r in rr if r[0] in pool]
        assert len(group) == 5
        trs = next(r for r in rr if r[0].startswith("Translocation"))
        assert [a - b for a, b in zip(add([trs]), add(group))] == residuals[j]
        for pos in range(rr.index(trs), len(rr) - 1, 2):
            g = add(rr[pos : pos + 2])
            assert [v - u for v, u in zip(full, g)] == (
                [0, 0, 0, 0, 1, 0] if pos == 18 else [0] * 6
            )
            m, a, b, c, *_ = add([rr[pos]])
            tests.extend([exact(m, a + b, N, C), exact(m, a + b + c, N, D)])
    else:
        ps = {r[0]: exact(int(r[1]), sum(map(int, r[2:5])), N, D) for r in rr[:-1]}
        assert (
            round(ps["Rhabdomyosarcoma"], 5) == 0.04727
            and round(ps["Leiomyosarcoma"], 5) == 0.01664
        )
        assert max(ps["Ewing sarcoma"], ps["Dedifferentiated liposarcoma"]) < 0.001
assert seen == [
    ("2", "L‐sarcoma (lipo/leio)", "rate"),
    ("2", "Non‐L‐sarcoma", "rate"),
    ("3", "Non‐liposarcoma", "n"),
]
assert [round(p, 2 if i == 5 else 1) for i, p in enumerate(tests)] == [
    0.8,
    1,
    0.4,
    0.1,
    0.5,
    0.06,
    0.1,
    1,
    0.3,
    0.1,
    0.2,
    0.1,
    1,
    0.8,
]
assert (date(2023, 2, 20) - date(2019, 6, 1)).days == 1360
risk = [
    [480, 83, 16, 5, 3, 0],
    [274, 43, 9, 2, 1, 0],
    [48, 1, 0, 0, 0, 0],
    [802, 275, 91, 39, 21, 13],
    [802, 219, 66, 26, 14, 8],
    [802, 95, 22, 9, 5, 3],
]
assert sum(r[0] for r in risk[:3]) == 802 and all(
    sorted(r, reverse=True) == r for r in risk
)
assert 4 * (3000 - 1000) == 8000
selected = []
for name, n, p, estimate, lo, hi in rows("survival"):
    assert round(int(n) * 100 / 802, 1) == float(p) and int(lo) <= int(estimate) <= int(
        hi
    )
    if int(lo) * int(hi) > 0:
        selected.append(name)
assert selected == ["TP53", "KMT2D"]
assert [pair(v) for v in list(zip(*rows("linked")))[2:]] == [[65, 85], [31, 79]]
assert 13 + 1 + 169 + 1 == 184 and 96 + 139 + 7 == 242
assert round(exact(677, 7, 1046, 16), 2) == 0.11
assert len(rows("references")) == 57 and len({r[0] for r in rows("passages")}) == 15
assert len(rows("checks")) == len({r[0] for r in rows("checks")}) == 28
assert all(len(r) == 10 and all(r) for r in rows("checks"))
assert {r[1] for r in rows("coverage") if r[0] == "PMID:38115234"} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
print(
    "72 response rows, 14 split tests, 30 survival intervals, 6 risk rows and linked totals checked.",
    residuals,
)
if len(sys.argv) == 1:
    sys.exit()
raw = Path(sys.argv[1])
import fitz
import openpyxl


def doc(f):
    with zipfile.ZipFile(raw / f) as z:
        t = ET.fromstring(z.read("word/document.xml"))
    return [[text(c) for c in tr.findall("{*}tc")] for tr in t.findall(".//{*}tr")]


def sheet(f):
    with open(raw / f, "rb") as fh:
        return list(openpyxl.load_workbook(fh).active.values)


def tables(xml):
    return [
        [[text(c) for c in tr] for tr in tb.iter("tr")] for tb in xml.iter("table-wrap")
    ]


def obj(f):
    return json.loads((raw / f).read_bytes())


for f, v in json.loads((here / "sources.json").read_text())["items"].items():
    if "sha256" in v:
        assert hashlib.sha256((raw / f).read_bytes()).hexdigest() == v["sha256"], f
    else:
        assert v["error"]
x = ET.parse(raw / "PMC10859616")
assert (
    len(list(x.iter("supplementary-material"))) == 7 and len(list(x.iter("fig"))) == 4
)
assert [t[2:] for t in tables(x)[:3]] == replay[:3]
assert doc("PMC10859616_11")[2:17] == replay[3]
s1 = sheet("PMC10859616_9")[3:57]
assert s1[16] == ("Extraskeletal myxoid chondrosarcoma", 4)
assert (
    sum(n for k, n in s1) == 1761
    and sum(n for k, n in s1 if "rhabdomyosarcoma" in k.lower()) == 115
)
assert sum([265, 224, 168, 120, 115, 105, 71, 58, 57, 47, 44, 38, 36]) == 1761 - 413
assert sum(n for k, n in s1 if "Sarcoma, NOS" == k) == 113
assert (
    "KDM2D" in text(x.getroot())
    and "KMT2D" in text(x.getroot())
    and "HDBSCAN" in text(x.getroot())
)
plot(fitz.open(raw / "cgpdf", filetype="pdf"))
assert ET.parse(raw / "hg").find('.//str[@name="hgnc_id"]').text == "HGNC:7133"
assert ET.parse(raw / "hg2").find(".//result").get("numFound") == "0"
r = (raw / "repo1").read_text()
assert "KMT2D" in r and "KDM2D" not in r and "hdbscan(" not in r.lower()
for val in (
    "MINPTS = 3",
    "dbscan(Data_mutation_cord, eps = EPS",
    "minPts = 5",
    "chains=4, iter=3000, warmup=1000",
    "Extraskeletal myxoid chondrosarcoma",
):
    assert val in r
with tarfile.open(raw / "dbsv") as ar:
    for fn, pattern in [
        ("dbscan", r"function\(x,\s*eps,"),
        ("hdbscan", r"function\(x,\s*minPts,"),
    ]:
        assert re.search(
            pattern, ar.extractfile("dbscan/R/" + fn + ".R").read().decode()
        )
for f in ("cr38115234", "linknotice"):
    assert obj(f)["message"]["total-results"] == 0
for f in ("meta", "linkmeta"):
    assert not ET.parse(raw / f).findall(".//CommentsCorrections")
x = ET.parse(raw / "PMC12775561")
t1, t2, t3, t4 = tables(x)
assert sum(int(z[-1][0]) for z in t1[1:]) == 16
assert [z[-2:] for z in t1 if z[1].startswith("Extraskeletal")] == [
    ["NR4A3::EWSR1", "1 (F)"],
    ["EWSR1::NR4A3", "1 (F)"],
]
assert [[int(z[i].split()[0]) for z in t2[5:]] for i in (1, 2)] == [
    [96, 0, 139, 7, 242],
    [13, 1, 169, 1, 176],
]
assert [[""] * (4 - len(z)) + z for z in t3[2:]] == rows("linked")
assert Counter(z[4] for z in t4[1:]) == {"F1CDx": 16, "GenMineTOP": 9}
s6 = doc("s006.docx")[2:]
assert [sum(int(z[i]) for z in s6) for i in (2, 3, 4)] == [677, 369, 1046]
assert [z[2:] for z in s6 if z[1].startswith("Extraskeletal")] == [["5", "1", "6"]]

assert [z[2:] for z in s6 if z[1] == "Alveolar soft part sarcoma"] == [["3", "2", "5"]]
assert t3[3][-2:] == ["6 (7)", "0 (3)"]
trs = {z[1] for z in doc("s002.docx")[1:] if z[1]}
subset = [z for z in s6 if z[1].replace("-cell", " cell") in trs]
assert len(trs) == len(subset) == 17
assert [sum(int(z[i]) for z in subset) for i in (2, 3)] == [81, 79]
assert (
    sum(
        int(z[-1].split()[0]) if z[-1].endswith("(F)") else 2 if "F2" in z[-1] else 0
        for z in t1[1:]
    )
    == 7
)
s7 = sheet("s003.xlsx")[3:1049]

for query, expected in [
    (s7, [677, 369]),
    ([r for r in s7 if r[1] == "ASPS"], [3, 2]),
    ([r for r in s7 if r[1] == "CCS"], [5, 7]),
    ([r for r in s7 if r[1] == "EMC"], [5, 1]),
    ([r for r in s7 if any(r[3::2])], [492, 203]),
]:
    assert Counter(z[2] for z in query) == dict(
        zip(["FoundationOne CDx", "GenMineTOP"], expected)
    )
assert {z["doi"].lower().split("doi.org/")[-1] for z in obj("opcites")["results"]} == {
    r[0] for r in rows("passages")
}
for _, _, f, _, _ in rows("passages"):
    if f.startswith("PMC"):
        x = ET.parse(raw / f)
        assert any(
            "Factors predictive of second" in text(r) or "10.1111/cas.16050" in text(r)
            for r in x.iter("ref")
        )
print("Source hashes, original displays, script and linked counts verified.")
