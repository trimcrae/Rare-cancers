"""Check the ledger and optionally verify cached pages and original PDFs."""

import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / f).open())) for f in ("checks.csv", "coverage.csv")
]
assert [r["id"] for r in checks] == [f"trbr29-{i:02}" for i in range(1, 19)]
reports = ["10.21601/ejbms/9224", "10.20873/10.20873/uft.2446-6492.2023v10n1p77"]
assert [r["report"] for r in checks] == [reports[0]] * 15 + [reports[1]] * 3
assert [r["root"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "trbr29-panel"
]
assert len(coverage) == 12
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
    assert all(r["outcome"] == "Checked" for r in rows)
assert all(x <= y for x, y in zip((15, 10, 7), (16, 10, 8)))
assert 33 + 9 == 42 and round(100 * 33 / 42) == 79
assert round(100 * 40 / 83) == 48 and round(100 * 35 / 76) == 46
mitoses = 3
assert 1 <= mitoses <= 4 and mitoses < 5
items = json.loads((base / "sources.json").read_text())["items"]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, d in items.items():
        data = (raw / k).read_bytes()
        assert (
            len(data) == d["bytes"] and hashlib.sha256(data).hexdigest() == d["sha256"]
        )
    for page, pdf, doi in zip(("epage", "bpage"), ("ejb", "pwW4377041578"), reports):
        assert (raw / pdf).read_bytes().startswith(b"%PDF")
        assert doi in (raw / page).read_text()
        assert items[pdf]["url"].split("://")[1] in (raw / page).read_text()
    assert "978-92-832-2413-6" in (raw / "who").read_text()
    assert (
        "9780323046282" in json.loads((raw / "openlibrary.org").read_text())["isbn_13"]
    )
print("18 checks, two reports, one new full audit")
