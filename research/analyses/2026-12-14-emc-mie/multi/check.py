"""Recheck published margins. Supply PMC8590959 XML to recheck transcription."""

import hashlib
import json
import math
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

records = json.loads(Path(__file__).with_name("sources.json").read_text())
if len(sys.argv) > 1:
    data = Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == records["p0"]["sha256"]
    doc = ET.fromstring(data)
    tabs = [
        [["".join(td.itertext()).strip() for td in tr] for tr in tab.findall(".//tr")]
        for tab in doc.findall(".//table-wrap")
    ]
    assert "4 extra-skeletal chondrosarcoma" in "".join(doc.itertext())
    assert not doc.findall(".//supplementary-material")
else:
    tabs = None


def check(table, label, *values):
    if tabs:
        matches = [row for row in tabs[table - 1] if label in row]
        assert len(matches) == 1, (table, label, matches)
        row = matches[0]
        i = row.index(label) + 1
        assert row[i : i + len(values)] == list(map(str, values)), row
    return values


check(2, "(n=61)", "(n=9)", "(n=13)")
sex = [check(2, "Male", 52, 4, 9), check(2, "Female", 18, 5, 4)]
hist = [
    check(2, "UPS", 21, 2, 0),
    check(2, "LMS", 12, 3, 7),
    check(2, "MPNST", 11, 0, 1),
    check(2, "SS", 6, 1, 1),
    check(2, "MFS", 3, 3, 1),
    check(2, "Other", 17, 0, 3),
]
number = [check(2, "Single", 36, 4, 1), check(2, "Multiple", 34, 5, 12)]
complete = check(2, "Complete", 61, 9, 4)
incomplete = check(2, "Incomplete", 9, 0, 9)
for block in (sex, hist, number, (complete, incomplete)):
    assert tuple(map(sum, zip(*block))) == (70, 9, 13)
assert list(map(sum, hist)) == [23, 22, 12, 8, 7, 4 + 4 + 12]
assert sum(complete) == 74 and sum(incomplete) == 18
check(4, "Surgery alone", 61)
check(4, "RFA ± surgery", 13)
assert sum(complete[1:]) == 13
allocations = [
    (s, b, r)
    for s in range(hist[-1][0] + 1)
    for b in range(hist[-1][1] + 1)
    for r in range(hist[-1][2] + 1)
    if s + b + r == 4
]
assert allocations == [(1, 0, 3), (2, 0, 2), (3, 0, 1), (4, 0, 0)]
print("Surgery alone, both, ablation alone. Conditional allocations", allocations)

check(1, "Unilateral", 59)
check(1, "Bilateral", 31)
check(1, "Unknown", 2)
u = check(2, "Unilateral", 51, 5, 4, "0.008")[:3]
b = check(2, "Bilateral", 18, 4, 9)
assert (sum(u), sum(b)) == (60, 31)
assert sum(check(3, "Unilateral", 54, 5)) == 59
assert sum(check(3, "Bilateral", 19, 12)) == 31
check(4, "Unilateral", 55)
check(4, "Bilateral", 19)
# Pearson chi-square, two degrees of freedom. Only the displayed 2 x 3 cells.
n = sum(u + b)
x2 = 0.0
for row in (u, b):
    for observed, col in zip(row, map(sum, zip(u, b))):
        expected = sum(row) * col / n
        x2 += (observed - expected) ** 2 / expected
p = math.exp(-x2 / 2)
assert round(p, 3) == 0.008
print(f"Table 2 distribution n={n}, Pearson chi-square={x2:.5f}, p={p:.6f}")
