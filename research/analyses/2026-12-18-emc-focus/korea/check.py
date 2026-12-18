import csv
import hashlib
import json
import sys
from collections import Counter
from math import sqrt
from pathlib import Path
from statistics import mean

here = Path(__file__).resolve().parent
# Kong Tables 1 and 2 in case-number order. 0 = initial, None = blank or no event.
age = [51, 65, 74, 45, 79, 70, 57, 53, 47, 47, 31, 46, 39, 67, 59, 58, 38]
sym = [180, 36, 2, 60, 24, 3, 2, 6, 1, 2, 36, 2, 2, 6, 48, 5, 1]
size = [
    18,
    9.5,
    14,
    11,
    19.6,
    10,
    23.2,
    7.6,
    13,
    1.3,
    14.2,
    8.5,
    18,
    2.2,
    9.6,
    8.2,
    8.2,
]
stage = [
    "4",
    "a",
    "4",
    "b",
    "b",
    "a",
    "4",
    "a",
    "4",
    "2",
    "2",
    "2",
    "4",
    "2",
    "4",
    "b",
    "2",
]
lr = [120, 26, 2, 31, 39, 29, 3, 21, 3, 12, 19, 25] + [None] * 5
met = [0, 26, 0, 36, 31, 16, 0, 14, 0, None, None, None, 0, 14, 0, None, None]
fu = [151, 127, 56, 68, 46, 44, 22, 34, 31, 130, 54, 39, 7, 28, 39, 46, 35]
for x in [age, sym, size, lr, met, [i for i in met if i], fu]:
    data = [i for i in x if i is not None]
    print(len(data), sum(data), min(data), mean(data), max(data))
print(
    [
        i
        for i, (s, t) in enumerate(zip(size, stage), 1)
        if t != "4" and t != ("2" if s <= 5 else "a" if s <= 10 else "b")
    ]
)
print(
    Counter(
        (a is not None, "initial" if b == 0 else "later" if b else "none")
        for a, b in zip(lr, met)
    )
)


def estimate(r, s):
    km = (1 - 1 / r) * (1 - 1 / s)
    print(km, km * sqrt(1 / (r * (r - 1)) + 1 / (s * (s - 1))))


for t in (7, 39, 56, 60):
    print(t, sum(x >= t for x in fu))
estimate(17, 5)
estimate(11, 5)
assert sum(fu) == 957 and sum(lr[:12]) == 330 and sum(x or 0 for x in met) == 137
assert [
    i
    for i, (s, t) in enumerate(zip(size, stage), 1)
    if t != "4" and t != ("2" if s <= 5 else "a" if s <= 10 else "b")
] == [11, 12, 16, 17]
assert [sum(x >= t for x in fu) for t in (7, 39, 56, 60)] == [17, 11, 5, 4]
assert round(mean([65, 85, 68]), 1) == 72.7 and mean([65, 85, 69]) == 73
rows = list(csv.DictReader((here / "checks.csv").open()))
assert len({r["id"] for r in rows}) == len(rows)
areas = list(csv.DictReader((here / "coverage.csv").open()))
for key in {r["report"] for r in rows}:
    assert len({a["area"] for a in areas if a["record"] == key}) == 6
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, d in json.loads((here / "sources.json").read_text())["items"].items():
        b = (raw / k).read_bytes()
        assert len(b) == d["bytes"] and hashlib.sha256(b).hexdigest() == d["sha256"], k
    assert "국소 재발은 평균 8개월" in (raw / "doi31").read_text()
    assert (raw / "32.pdf").read_bytes().startswith(b"%PDF")
print(len(rows), Counter(r["status"] for r in rows))
# Table 2 counts cases once, including baseline disease. Check two time models.
local = {i for i, t in enumerate(lr, 1) if t is not None}
any_met = {i for i, t in enumerate(met, 1) if t is not None}
initial = {i for i, t in enumerate(met, 1) if t == 0}
lung = {1, 3, 4, 5, 6, 7, 8, 9, 13, 14, 15}
assert len(any_met) == 12 and len(initial) == 6 and len(any_met - initial) == 6
assert any_met - lung == {2} and initial <= lung <= any_met
assert len(local | any_met) == 15 and local - any_met == {10, 11, 12}
assert (any_met - local) - initial == {14} and len((local & any_met) - initial) == 5
assert [fu[i - 1] for i in [3, 13]] == [56, 7]
assert [round(100 * (1 - 1 / n) * (1 - 1 / 5), 2) for n in [17, 11]] == [75.29, 72.73]
