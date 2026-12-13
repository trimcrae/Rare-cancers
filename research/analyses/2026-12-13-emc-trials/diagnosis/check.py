"""Check bounds, source linkage and optionally cached primary documents."""

import argparse
import csv
import hashlib
import json
from pathlib import Path

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--cache", type=Path)
args = parser.parse_args()
rows = list(csv.DictReader((base / "studies.csv").open()))
sources = json.loads((base / "sources.json").read_text())["requests"]
papers = [r for r in sources if "pmid" in r]
assert len(rows) == len(papers) == 3
assert {r["pmid"] for r in rows} == {r["pmid"] for r in papers}
assert all(r["explicit_emc"] == r["linked_nr4a3"] == "no" for r in rows)
assert 52 + 10 + 10 + 5 + 29 == 106
# Each of nine listed subtypes represented among 29, mutually exclusive labels.
mixed = next(r for r in rows if r["pmid"] == "34050255")
assert int(mixed["count_max"]) == 29 - (9 - 1)
assert int(mixed["count_min"]) == 1
if args.cache:
    for paper in papers:
        raw = (args.cache / paper["id"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == paper["sha256"]
        assert b"myxoid chondrosarcoma" in raw.lower()
print("Three unqualified labels. Zero explicitly attributed to clinical EMC.")
assert round(100 * (1 + 8) / 105, 1) == 8.6
