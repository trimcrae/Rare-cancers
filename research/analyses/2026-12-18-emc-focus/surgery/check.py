"""Check the two abstracts and the access record independently of network availability."""

import csv
import hashlib
import json
import sys
from math import comb, erfc, log, sqrt
from pathlib import Path
from statistics import mean, stdev

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / f).open())) for f in ("checks.csv", "coverage.csv")
]
assert [x["id"] for x in checks] == [f"surg31-{j:02}" for j in range(1, 26)]
assert len(coverage) == 24 and len({(x["record"], x["area"]) for x in coverage}) == 24
assert len({x["report"] for x in checks}) == 2
age = [53, 74, 28, 62, 66, 44, 43, 52, 58, 67, 34, 41, 75]
size = [5, 12, 11, 8, 11, 14, 9, 17, 7, 9, 13, 10, 9]
months = [86, 27, 19, 42, 14, 32, 37, 46, 42, 47, 51, 39, 74]
death = [0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1]
for v, m, s in [(age, 53.6, 15), (size, 10.4, 3.2), (months, 42.8, 19.9)]:
    assert round(mean(v), 1) == m and round(stdev(v), 1) == s
assert sum(death) == 7 and [d for a, d in zip(size, death) if a >= 11].count(1) == 5
assert sum(x >= 11 for x in size) == 6
assert [round(i * 100 / 13, 1) for i in (5, 6, 7)] == [38.5, 46.2, 53.8]
for shift, med, p in [(0, 51, 34.5), (10, 61, 51.8)]:
    surv = 1
    first = None
    for t in sorted(set(months)):
        surv *= 1 - sum(d for a, d in zip(months, death) if a == t) / sum(
            a >= t for a in months
        )
        if t + shift <= 60:
            landmark = surv
        if first is None and surv <= 0.5:
            first = t + shift
    assert first == med and round(100 * landmark, 1) == p
for a, b in [
    ([23, 4, 3], [77, 13, 10]),
    ([6, 11, 13], [20, 37, 43]),
    ([27, 3], [90, 10]),
]:
    assert sum(a) == 30 and [round(100 * x / 30) for x in a] == b
weights = [comb(23, i) * comb(7, 6 - i) for i in range(7)]
assert round(sum(i for i in weights if i <= weights[-1]) / sum(weights), 3) == 0.290


def pooled(b, x, s, y, t):
    return round((6 * x + b * y) / (b + 6), 2), round(
        sqrt((5 * s * s + (b - 1) * t * t + 6 * b / (b + 6) * (x - y) ** 2) / (b + 5)),
        2,
    )


assert pooled(24, 12, 3, 8, 5) == (8.8, 4.90)
assert pooled(24, 578, 425, 464, 928) == (486.8, 846.35)
assert pooled(20, 578, 425, 464, 928) == (490.31, 832.48)
assert round(pooled(20, 578, 425.2, 464, 928.2)[1]) == 833
for h, u, p in [(0.94, 4.69, 0.94), (11.86, 84.25, 0.01)]:
    assert round(erfc(abs(log(h) * 1.96 / log(u / h)) / sqrt(2)), 2) == p
for k, d in json.loads((base / "sources.json").read_text())["items"].items():
    if d["bytes"]:
        assert len(d["sha256"]) == 64
        if len(sys.argv) > 1:
            data = (Path(sys.argv[1]) / k).read_bytes()
            assert (
                len(data) == d["bytes"]
                and hashlib.sha256(data).hexdigest() == d["sha256"]
            )
    else:
        assert d["status"] == 403
print("25 comparisons, two access gaps")
