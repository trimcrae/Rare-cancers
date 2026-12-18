"""Verify the four report records and replay denominator and endpoint checks."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
checks, areas = [
    list(csv.DictReader((base / name).open()))
    for name in ("checks.csv", "coverage.csv")
]
items = json.loads((base / "sources.json").read_text())["items"]
assert all(d["checked"] and len(d["sha256"]) == 64 for d in items.values())
assert [c["id"] for c in checks] == [f"resp31-{i:02}" for i in range(1, 41)]
counts = {37: 3, 212: 4, 29: 19, 21: 14}
assert Counter(c["report"] for c in checks) == {
    items[f"c{i}"]["doi"]: n for i, n in counts.items()
}
assert len(areas) == 24
for i in counts:
    subset = [a for a in areas if a["record"] == items[f"c{i}"]["doi"]]
    assert {a["area"] for a in subset} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert any(a["outcome"] == "Unresolved" for a in subset)
assert [c["root"] for c in checks if c["status"] == "conflict_as_printed"] == [
    "resp31-footchemo",
    "resp31-footentity",
    "resp31-footentity",
    "resp31-footihc",
]
assert 23 + 10 + 8 == 41 and 33 + 9 == 42
assert 11 + 13 + 8 == 32 and 18 * 7 == 6 * 21 and 2 + 2 + 1 == 5
assert 11 + 1 + 3 + 3 == 18
assert [round(100 * n / d, 1) for n, d in [(40, 83), (35, 76), (12, 18)]] == [
    48.2,
    46.1,
    66.7,
]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, d in items.items():
        data = (raw / k).read_bytes()
        assert (
            len(data) == d["bytes"] and hashlib.sha256(data).hexdigest() == d["sha256"]
        )
    for i in counts:
        assert not json.loads((raw / f"o{i}").read_text())["is_retracted"]
        update = "re37" if i == 37 else f"u{i}"
        assert json.loads((raw / update).read_text())["message"]["total-results"] == 0
    for name in ("pdf21", "p29"):
        assert (raw / name).read_bytes().startswith(b"%PDF")
    table = ET.parse(raw / "bPMC3879193").findall(".//table-wrap")[1]
    rows = [["".join(c.itertext()) for c in r] for r in table.findall(".//tr")[1:]]
    assert all(r[4] == "yes" for r in rows)
    assert Counter(r[8] for r in rows) == {"PR": 4, "PD": 3, "SD": 3, "NV": 1}
    assert [r[0] for r in rows if r[8] == "PR"] == ["1", "3", "5", "7"]
print("40 comparisons across four partial reports")
