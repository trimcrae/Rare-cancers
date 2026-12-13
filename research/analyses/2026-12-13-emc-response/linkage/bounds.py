"""Logical extremes only. No clinical labels are assigned to actual specimens."""
from argparse import ArgumentParser
from csv import DictReader
from hashlib import sha256
from pathlib import Path

parser = ArgumentParser()
parser.add_argument("baseline", type=Path, help="Path to dfsp/baseline.csv in 2026-12-12-emc-lung")
source = parser.parse_args().baseline
assert sha256(source.read_bytes()).hexdigest() == "c63efa4500b25cd5877e2b22f56ee30ff48be4074eaec1a8077f3ab16f93c397"
with source.open(encoding="utf-8") as f:
    rows = list(DictReader(f))
scores = sorted(float(r["baseline_rank_mean"]) for r in rows)
n = len(scores)
assert len(set(scores)) == len({r["geo_accession"] for r in rows}) == n == 20
# Trial totals from the ASCO 2018 abstract, DOI 10.1200/JCO.2018.36.15_suppl.11557
for endpoint, responses in [("primary", 5), ("best", 7)]:
    lo = max(0, responses - (23 - n))
    hi = min(n, responses)
    for k in range(lo, hi + 1):
        assert 0 < k < n
        # The bottom k are strictly below the rest, the top k strictly above.
        assert scores[k - 1] < scores[k] and scores[-k - 1] < scores[-k]
    print(f"{endpoint}: {lo} to {hi} responses possible among {n}, pair fraction can be 0 or 1")
