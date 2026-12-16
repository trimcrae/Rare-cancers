"""Read from this folder. Optional positional argument is the directory of source bytes."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from math import comb, erfc, exp, log, sqrt
from pathlib import Path
from statistics import NormalDist

here = Path(__file__).resolve().parent
src = json.loads((here / "sources.json").read_text())


def read(name):
    with (here / name).open(encoding="utf-8") as f:
        return list(csv.reader(f))[1:]


checks = read("checks.csv")
rows = read("table1.csv")
models = read("estimates.csv")
assert len({r[0] for r in checks}) == len(checks) == 28
assert all(len(r) == 10 and r[1] == src["doi"] for r in checks)
assert len(rows) == 50
numbers = [[int(r[i]) for i in (1, 3, 5)] for r in rows]
n = [171, 142, 29]
assert 223 - 18 - 12 - 22 == n[0] == sum(n[1:])


# Index by spreadsheet row, including the header.
def grouped(*indexes):
    return [sum(numbers[i - 2][j] for i in indexes) for j in range(3)]


for group in [
    (2, 3),
    (4, 5),
    (6, 12, 17),
    (30, 31),
    (32, 33),
    range(34, 38),
    range(38, 42),
    (50, 51),
]:
    assert grouped(*group) == n
for lo, hi in [(6, 12), (12, 17), (17, 30)]:
    assert grouped(*range(lo + 1, hi)) == grouped(lo)
assert [(i, a, b + c) for i, (a, b, c) in enumerate(numbers, 2) if a != b + c] == [
    (46, 7, 5),
    (48, 30, 31),
]
odd = []
for i, r in enumerate(rows, 2):
    for j, den in enumerate(n):
        value = 100 * numbers[i - 2][j] / den
        printed = float(r[2 + 2 * j] or 0)
        if abs(value - printed) > 0.05:
            assert abs(value - printed) < 0.053
            odd.append((i, j))
assert len(odd) == 11
print("Direct rounding flags (line, 0=all 1=absent 2=present)", odd)
assert [a - b for a, b in zip(n, grouped(42, 43, 44, 45))] == [6, 6, 0]
assert 6 - (2 + 1 + 1) == 2
assert (4 + 1 + 1, 4 + 1, 1 + 1) == (6, 5, 2)
assert 5 + 4 - 6 == 3 and 142 - 120 - (6 + 15) == 1
assert 142 - 8 == 104 + 22 + 8 == 134 == 24 + 110 == 6 + 128 == 57 + 77
assert 10 + 20 == 22 + 8 and 2 + 14 == 16 and 1 + 38 == 39
assert 4 + 1 + 1 == 6 and 88 + 28 + 8 + 4 == 128 and 1 + 8 == 9 == 10 - 1
assert 27 + 2 == 29 == 16 + 13 and 6 + 1 + 1 == 8
assert 7 + 2 + 2 + 1 + 1 + 1 + 4 + 2 == 20 and 1 + 9 + 5 + 1 == 16 and 9 + 4 == 13
assert 10 + (5 + 4) == 19 and 95 + 39 == 79 + 14 + 41 == 134
annual_landmarks = [96.4, 95.0, 88.6]
followups = [38, 41]
assert (
    annual_landmarks == sorted(annual_landmarks, reverse=True) and max(followups) < 60
)
for s, lo, hi in [
    (88.6, 81.1, 93.3),
    (91.3, 83.0, 95.8),
    (75.8, 54.7, 89.1),
    (72.7, 45.3, 89.5),
    (78.6, 42.0, 94.9),
]:
    assert lo < s < hi and s - 0.05 > 50


def fisher(i):
    total, _, yes = grouped(i)
    weights = [comb(total, k) * comb(171 - total, 29 - k) for k in range(30)]
    return [
        round(sum(t) / comb(171, 29), 3)
        for t in [
            weights[: yes + 1],
            weights[yes:],
            [x for x in weights if x <= weights[yes]],
        ]
    ]


assert fisher(4)[::2] == [0.363, 0.513]
assert fisher(30)[1:] == [0.945, 0.377]


def pearson(*ids):
    chi = 0
    for i in ids:
        total, no, yes = grouped(i)
        for obs, base in zip([no, yes], n[1:]):
            expected = total * base / 171
            chi += (obs - expected) ** 2 / expected
    return erfc(sqrt(chi / 2)) if len(ids) == 2 else exp(-chi / 2)


assert round(pearson(2, 3), 3) == 0.124 and round(pearson(32, 33), 3) == 0.051
assert pearson(50, 51) < 0.001 and round(pearson(6, 12, 17), 6) == 0.446512


def compatible(x, l, u, p):
    # Log center m and half width h. Enforce all three rounding bins.
    a, b, c, d, e, f = [log(q + r) for q in [x, l, u] for r in [-0.005, 0.005]]
    low = max(a, (c + e) / 2)
    high = min(b, (d + f) / 2)
    if low > high:
        return False
    # For fixed m, h ranges from max(m-d,e-m) to min(m-c,f-m).
    # The extrema of |m|/h occur at endpoints, line intersections or m = 0.
    normal = NormalDist()
    vals = [
        2 * normal.cdf(-abs(m / h) * normal.inv_cdf(0.975))
        for m in [low, high, (c + f) / 2, (d + e) / 2, 0]
        if low <= m <= high
        for h in [max(m - d, e - m), min(m - c, f - m)]
    ]
    return (
        min(vals) < 0.001
        if p == "<0.001"
        else min(vals) <= float(p) + 0.0005 and max(vals) >= float(p) - 0.0005
    )


bad = []
zero = 0
for table, model, var, count, est, lower, upper, p in models:
    if est == "0":
        zero += 1
        assert lower == upper == ""
        continue
    x, l, u = map(float, (est, lower, upper))
    assert l < x < u and (l > 1 or u < 1) == (float(p.strip("<")) < 0.05)
    if not compatible(x, l, u, p):
        bad.append((table, var))
assert len(models) == 43 and zero == 4 and bad == [("2", "Tumor size (cm)")]
assert sqrt(0.945 * 1.155) < 1.045
for table in "234":
    assert [int(r[3]) for r in models if r[:2] == [table, "univariable"]] == [
        134,
        58,
        13,
        14,
        41,
        112,
        134,
        77,
        30,
        24,
        6,
    ]
print("Checks", len(checks), "log-Wald flags", bad)


def text(node):
    return " ".join("".join(node.itertext()).split())


if len(sys.argv) > 1:
    folder = Path(sys.argv[1])
    for key, rec in src["receipts"].items():
        if "sha256" in rec:
            assert (
                hashlib.sha256((folder / key).read_bytes()).hexdigest() == rec["sha256"]
            ), key
    root = ET.parse(folder / "japan").getroot()
    assert src["doi"] in text(root)
    for phrase in [
        "38 months (IQR, 23–71)",
        "41 months (IQR, 14.5–79)",
        "phase III trial comparing trabectedin",
        "median progression-free survival of 8.5 months",
    ]:
        assert phrase in text(root), phrase
    tables = [
        [[text(c) for c in tr] for tr in table.findall(".//tr")]
        for table in root.findall(".//table-wrap")
    ]
    assert [
        [rr[0]]
        + [
            value
            for c in rr[1:4]
            for value in (re.findall(r"[\d.]+", c) if c != "0" else ["0", ""])
        ]
        for rr in tables[0]
        if re.match(r"^\d+ \(\d+\.\d\)$", rr[1])
    ] == rows
    ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    with zipfile.ZipFile(folder / "jsupp") as z:
        xml = ET.fromstring(z.read("word/document.xml"))
    tables.append(
        [[text(c) for c in tr.findall(ns + "tc")] for tr in xml.iter(ns + "tr")]
    )
    for i, table in zip(["2", "3", "4", "S1"], tables[1:], strict=True):
        data = []
        for rr in table:
            if len(rr) == 4 and rr[1].isdigit() and rr[2] != "1":
                estimates = re.findall(r"[\d.]+", rr[2])
                data.append(
                    [
                        rr[1],
                        *(estimates if len(estimates) > 1 else ["0", "", ""]),
                        rr[3].strip("*").replace(" ", ""),
                    ]
                )
        assert data == [r[3:] for r in models if r[0] == i], i
    assert not ET.parse(folder / "pm").findall(".//CommentsCorrections")
    assert json.loads((folder / "updates").read_text())["message"]["total-results"] == 0

    def body(k):
        return text(ET.parse(folder / k).getroot())

    assert "median follow-up of 8.5 months" in body(
        "sunitinib"
    ) and "(PFS) has not been reached" in body("sunitinib")
    assert "randomized phase 2" in body("moriokas")
    subjects = [
        [text(c) for c in row]
        for row in ET.parse(folder / "moriokas")
        .findall(".//table-wrap")[1]
        .findall(".//tr")
        if text(row[0]).isdigit()
    ]
    assert [r[1] for r in subjects] == ["EMCS"] * 2 + ["MCS"] * 6
    assert [r[3:5] for r in subjects[:2]] == [["13.0", "SD"], ["7.4", "SD"]]
    print("Archive hashes and numeric tables verified.")
