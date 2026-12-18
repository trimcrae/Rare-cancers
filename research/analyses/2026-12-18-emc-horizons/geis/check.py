"""Recalculate displayed sensitivities without imputing a subject or correcting the original."""

import csv
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from statistics import mean, median

here = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


receipts = json.loads((here / "sources.json").read_text())["items"]
if len(sys.argv) > 1:
    for name, r in receipts.items():
        if r.get("sha256"):
            body = (Path(sys.argv[1]) / name).read_bytes()
            assert (
                len(body) == r["bytes"]
                and hashlib.sha256(body).hexdigest() == r["sha256"]
            ), name
assert len(read(here / "coverage.csv")) == 6 * 6
assert [x["id"] for x in read(here / "checks.csv")] == [
    f"hor29-{i:02}" for i in range(1, 20)
]
# The abstract reports the margins, not a person-level join.
assert 48 + 41 + 10 == 99 and 117 - 99 == 18
assert [round(1000 * F(n, d)) / 10 for n, d in [(40, 83), (23, 40), (35, 76)]] == [
    48.2,
    57.5,
    46.1,
]
assert (83 + 76 - 99, min(83, 76)) == (60, 76)
# Joint witnesses for all event overlaps. Take 76 within 83, events in first 40,
# select k of those and 35-k of the remaining 36 in the inner set.
for k in range(36):
    assert len(set(range(40)) & (set(range(k)) | set(range(40, 75 - k)))) == k
src = here.parents[1] / "2026-12-16-emc-diagnosis"
cases = read(src / "eleven/mayo.csv")
assert [int(x["case"]) for x in cases] == list(range(1, 24))
assert Counter(x["operation"] for x in cases) == {"W": 17, "M": 2, "A": 4}
assert Counter(x["rt"] for x in cases) == {"": 13, "post": 8, "pre": 1, "both": 1}
assert sum(x["high"] == "1" for x in cases) == 7
sizes = [F(x["size_cm"]) for x in cases]
assert sorted(sizes)[10:13] == [9] * 3 and sum(sizes) == 202
assert all(median(sizes[:i] + sizes[i + 1 :]) == 9 for i in range(23))
assert sum(s >= 10 for s in sizes) == 10 and sum(s > 10 for s in sizes) == 6
assert [
    x["case"] for x in cases if F(x["last_month"]) >= 264 and F(x["size_cm"]) >= 10
] == ["2"]
assert [x["case"] for x in cases if F(x["last_month"]) > 264] == ["8"]
assert len({x["case"] for x in cases if x["metastasis_month"]}) == 11
assert sorted(F(x["metastasis_month"]) for x in cases if x["lung"] == "1") == list(
    map(F, ["0", "0", "4", "6", "10", "14.4", "48", "66", "108"])
)
deaths = {int(x["case"]) for x in cases if x["death"] == "1"}
assert deaths == {1, 2, 9, 10, 11} and all(sizes[i - 1] >= 10 for i in deaths)
assert len(deaths & ({1, 3, 9} | {1, 11})) == 3
assert all(x["metastasis_month"] for x in cases if int(x["case"]) in deaths)
assert 9.25 <= mean(F(x["last_month"]) for x in cases) / 12 < 9.35
# Keep all entrants from diagnosis. Count only the first local event.
events = []
for x in cases:
    t = F(x["last_month"])
    if x["local_month"]:
        assert F(x["local_month"]) <= t
        t = F(x["local_month"])
        kind = "local"
    else:
        kind = "death" if x["death"] == "1" else "censor"
    events.append((t, kind, int(x["case"])))
assert sorted(t for t, k, i in events if k == "local") == [3, F("57.6"), 96]


def first_failure(horizon):
    km = alive = F(1)
    incidence = F(0)
    risk = []
    for t in sorted({t for t, _, _ in events if t <= horizon}):
        n = sum(v >= t for v, _, _ in events)
        z = Counter(k for v, k, _ in events if v == t)
        d = z["local"]
        other = z["death"]
        risk.append((t, n, d, other))
        km *= 1 - F(d, n)
        incidence += alive * F(d, n)
        alive *= 1 - F(d + other, n)
    return risk, 1 - km, incidence


r, k, a = first_failure(60)
assert r == [
    (3, 23, 1, 0),
    (6, 22, 0, 0),
    (8, 21, 0, 1),
    (12, 20, 0, 0),
    (23, 19, 0, 1),
    (24, 18, 0, 0),
    (F("57.6"), 17, 1, 0),
]
assert k == F(39, 391) and a == F(4901, 52003)
assert sum(t > 60 for t, _, _ in events) == 16
assert {
    (x["id"], x["root"])
    for x in read(src / "evidence.csv")
    if x["record"] == "PMID:10955458" and x["status"] == "conflict_as_printed"
} == {("eleven-18", "oliveira-size"), ("figures-01", "oliveira-size")}
print(
    f"Diagnosis-based five-year illustration only. KM complement {float(k):.2%}, competing incidence {float(a):.2%}."
)
