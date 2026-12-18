"""Replay report counts, intervals and spirometry."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
checks, areas = [
    list(csv.DictReader((base / name).open()))
    for name in ("checks.csv", "coverage.csv")
]
assert [r["id"] for r in checks] == [f"laser30-{i:02}" for i in range(1, 23)]
reports = Counter(r["report"] for r in checks)
assert sorted(reports.values()) == [1, 1, 4, 4, 12]
assert len(areas) == 30
for key in reports:
    assert {r["area"] for r in areas if r["record"] == key} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert [r["root"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "laser30-clock"
] * 3
assert 12 * (1992 - 1987) + 7 - 3 == 64
assert 1992 - 1983 == 9 and 4 + 7 + 20 == 31
assert [
    round(100 * v / p, 2) for v, p in [(0.76, 38.3), (1.63, 76.6), (1.60, 80.8)]
] == [1.98, 2.13, 1.98]
assert round(100 * 1.63 / 1.98, 1) == 82.3
assert round(100 * 1.30 / 1.60, 2) == 81.25
items = json.loads((base / "sources.json").read_text())["items"]
assert all(d["checked"] and len(d["sha256"]) == 64 for d in items.values())
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, d in items.items():
        data = (raw / k).read_bytes()
        assert (
            len(data) == d["bytes"] and hashlib.sha256(data).hexdigest() == d["sha256"]
        )
    for k in ("laser", "poster", "lung"):
        assert "電子付録 (0)" in (raw / k).read_text()
        assert (raw / (k + "p")).read_bytes().startswith(b"%PDF")
    assert "10.18907/jjsre.15.4_381_1" in (raw / "poster").read_text()
print("22 comparisons across five records")
