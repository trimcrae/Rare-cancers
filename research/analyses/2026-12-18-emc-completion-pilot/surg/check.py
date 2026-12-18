import csv
import hashlib
import json
import sys
from itertools import combinations
from math import prod, sqrt
from pathlib import Path
from statistics import median

base = Path(__file__).parent
# Kong Table 2, case order. Initial metastasis counted as month zero.
fu = [151, 127, 56, 68, 46, 44, 22, 34, 31, 130, 54, 39, 7, 28, 39, 46, 35]
met = [0, 26, 0, 36, 31, 16, 0, 14, 0, None, None, None, 0, 14, 0, None, None]
obs = {1, 6, 7, 14, 15}
surg = {2, 3, 4, 5, 8, 9, 13}
assert obs | surg == {i for i, x in enumerate(met, 1) if x is not None}
for group in (obs, surg, surg - {2}):
    times = [fu[i - 1] - met[i - 1] for i in sorted(group)]
    print(sorted(group), times, median(times))
cases = range(1, 18)


def fit(pair):
    t, u = sorted(fu[i - 1] for i in pair)
    # Fig 1. Origin x61. 160 mo at x473. Steps x162 and x206.
    # Allow 2 pixels plus 0.5 mo rounding.
    return all(
        abs((x - 61) * 160 / 412 - m) <= 2 * 160 / 412 + 0.5
        for x, m in zip([162, 206], [t, u])
    )


possible = [p for p in combinations(cases, 2) if fit(p)]
assert possible == [(3, 12), (3, 15)] and not fit((3, 13))
print(possible)
assert fu[12] < min(25, 30)  # case 12 LR, case 15 CT at ~3 years
for first in (7, 39):
    for censor_first in range(fu.count(first)):
        risks = [sum(t >= first for t in fu) - censor_first, sum(t >= 56 for t in fu)]
        km = prod((r - 1) / r for r in risks)
        se = km * sqrt(sum(1 / (r * (r - 1)) for r in risks))
        print(first, risks, km, se)
print("late risk proxies", [(89 - x) / (100 - x) for x in (62, 61)])
checks = list(csv.DictReader((base / "checks.csv").open()))
assert len(checks) == len({c["id"] for c in checks}) == 5
assert len(list(csv.DictReader((base / "coverage.csv").open()))) == 6
if len(sys.argv) > 1:
    for n, row in json.loads((base / "sources.json").read_text())["items"].items():
        assert (
            hashlib.sha256((Path(sys.argv[1]) / n).read_bytes()).hexdigest()
            == row["sha256"]
        ), n
