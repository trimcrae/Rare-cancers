"""Offline validation and optional XML replay from the receipt cache."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / name).open()))
    for name in ("checks.csv", "coverage.csv")
]
assert [row["id"] for row in checks] == [f"sup30-{i:02}" for i in range(1, 7)]
assert checks[3]["root"] == checks[4]["root"] == "sup30-kim"
assert len(coverage) == 18
for key in ("PMID:18855877", "PMID:25540867", "PMID:24349382"):
    rows = [row for row in coverage if row["record"] == key]
    assert len({row["area"] for row in rows}) == 6
    assert any(row["outcome"] == "Unresolved" for row in rows) == (
        key != "PMID:24349382"
    )
assert 145 - 33 - 7 == 105
assert (22 + 39, 27 + 41) == (61, 68)
assert [round(100 * n / 105) for n in (61, 68)] == [58, 65]
assert [n for n in (1, 2, 3) if 1 - 1 / n <= 0.5] == [1, 2]
assert 25 + 20 - 3 == 42 and 42 - 2 - 1 == 39
items = json.loads((base / "sources.json").read_text())["items"]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for name, item in items.items():
        if "error" in item:
            continue
        data = (raw / name).read_bytes()
        assert len(data) == item["bytes"]
        assert hashlib.sha256(data).hexdigest() == item["sha256"], name
    for name in ("kimnotice", "18855877updates", "25540867notice"):
        assert not json.loads((raw / name).read_text())["message"]["total-results"]
    for name in ("18855877id", "25540867id"):
        assert len(json.loads((raw / name).read_text())["records"][0]["versions"]) == 1
    for name in ("PMC5505649versions", "PMC4429309versions"):
        root = ET.parse(raw / name)
        assert root.findtext("{*}IsTruncated") == "false"
        assert len(root.findall(".//{*}Key")) == 3

    def table(name, i):
        source = ET.parse(raw / name).findall(".//table")[i]
        return [
            ["".join(cell.itertext()).strip() for cell in row]
            for row in source.findall(".//tr")
            if len(row)
        ]

    kim = table("PMC3859621", 0)[2:]
    assert len(kim) == 17
    assert [sum(int(row[i].split()[0]) for row in kim) for i in (1, 2, 4)] == [
        105,
        61,
        68,
    ]
    first, second = [
        {row[0]: row[1:4] for row in table("PMC4429309", i)[1:]} for i in (0, 1)
    ]
    common = first.keys() & second.keys()
    assert common == {"204602_at", "205204_at", "208116_s_at"}
    assert all(first[k][:2] == second[k][:2] for k in common)
    probes = {**first, **second}
    assert len(probes) == 42
    assert len({v[2] for v in probes.values()} - {"---"}) == 39
    tables = [table("PMC5505649", i) for i in (0, 1, 2, 4)]
    assert [
        next(int(r[1].split()[0]) for r in t if r[0].startswith("Synovial"))
        for t in tables
    ] == [3, 5, 5, 3]
    assert next(r[1:5] for r in tables[-1] if r[0] == "Chondrosarcoma") == [
        "3",
        "1",
        "5.96",
        "1",
    ]
print("Verified 6 checks, 3 reports")
