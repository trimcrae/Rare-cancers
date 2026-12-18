"""Replay the fusion case comparisons with optional cached originals."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
checks, areas = [
    list(csv.DictReader((base / file).open()))
    for file in ["checks.csv", "coverage.csv"]
]
assert [r["id"] for r in checks] == [f"fus31-{i:02}" for i in range(1, 13)]
reports = Counter(r["report"] for r in checks)
assert sorted(reports.values()) == [2, 4, 6]
for key in reports:
    assert {r["area"] for r in areas if r["record"] == key} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert sum(r["outcome"] == "Unresolved" for r in areas) == 12
assert round(100 * (1 - 0.05 ** (1 / 3)), 1) == 63.2
assert round(400 / 22) == 18
assert [21 * 4, 13 * 4] == [84, 52]
groups = [
    [88, 56, -96, 11, 46, 41, 25, 5, 95, -4, 2, 55, 66, 62, 7, 34],
    [3, 18, -12, -99, 11, -7, 2],
]
# Negative durations mark deaths of any cause.
for g, expected in zip(groups, [(5, 15), (1, 5)]):
    assert (
        sum(abs(v) > 60 for v in g),
        len(g) - sum(-60 <= v < 0 for v in g),
    ) == expected

items = json.loads((base / "sources.json").read_text())["items"]
for name, d in items.items():
    assert d["checked"] and len(d["sha256"]) == 64
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / name).read_bytes()
        assert (
            len(data) == d["bytes"] and hashlib.sha256(data).hexdigest() == d["sha256"]
        )
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    assert "電子付録 (0)" in (raw / "jstage").read_text()
    assert (raw / "pdf").read_bytes().startswith(b"%PDF")
    for k in ["corl", "corj", "corc"]:
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
    table = ET.parse(raw / "PMC4015728").find(".//table")
    rows = [
        ["".join(c.itertext()).strip() for c in row]
        for row in table.findall(".//tbody/tr")
    ]
    assert len(rows) == 26
    for part, n in zip([rows[:16], rows[16:23], rows[23:24], rows[24:]], [4, 5, 1, 2]):
        assert (
            sum(
                r[4] in ("moderate", "high") and r[5].startswith(("moderate", "severe"))
                for r in part
            )
            == n
        )
    assert [
        int(r[-1]) * (-1 if r[-2] in ("DOD", "DUK") else 1) for r in rows[:23]
    ] == groups[0] + groups[1]
print("12 comparisons across three records")
