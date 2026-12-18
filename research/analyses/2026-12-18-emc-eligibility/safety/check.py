"""Verify offline. Optionally supply a directory of public source receipts."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
manifest = json.loads((here / "sources.json").read_text())
ids = (here / "plan.txt").read_text().splitlines()[1:]
assert set(ids) == set(manifest["identifiers"]) == {"32581063", "41852361"}


def rows(name, expected, size):
    with (here / name).open() as f:
        r = csv.DictReader(f)
        assert r.fieldnames == expected.split()
        data = list(r)
    assert len(data) == size and all(
        None not in row and all(row.values()) for row in data
    )
    return data


checks = rows(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
    27,
)
coverage = rows("coverage.csv", "record area locator assessment outcome", 18)
for n, r in enumerate(checks, 1):
    assert r["root"] == r["id"] == f"safety27-{n:02}"
    assert r["report"] == "pmid:" + ids[int(n > 21)]
for i in ids:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + i} == {
        "text",
        "results",
        "figures",
        "tables",
        "supplements",
        "linked sources",
    }
for k, v in manifest["items"].items():
    assert v["status"] == 200 and v["url"].startswith("https://")
    assert len(v["sha256"]) == 64 and v["bytes"] > 0
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        b = (raw / k).read_bytes()
        assert len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"], k

from itertools import combinations_with_replacement
from math import comb
from statistics import median, stdev

assert 4 + 2 + 1 + 1 == 3 + 5 == 1 + 5 + 2 == 8
assert 49 + 8 + 3 + 1 + 1 + 1 == 63
assert round(100 / 376, 1) == 0.3 and round(1200 / 17) == 71
assert 7 + 6 == 13 and 6 + 5 == 11
assert 128.5 == (7 * 104 + 300) / 8 > 121.215
assert (7 * 103.5 + 299.5) / 8 > 121.215
assert 8 * 121.21 - 7 * 104 < 242
assert [round(100 * n / d, 1) for n, d in [(0, 9), (6, 6), (3, 28), (0, 28)]] == [
    0,
    100,
    10.7,
    0,
]
assert 5 + 2 + 1 == 5 + 1 + 0 + 2 == 3 + 2 + 0 + 3 == 8
assert 4 + 1 + 0 + 4 == 9
fits = [
    v
    for v in combinations_with_replacement(range(6), 8)
    if v[0] == 0
    and v[-1] == 5
    and median(v) == 1
    and round(sum(v) / 8, 2) == 1.38
    and round(stdev(v), 2) == 1.69
]
assert fits == [(0, 0, 0, 1, 1, 2, 2, 5)]
if len(sys.argv) > 1:
    for k, counts in [("PMC7319774", [3, 4, 36, 1]), ("PMC12994008", [2, 1, 48, 0])]:
        s = ET.parse(raw / k)
        assert [
            len(s.findall(".//" + t))
            for t in ["table", "fig", "ref", "supplementary-material"]
        ] == counts
    for k in ["PMC7319774", "safetyxml"]:
        assert "104 to >300" in "".join(ET.parse(raw / k).getroot().itertext())
    first = (raw / "PMC7319774").read_text()
    for value in [
        "6/6 (83%)",
        "0/9 (10%)",
        "121.21",
        "1.38±1.69",
        "extraskeletal myxoid chondrosarcoma",
    ]:
        assert value in first
    assert "extraskeletal myxoid chrondosarcoma" in (raw / "PMC12994008").read_text()
    assert "middle initial" in (raw / "PMC7368468").read_text()
    assert [
        json.loads((raw / ("upd" + str(i))).read_text())["message"]["total-results"]
        for i in range(2)
    ] == [1, 0]


def fisher(a, b, c, d):
    def weight(i):
        return comb(b, i) * comb(d, a + c - i)

    return sum(weight(i) for i in range(a + c + 1) if weight(i) <= weight(a)) / comb(
        b + d, a + c
    )


assert [
    round(fisher(i, 9, 2, j), 3) for i, j in [(6, 6), (6, 8), (5, 8), (5, 6), (1, 6)]
] == [0.315, 0.153, 0.335, 0.608, 0.525]
print(len(checks), len(coverage), len(manifest["items"]))
