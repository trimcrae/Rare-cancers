"""Recalculate published comparisons. Optional argument is the source cache."""

import csv
import json
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
sources = json.loads((base / "sources.json").read_text())["items"]
ids = {sources[n + "cr"]["doi"] for n in ("21", "22", "28", "36", "37")}
assert {r["report"] for r in checks} == ids - {sources["21cr"]["doi"]}
assert all(r["root"] and all(r.values()) for r in checks)
assert len({r["id"] for r in checks}) == len(checks)
for doi in ids:
    assert sorted(r["area"] for r in coverage if r["record"] == doi) == [
        "figures",
        "linked sources",
        "results",
        "supplements",
        "tables",
        "text",
    ]
# Drilon Table 1, then Table 2 (curative-intent subset).
sites = [53, 15, 11 + 7]
assert sum(sites) == 86 and [round(100 * n / 86) for n in sites] == [62, 17, 21]
assert 18 + 9 == 27 and 10 + 9 == 19 and 51 + 22 == 73
assert round(100 * 19 / 73) == 26 and 100 - 58 == 42
# Saleh abstract, then Kilpatrick.
assert 10 - 1 == 9 and 4 + 1 == 5 and 7 + 3 == 10
assert round(100 * 13 / 16) == 81
# Oliveira Table 2 via 2026-12-16-emc-diagnosis/eleven/mayo.csv
sizes = [
    16,
    18,
    4,
    1.5,
    10,
    4.5,
    6,
    9,
    10,
    10,
    13.5,
    5,
    10,
    9,
    5,
    11,
    5,
    9,
    5.5,
    18.5,
    11,
    4,
    6.5,
]
equal = {i for i, size in enumerate(sizes, 1) if size == 10}
assert equal == {5, 9, 10, 13}
assert sum(x > 10 for x in sizes) == 6
assert equal & {1, 2, 9, 10, 11} == {9, 10}
assert equal & {1, 2, 3, 6, 9, 10, 11, 13, 15, 16, 20} == {9, 10, 13}
# HAL v1 descriptive shrinkage sensitivity.
shrinkage = 100 * (1 - 14 / 16)
assert shrinkage == 12.5 and shrinkage < 30
assert round(100 * (1 - 14 * 12 * 10 / (16 * 13 * 12)), 1) == 32.7
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for name, item in sources.items():
        b = (raw / name).read_bytes()
        assert len(b) == item["bytes"] and sha256(b).hexdigest() == item["sha256"], name
    for name in ("28pdf", "36pdf", "recistpdf"):
        assert (raw / name).read_bytes().startswith(b"%PDF")
    for n in ("21", "22", "28", "36", "37"):
        assert not json.loads((raw / (n + "oa")).read_text())["is_retracted"]
    story = json.loads((raw / "37api").read_text())["response"]["docs"][0][
        "abstract_s"
    ][0]
    assert all(
        x in story
        for x in ("16 × 13 × 12", "14 × 12 × 10", "six cycles", "twelve months")
    )
print(len(checks), Counter(r["status"] for r in checks))
