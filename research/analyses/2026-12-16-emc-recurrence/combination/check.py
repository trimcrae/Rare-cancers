"""Recheck published counts and the whole-cohort image. No patient reconstruction."""

import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from math import comb
from pathlib import Path


def text(el):
    return " ".join(" ".join(el.itertext()).split())


def fisher(a, b, c, d):
    mass = [
        comb(a + b, x) * comb(c + d, a + c - x) for x in range(min(a + b, a + c) + 1)
    ]
    return sum(v for v in mass if v <= mass[a]) / sum(mass)


meta = json.loads(Path("sources.json").read_text())
checks = list(csv.DictReader(Path("checks.csv").read_text().splitlines(keepends=True)))
assert len(checks) == len({x["id"] for x in checks}) and all(
    x["report"] in {a["doi"] for a in meta["reports"]} for x in checks
)
# Table 2. Blank cells taken as zero subject to overall and non-ASPS totals.
n = [39, 5, 34, 8, 6, 5, 15]
cr = [1, 1, 0, 0, 0, 0, 0]
pr = [7, 2, 5, 2, 1, 0, 2]
sd = [22, 2, 20, 4, 4, 2, 11]
pd = [9, 0, 9, 2, 1, 3, 3]
assert [sum(a) for a in zip(cr, pr, sd, pd)] == n[:-1] + [16]
assert [r[2] - sum(r[3:6]) for r in (cr, pr, sd, pd)] == [0, 2, 10, 3]
assert [round(100 * (a + b) / i, 1) for i, a, b in zip(n, cr, pr)] == [
    20.5,
    60,
    14.7,
    25,
    16.7,
    0,
    13.3,
]
assert [round(100 * (a + b + c) / i, 1) for i, a, b, c in zip(n, cr, pr, sd)] == [
    76.9,
    100,
    73.5,
    75,
    83.3,
    40,
    86.7,
]
assert round(100 * 12 / 15, 1) == 80
assert (4 + 5 + 2 + 1 + 8) == 20 and round(100 * 20 / 39, 1) == 51.3
assert 18 + 6 == 20 + 4 and 10 + 5 == 15 and 10 + 4 == 14
assert (round(100 * 6 / 39, 1), round(100 * 13 / 39, 1)) == (15.4, 33.3)
assert [
    round(fisher(*m), 3) for m in [(2, 6, 18, 10), (3, 5, 2, 29), (3, 5, 2, 26)]
] == [0.103, 0.049, 0.061]
rows = [
    list(map(int, r))
    for r in list(csv.reader(Path("curve.csv").read_text().splitlines()))[1:]
]
assert len(rows) == 9
im = None
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for f in meta["files"]:
        assert hashlib.sha256((raw / f["key"]).read_bytes()).hexdigest() == f["sha256"]
    t = ET.parse(raw / "xml")
    t1, t2, t3 = t.iter("table-wrap")
    grid = [[text(c) for c in tr] for tr in t2.iter("tr")]
    for k, v in [("N", n), ("CR", cr), ("PR", pr), ("SD", sd), ("PD", pd)]:
        assert [int(x or 0) for x in next(r for r in grid if r[0] == k)[1:]] == v
    assert "An plus Cam 4" in text(t1) and "Ap plus Car 10" in text(t1)
    assert "48% and 48%" in text(t.getroot()) and "2/8" in text(t.getroot())
    assert "80% and an mPFS of 19.3" in text(ET.parse(raw / "PMC11337792").getroot())
    assert json.loads((raw / "upd").read_text())["message"]["total-results"] == 0
    from PIL import Image

    with tempfile.TemporaryDirectory() as tmp:
        f = str(Path(tmp) / "graph")
        subprocess.run(
            ["pdfimages", "-f", "5", "-l", "5", "-png", str(raw / "pdf"), f], check=True
        )
        im = Image.open(f + "-000.png").convert("L")
    assert im.size == (1709, 599)
    assert [x for x in range(120, 820) if im.getpixel((x, 490)) < 120] == [
        133,
        134,
        135,
        136,
        137,
        326,
        327,
        328,
        329,
        518,
        519,
        520,
        521,
        710,
        711,
        712,
        713,
    ]
    assert [y for y in range(28, 490) if im.getpixel((119, y)) < 120] == [
        67,
        68,
        69,
        70,
        270,
        271,
        272,
        273,
        274,
        474,
        475,
        476,
        477,
    ]

    def ink(x):
        return [y for y in range(65, 469) if im.getpixel((x, y)) < 128]

    assert max(ink(266)) < 272 < min(ink(274))
for month, x, th, low, high in rows:
    assert x == round(135 + month * (711.5 - 135) / 30)
    if im:
        ys = [
            j
            for i in range(x - 2, x + 3)
            for j in range(65, 469)
            if im.getpixel((i, j)) < th
        ]
        assert [min(ys), max(ys)] == [low, high]
    a, b = [100 * (475.5 - y) / 407 for y in (high + 1, low - 1)]
    assert {3: 61 < a < b < 68, 6: 50 < a < 51.3 < b < 52, 9: 35 < a < b < 39}[month]
print(
    len(checks),
    "checks listed. Response margins, regimen totals, sensitivity and PFS bounds checked.",
    "Archive verified." if im else "Stored data only.",
)
from math import erfc, sqrt

if im:
    supp = Image.open(raw / "s2").convert("L")
    assert supp.size == (1290, 625)
for r in list(csv.reader(Path("s1.csv").read_text().splitlines()))[1:]:
    panel = r[0]
    x1, x2, x3, x4, base, top, cap, a, b, c, d = map(int, r[1:12])
    if im:
        for x, count in zip((x1, x2, x3, x4), (a, b, c, d)):
            y = base - 5
            while supp.getpixel((x, y)) < 214:
                y -= 1
            assert round(cap * (base - y) / (base - top)) == count, (panel, x)
    n = a + b + c + d
    assert n == (39 if panel in "BCDE" else 36)
    chi = n * (a * d - b * c) ** 2 / ((a + b) * (c + d) * (a + c) * (b + d))
    assert abs(fisher(a, b, c, d) - float(r[-2])) < 0.0005
    assert abs(erfc(sqrt(chi / 2)) - float(r[-1])) < 0.0005
assert round(fisher(7, 1, 11, 17), 3) == 0.041
assert (1 + 3 + 2, 2 + 11 + 2, 4 + 3 + 2 + 11, 2 + 2 + 3 + 2) == (6, 15, 20, 9)
print("S1 counts and test alternatives checked.")
