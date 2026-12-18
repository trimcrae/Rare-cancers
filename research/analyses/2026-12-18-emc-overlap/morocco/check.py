"""Replay arithmetic offline and optionally verify raw public evidence."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent


def rows(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


checks = rows("checks.csv")
coverage = rows("coverage.csv")
assert [r["id"] for r in checks] == [f"MA28-{i:02}" for i in range(1, 27)]
assert len(coverage) == 12
for key in ("PMID:36164527", "PMID:26849082"):
    assert {r["area"] for r in coverage if r["record"] == key} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert sum(r["report"] == key for r in checks) == (18 if key.endswith("27") else 8)
assert 13 + 11 - 15 == 9
assert 111 + 100 == 50 + 57 + 61 + 39 + 4 == 155 + 31 + 10 + 7 + 8 == 211
assert 74 + 59 + 69 + 9 == 70 + 4 + 59 + 69 + 9 == 211
assert 63 + 40 + 96 + 1 + 11 + 4 == 215 and 215 + 15 == 230
assert 74 + 55 + 96 + 1 == 226 and 35 + 3 + 29 + 6 == 73
assert 21 + 4 + 3 == 28 and round(3500 / 63) == 56
assert 14 + 23 + 4 + 7 + 3 + 42 + 1 + 1 + 1 == 96
assert 23 - 15 - 3 == 5 and 10 + 1 + 33 + 8 + 3 == 55
assert [round(100 * x) for x in (80 / 135, 60 / 66, 80 / 86, 60 / 115, 140 / 201)] == [
    59,
    91,
    93,
    52,
    70,
]
assert round((80 / 135 + 60 / 66) / 2, 3) == 0.751
for tp, tn, area, rates in [
    (86, 106, 0.953, [91, 100, 100, 92]),
    (89, 60, 0.751, [94, 57, 66, 91]),
]:
    vals = tp / 95, tn / 106, tp / (tp + 106 - tn), tn / (tn + 95 - tp)
    assert [round(100 * x) for x in vals] == rates
    assert round(sum(vals[:2]) / 2, 3) == area
assert round((0.9 - 0.74) / (1 - 0.74), 3) == 0.615
assert round(10 * 8**2 / (9 * 1 * 8 * 2), 2) == 4.44
assert 32 + 99 == 23 + 108 == 211 - 80
assert [round(100 * n / 131, 1) for n in (32, 23)] == [24.4, 17.6]
assert 6 / 8 == 0.75 and 16 + 7 + 1 + 2 == 26 and 15 + 3 == 18
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, meta in json.loads((here / "sources.json").read_text())["items"].items():
        data = (raw / key).read_bytes()
        assert (
            len(data) == meta["bytes"]
            and hashlib.sha256(data).hexdigest() == meta["sha256"]
        ), key
    for key, counts in [("PMC9508571", [48, 7, 7, 0]), ("PMC4803597", [104, 3, 1, 0])]:
        x = ET.parse(raw / key)
        assert [
            len(x.findall(".//" + t))
            for t in ("ref", "fig", "table-wrap", "supplementary-material")
        ] == counts
        s = " ".join("".join(x.getroot().itertext()).split())
        if key == "PMC9508571":
            assert (
                "one extraskeletal myxoid chondrosarcoma" in s
                and "FISH has no impact" in s
            )
        else:
            hits = [
                " ".join(t.itertext())
                for t in x.findall(".//tr")
                if "NR4A3" in "".join(t.itertext())
            ]
            assert len(hits) == 3 and sum("bZIP" in t for t in hits) == 2
            assert "TFC12-NR4A3" in hits[1]
    for key, gene in zip(
        ["Q92570", "Q99081", "Q01844", "Q92804"], ["NR4A3", "TCF12", "EWSR1", "TAF15"]
    ):
        x = json.loads((raw / key).read_text())
        assert x["genes"][0]["geneName"]["value"] == gene
        if gene == "NR4A3":
            assert sum(i.get("description") == "NR C4-type" for i in x["features"]) == 2
    assert "first 108 amino acids" in (raw / "11156374ep").read_text()
    assert "entire coding region of TEC" in (raw / "TAF2N").read_text()
print("Verified 26 MA28 comparisons.")
