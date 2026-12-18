"""Verify offline. Optionally supply a directory of public source receipts."""

import csv
import functools
import hashlib
import json
import operator
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
manifest = json.loads((here / "sources.json").read_text())
ids = (here / "plan.txt").read_text().splitlines()[1:]
assert set(ids) == set(manifest["identifiers"]) == {"36230786", "31796459"}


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
    25,
)
coverage = rows("coverage.csv", "record area locator assessment outcome", 18)
for n, r in enumerate(checks, 1):
    assert r["root"] == r["id"] == f"par27-{n:02}"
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

groups = [
    [48, 40],
    [52, 17, 6, 5, 5, 3],
    [49, 7, 21, 8, 3],
    [9, 28, 24, 27],
    [81, 7],
    [82, 6],
    [21, 10, 8, 8, 7, 5, 4, 4, 4, 3, 3, 2, 2, 2, 2, 1, 1, 1],
]
assert all(sum(g) == 88 for g in groups)
assert sum(groups[-1][:6]) == 59
assert 307 - 5 - 190 - 51 == 61
assert 35 + 24 + 18 == 53 + 24 == 4 + 73 == 77
assert 22 + 5 == 27 and 26 + 4 + 23 == 53
assert 4 + 1 + 6 == 11 and round(600 / 11, 1) == 54.5
assert 53 + 11 == 64 and 64 + 4 == 68
assert 2 + 2 + 1 + 1 == 6 and round(200 / 88, 1) == 2.3
if len(sys.argv) > 1:
    s = ET.parse(raw / "PMC9563272")
    assert [
        len(s.findall(".//" + t))
        for t in ["table", "fig", "ref", "supplementary-material"]
    ] == [4, 4, 21, 0]
    tables = [
        [["".join(c.itertext()).strip() for c in r] for r in t.findall("tbody/tr")]
        for t in s.findall(".//table")
    ]
    assert tables[2][13] == ["Extraskeletal Myxoid Chondrosarcoma", "2 (2.3%)"]
    entries = [v for t in tables[:3] for _, v in t if "%" in v]
    assert [int(v.split()[0]) for v in entries] == functools.reduce(
        operator.iadd, groups, []
    )

    def mismatch(v, d):
        return round(int(v.split()[0]) * 100 / d, 1) != float(
            v.split("(")[1].split("%")[0]
        )

    assert [v for v in entries if mismatch(v, 88)] == ["48 (54.6%)", "40 (45.4%)"] + [
        "4 (4.6%)"
    ] * 3
    treatment = [v for _, v in tables[3] if "%" in v]
    assert [v for v in treatment if mismatch(v, int(v.split("/")[1][:-1]))] == [
        "35 (45.4% = 35/77)",
        "6 (55.5% = 6/11)",
    ]
    for value in ["56.7%", "45.9%", "0.0008"]:
        assert all(value in (raw / k).read_text() for k in ["PMC9563272", "parotid"])
    assert "18 months postoperatively" in (raw / "bmj").read_text()
    assert "12 months" in (raw / "PMC6933961").read_text()
    assert json.loads((raw / "upd").read_text())["message"]["total-results"] == 0
print(len(checks), len(coverage), len(manifest["items"]))
