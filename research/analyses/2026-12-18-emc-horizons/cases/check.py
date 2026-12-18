"""Offline reconstruction. Optional argument is a directory of raw receipts."""

import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
with (base / "checks.csv").open() as f:
    checks = list(csv.DictReader(f))
with (base / "coverage.csv").open() as f:
    coverage = list(csv.DictReader(f))
assert [r["id"] for r in checks] == [f"case29-{i:02}" for i in range(1, 26)]
assert {r["root"] for r in checks if r["status"] == "conflict_as_printed"} == {
    "gala-bone",
    "drilon-entries",
}
assert len(coverage) == len({(r["record"], r["area"]) for r in coverage}) == 36
assert len({r["record"] for r in coverage}) == 6
assert len({r["report"] for r in checks}) == 4
# Gala Table 1. A includes prior resections, C chemotherapy alone, R resection alone.
operations = "ACAAARRARAA"
months = [48, 168, 60, 72, 24, 168, 7, 4, 96, 48, 4]
assert [i for i, op in enumerate(operations, 1) if op == "A"] == [1, 3, 4, 5, 8, 10, 11]
assert round(100 * operations.count("A") / len(operations), 2) == 63.64
assert sum(m >= 60 for m in months) == 5
assert sum([53, 15, 11, 5, 1, 1]) == 86
for rates, bounds in zip(
    [(82, 90, 100), (65, 70, 88), (58, 60)], [(82, 100), (65, 88), (58, 60)]
):
    assert (min(rates), max(rates)) == bounds
assert not {25, 50} & {round(100 * n / 15) for n in range(16)}
items = json.loads((base / "sources.json").read_text())["items"]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for name, item in items.items():
        if "sha256" in item:
            data = (raw / name).read_bytes()
            assert (
                len(data) == item["bytes"]
                and hashlib.sha256(data).hexdigest() == item["sha256"]
            ), name
    for name in ["corr0", "cc1", "corr2", "corr3", "cc4", "cc5"]:
        assert json.loads((raw / name).read_bytes())["message"]["total-results"] == 0
    assert "metacarpal" in (raw / "case").read_text("latin1")
    assert "86 patients of EMC" in (raw / "2779719").read_text()
    assert "7 months" in json.loads((raw / "doaj").read_bytes())["bibjson"]["abstract"]
print("Verified 25 comparisons and six coverage records.")
