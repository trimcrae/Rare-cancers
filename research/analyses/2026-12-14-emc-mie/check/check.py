"""Recompute bounds from aggregate extractions. Optionally check archived source bytes."""

import csv
import hashlib
import json
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

sources = json.loads(Path(__file__).with_name("sources.json").read_text())
assert len({s["id"] for s in sources}) == len(sources) == 10
assert sum("failed" in s for s in sources) == 3
for source in sources:
    if "failed" in source:
        continue
    assert source["http"] == 200 and len(source["sha256"]) == 64
    if sys.argv[1:]:
        files = [Path(folder) / source["id"] for folder in sys.argv[1:]]
        data = next(path for path in files if path.is_file()).read_bytes()
        assert hashlib.sha256(data).hexdigest() == source["sha256"]
        assert len(data) == source["bytes"]
        if "n" in source:
            search = json.loads(data)
            rows = search["resultList"]["result"]
            assert search["hitCount"] == source["n"] == len(rows)
            for item in source["selected_abstracts"]:
                assert any(
                    row["id"] == item["pmid"] and row["title"] == item["title"]
                    for row in rows
                )

# 2011 Table 1. By original surgery, counts of total, local recurrence, metastasis,
# pulmonary involvement, alive with history of pulmonary involvement.
wide = (6, 1, 3, 2, 2)
acridine = (3, 1, 1, 1, 1)
other_marginal = (1, 1, 1, 1, 0)
radiation = (1, 0, 0, 0, 0)
groups = [wide, acridine, other_marginal, radiation]
assert tuple(map(sum, zip(*groups))) == (11, 3, 5, 4, 3)
lung_n, rfa_n = 4, 3


def bounds(count):
    """Intersection bounds for two subsets of the four pulmonary cases."""
    return max(0, count + rfa_n - lung_n), min(count, rfa_n)


assert bounds(wide[3]) == (1, 2)
assert bounds(acridine[3]) == (0, 1)
assert bounds(2) == (1, 2)  # Two pulmonary cases had a local recurrence.
# If all three alive at a common assessment, survivors exhaust that subset.
assert sum(g[4] for g in groups) == rfa_n
assert [g[4] for g in groups] == [2, 1, 0, 0]
lung_local_recurrences, lung_deceased_local_recurrences = 2, 1
assert lung_local_recurrences - lung_deceased_local_recurrences == 1
lung_ned, lung_awd = 1, 2
assert lung_ned + lung_awd == rfa_n

# English surgical series. Stable same-operation classification is conditional.
assert 236 - 8 - 5 - 53 == 51 + 119 == 170
assert min(acridine[0], 4) + min(wide[0], 6) == 9
jp_max, en_max = 126, 121
assert jp_max > en_max  # months, wide resection. Different time origins are possible.

# Separate all-histology foot series. The smallest feasible mean occurs with
# one maximum and all remaining observations at the minimum.
followup_at_death = [6, 7, 11, 38, 7]
n_max = len(followup_at_death)
assert sum(followup_at_death) / n_max == 13.8
assert (38 + (n_max - 1) * 11) / n_max == 16.4
rounded_floor = (37.5 + (n_max - 1) * 10.5) / n_max
assert rounded_floor == 15.9 and rounded_floor > 13.85


# Exploratory extension. Ordinary Kaplan-Meier with everyone entering at
# baseline. Each possible risk set size either has an event or does not.
# Tied events telescope into consecutive one-event factors.
def attainable(n, event_limit):
    states = {(Fraction(1), 0)}
    for r in range(n, 0, -1):
        states |= {
            (s * Fraction(r - 1, r), k + 1) for s, k in states if k < event_limit
        }
    return {100 * s for s, _ in states}


survival = attainable(11, 11)
assert len(survival) == 409
target = Fraction("82.1")
low = max(s for s in survival if s < target)
high = min(s for s in survival if s > target)
assert (low, high) == (Fraction(900, 11), Fraction(500, 6))
assert all(abs(s - target) > Fraction("0.05") for s in survival)
# Control checks. Feasibility with unknown timings alone.
assert any(abs(s - 61) < Fraction("0.5") for s in attainable(11, 3))
assert any(abs(s - 41) < Fraction("0.5") for s in attainable(10, 10))
print(
    "Possible survival values:",
    len(survival),
    "Gap around 82.1%:",
    float(low),
    float(high),
)
print("Aggregate arithmetic passed. Cached source verification:", bool(sys.argv[1:]))

# All anonymous three-of-four choices, without assigning treatment by identity.
with Path(__file__).with_name("status.csv").open() as stream:
    cases = list(csv.DictReader(stream))
assert len(cases) == 11
pulmonary = [row for row in cases if "lung" in row["metastasis"].split("+")]
assert len(pulmonary) == 4


def outcomes(group):
    return (
        sum(r["status"] == "NED" for r in group),
        sum(r["status"] == "AWD" for r in group),
        sum(r["status"] == "DOD" for r in group),
        sum("+" in r["metastasis"] for r in group),
    )


choices = [outcomes(g) for g in combinations(pulmonary, 3)]
assert len(choices) == 4
assert [(min(col), max(col)) for col in zip(*choices)] == [
    (0, 1),
    (1, 2),
    (0, 1),
    (2, 3),
]
assert [group for group in choices if group[2] == 0] == [(1, 2, 0, 2)]
print("NED, AWD, DOD, any other site ever listed (all possible triplets)", choices)
