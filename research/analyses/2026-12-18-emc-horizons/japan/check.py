"""Offline checks, optionally with cached source files."""

import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / f).open())) for f in ("checks.csv", "coverage.csv")
]
assert [r["id"] for r in checks] == [f"jp29-{i:02}" for i in range(1, 17)]
reports = {r["report"] for r in checks}
assert len(reports) == 6 and len(coverage) == 36
for report in reports:
    rows = [r for r in coverage if r["record"] == report]
    assert {r["area"] for r in rows} == {
        "text",
        "results",
        "supplements",
        "linked sources",
        "tables",
        "figures",
    }
    assert all(r["outcome"] == "Checked" for r in rows) == (
        report == "CiNii:1570854175863515904"
    )
assert [r["domain"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "Attribution"
]
years = [1988 + y for y in (4, 7, 14)]
assert years == [1992, 1995, 2002] and len(years) - 1 == 2
assert 12 * (2003 - 2002) + 5 - 9 == 8
assert 28 + 2002 - 1978 == 52
items = json.loads((base / "sources.json").read_text())["items"]
for i in range(2, 6):
    assert "/sblogin/" in items[str(i) + "p"]["final"]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, d in items.items():
        data = (raw / k).read_bytes()
        assert (
            len(data) == d["bytes"] and hashlib.sha256(data).hexdigest() == d["sha256"]
        )
    assert (raw / "rec").read_bytes().startswith(b"%PDF")
    records = json.loads((raw / "ciq").read_text())["items"]
    assert any(
        "1570854175863515904" in r["@id"] and r["dc:creator"] == ["小池洋一"]
        for r in records
    )
    assert "小島 洋一" in (raw / "ichi").read_text()
    assert "After ten years" in (raw / "4j").read_text()
print("16 comparisons, six reports, one complete abstract")
