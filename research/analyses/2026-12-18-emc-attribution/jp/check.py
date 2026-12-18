"""Replay counts and optionally verify downloaded bytes."""

import csv
import hashlib
import json
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / f).open())) for f in ("checks.csv", "coverage.csv")
]
assert [r["id"] for r in checks] == [f"jr30-{i:02}" for i in range(1, 30)]
reports = {
    "W606068179": 3,
    "10.11164/jjsps.28.2_398": 17,
    "10.11452/neurooncology2005.17.1_1": 9,
}
assert Counter(r["report"] for r in checks) == reports
assert len(coverage) == 18
for report, count in reports.items():
    rows = [r for r in coverage if r["record"] == report]
    assert {r["area"] for r in rows} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert any(r["outcome"] == "Unresolved" for r in rows) == (count == 17)
assert [r["root"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "jr30-bras-year"
]
assert date(1990, 9, 20) + timedelta(weeks=2) == date(1990, 10, 4)
assert round(40 / 1.57**2, 1) == 16.2
# Table 1, rows in print order. Wide, excision, biopsy, drugs, radiation.
ages = [3, 10, 13, 3, 9, 14, 4, 1, 13, 10]
assert (min(ages), max(ages)) == (1, 14)
assert Counter("FFF?MMMMMM") == {"M": 6, "F": 3, "?": 1}
assert Counter("+?+?+--++-") == {"+": 5, "-": 3, "?": 2}
tx = ["E", "BR", "WD", "E", "", "W", "WRD", "ERD", "E", "WD"]
assert Counter("".join(tx)) == {"W": 4, "E": 4, "B": 1, "D": 4, "R": 3}
outcomes = "DDD?DAADDA"
months = [6, 4, 5, None, None, 12, 18, 7, 2, 10]
assert outcomes[:9].count("D") == 6
assert [m for o, m in zip(outcomes, months) if o == "D" and m] == [6, 4, 5, 7, 2]
assert [sum(c in t and o == "A" for t, o in zip(tx, outcomes)) for c in "DR"] == [2, 1]
items = json.loads((base / "sources.json").read_text())["items"]
assert all(x["checked"] and x["url"] and len(x["sha256"]) == 64 for x in items.values())
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, d in items.items():
        data = (raw / k).read_bytes()
        assert (
            len(data) == d["bytes"] and hashlib.sha256(data).hexdigest() == d["sha256"]
        ), k
    for k in ("harap", "neuroP", "tokai", "skin"):
        assert (raw / k).read_bytes().startswith(b"%PDF")
    for k in ("hara", "neuro", "tj"):
        assert "電子付録 (0)" in (raw / k).read_text()
    orbit = json.loads((raw / "orbitcr").read_text())["message"]
    assert orbit["published-print"]["date-parts"][0][0] == 1985
    assert "10.11164/jjsps.27.6_1073_2" in (raw / "meet3").read_text()
print("29 comparisons, two complete reports and one partial historical review")
