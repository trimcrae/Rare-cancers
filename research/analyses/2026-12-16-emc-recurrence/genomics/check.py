"""Verify the response arithmetic and supplemental comparisons. No network."""

import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

here = Path(__file__).resolve().parent
checks = list(csv.DictReader((here / "checks.csv").open()))
assert len(checks) == len({r["id"] for r in checks}) == 20
assert all(len(r) == 10 and all(r.values()) for r in checks)
tests = list(csv.DictReader((here / "fisher.csv").open()))
assert len(tests) == 30


def exact(a, b, c, d):
    # Fisher two-sided, fixed margins, hypergeometric tables no more probable than observed.
    def weight(x):
        return math.comb(a + b, x) * math.comb(c + d, a + c - x)

    ws = [weight(x) for x in range(max(0, a - d), min(a + b, a + c) + 1)]
    return sum(w for w in ws if w <= weight(a)) / sum(ws)


sums = {}
diff = {}
for r in tests:
    a, b, c, d = [
        int(r[k]) for k in ["first_yes", "first_no", "second_yes", "second_no"]
    ]
    n = int(r["table"])
    assert a + b + c + d == (134 if n == 14 and r["factor"] == "primary" else 136)
    sums.setdefault(n, set()).add(a + c)
    p = exact(a, b, c, d)
    q = r["p_printed"]
    if (
        p >= float(q[1:])
        if q.startswith("<")
        else round(p, len(q.split(".")[1])) != float(q)
    ):
        diff[n, r["factor"]] = p
assert sums == {8: {50}, 9: {27}, 10: {24}, 12: {118}, 13: {52}, 14: {12}}
assert set(diff) == {(9, "translocation"), (13, "younger")}
assert round(exact(1, 27, 11, 97), 3) == 0.459 and exact(2, 26, 10, 98) == 1
assert round(exact(5, 1, 5, 25), 5) == 0.00347
assert [round(100 * k / 136, 1) for k in (3, 12, 13, 52, 53, 118)] == [
    2.2,
    8.8,
    9.6,
    38.2,
    39,
    86.8,
]
assert [
    (k, n) for n in range(1, 14) for k in range(n + 1) if round(100 * k / n, 1) == 81.8
] == [(9, 11)]
# Diagnostic abbreviations, numbers and response counts. Columns = PR, SD, PD, no assessment.
data = [
    ("LMS", 0, 1, 1, 0),
    ("EMC", 1, 2, 0, 0),
    ("OS", 0, 0, 0, 1),
    ("OS", 0, 0, 1, 0),
    ("MFS", 1, 0, 0, 0),
    ("IMT", 1, 0, 0, 0),
    ("DFSP", 1, 0, 0, 0),
    ("US", 0, 0, 1, 0),
    ("GIST", 0, 1, 0, 0),
]
pr, sd, pd, na = [sum(x) for x in list(zip(*data, strict=True))[1:]]
assert (pr, sd, pd, na) == (4, 4, 3, 1)
n = pr + sd + pd
assert [
    round(100 * k / d, 1) for k, d in [(pr, n), (pr + sd, n), (pr + sd + na, n + na)]
] == [36.4, 72.7, 75]
assert [round((889 - y) / (889 - 167), 2) for y in (287, 542, 184, 692, 418, 685)] == [
    0.83,
    0.48,
    0.98,
    0.27,
    0.65,
    0.28,
]
assert 1.25 * 31 < 42


def verify(root):
    import openpyxl

    m = json.loads((here / "sources.json").read_text())
    for k, v in m["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((root / k).read_bytes()).hexdigest() == v["sha256"], k
    t = ET.parse(root / "PMC12320126")

    def flat(node):
        return " ".join(" ".join(node.itertext()).split())

    assert flat(t.getroot()).count("81.8%") >= 3
    tbl = list(t.iter("table-wrap"))[1]
    for row, entry in zip(list(tbl.iter("tr"))[1:], data, strict=True):
        cells = [flat(c) for c in row]
        assert entry[0] == cells[0] and sum(entry[1:]) == int(cells[1])
        calls = {
            x: int(y or "1") for x, y in re.findall(r"(PR|PD|SD)\s*(\d*)", cells[4])
        }
        assert (
            tuple(calls.get(x, 0) for x in ["PR", "SD", "PD"]) + (int(cells[4] == "—"),)
            == entry[1:]
        )
        if entry[0] == "EMC":
            assert cells[3] == "Pazopanib" and cells[5] == "43.3 NR (2 cases)"

    def doc(k):
        f = next(root.glob(f"*s{k:03}.docx"))
        z = ET.fromstring(ZipFile(f).read("word/document.xml"))
        return [
            ["".join(c.itertext()).strip() for c in row.findall("{*}tc")]
            for row in z.iterfind(".//{*}tr")
        ]

    for i, r in enumerate(tests):
        part = doc(int(r["file"]))
        j = 2 + 3 * (i % 5)
        assert part[j][-1].replace("P < ", "<") == r["p_printed"]
        assert [x.split(" ")[0] for y in part[j : j + 2] for x in y[2:4]] == list(
            r.values()
        )[3:7]
    assert "12.5%" in doc(1)[11][2] and "46.0%" in doc(5)[12][2]
    assert any(r[1] == "0" and r[2] == "43" for r in doc(7))
    assert any("Extraskeletal myxoid" in r[1] and r[2] == "3" for r in doc(8))
    f = doc(9)[2:]
    assert [
        (sum(int(z[j]) for r in f if (z := re.findall(r"\d+", r[i]))))
        for i in [2, 3]
        for j in [0, 1]
    ] == [5, 6, 5, 30]
    assert any(
        "Extraskeletal myxoid" in r[0] and r[2:] == ["1 (1)", "2 (2)"] for r in f
    )
    book = openpyxl.load_workbook(
        next(root.glob("*s002.xlsx")), read_only=True, data_only=True
    )
    rows = list(book.active.values)[3:139]
    age = [r[1] for r in rows]
    assert len({r[0] for r in rows}) == 136 and sum(r[2] == "EMC" for r in rows) == 3
    assert (
        min(age),
        max(age),
        sum(a < 15 for a in age),
        sum(15 <= a < 40 for a in age),
    ) == (8, 81, 6, 22)
    assert json.loads((root / "oldcor").read_text())["message"]["total-results"] == 0
    assert "2.2%" in (root / "cite3").read_text()


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print(
    "20 checks, 30 Fisher comparisons. Two reporting differences:",
    diff,
    "Archive:",
    len(sys.argv) > 1,
)
