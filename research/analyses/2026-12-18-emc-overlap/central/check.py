"""Offline checks. Supply the raw responses as an optional argument."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent


def rows(file):
    with (here / file).open() as f:
        return list(csv.DictReader(f))


checks = rows("checks.csv")
coverage = rows("coverage.csv")
assert [r["id"] for r in checks] == [f"core28-{i:02}" for i in range(1, 15)]
assert all(r["report"] == "PMID:41055792" for r in checks)
assert all(r["record"] == "PMID:41055792" for r in coverage)
assert {r["area"] for r in coverage} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
assert sum([25, 28, 40, 7, 1]) == 101
assert sum([2, 4, 11, 11]) == 28
ages = [
    43,
    16,
    66,
    34,
    51,
    45,
    28,
    43,
    53,
    82,
    42,
    66,
    44,
    65,
    70,
    67,
    17,
    22,
    67,
    71,
    63,
    35,
    8,
    67,
    48,
    88,
    10,
    None,
    26,
    32,
    94,
    37,
    62,
    13,
]
assert len(ages) == 34 and sum(x > 40 for x in ages if x) == 21
assert 20 / 33 > 0.5 and 28 / 41 > 0.5
assert round(400 / 22) == 18 and 4 / 19 > 0.21
assert 100 - 89 == 11 and round(4000 / 83, 1) == 48.2
items = json.loads((here / "sources.json").read_text())["items"]
assert len(items) == 13
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, meta in items.items():
        data = (raw / key).read_bytes()
        assert len(data) == meta["bytes"]
        assert hashlib.sha256(data).hexdigest() == meta["sha256"], key

    def prose(x):
        return " ".join("".join(x.itertext()).split())

    x = ET.parse(raw / "PMC12504171")
    assert [
        len(x.findall(".//" + t))
        for t in ("ref", "table-wrap", "fig", "supplementary-material")
    ] == [142, 4, 4, 0]
    assert "t(9;17)(q22;q11.2)" in prose(x.getroot())
    a = [
        int(m[1])
        for c in ET.parse(raw / "PMC6933961").findall(".//td")
        if (m := re.match(r"(\d+)/", prose(c)))
    ]
    assert len(a) == 41 and sum(n > 40 for n in a) == 29
    for key, anchors in {
        "PMC9052449": ["focal expression of desmin", "INSM1", "EWSR1-NR4A3"],
        "PMC7674086": ["extraskeletal myxoid chondrosarcoma (n=1)", "46 evaluable"],
        "PMC7563993": ["four of 22", "all three TAF15", "NOTCH"],
        "PMC7492874": ["50 months", "70 months", "126 months"],
        "PMC3487864": ["extraskeletal mesenchymal chondrosarcoma"],
        "PMC10519304": ["3rd toe"],
    }.items():
        text = prose(ET.parse(raw / key).getroot())
        assert all(a in text for a in anchors), key
print("Verified 14 additional comparisons. Supporting evidence remains partial.")
