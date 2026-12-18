"""Offline audit of the extraction and optional cached responses."""

import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
assert [r["id"] for r in checks] == [f"gap28-{n:02}" for n in range(1, 18)]
assert [r["id"] for r in checks if r["status"] == "conflict_as_printed"] == ["gap28-09"]
assert (
    {r["record"] for r in coverage}
    == {r["report"] for r in checks}
    == {"PMID:17302560"}
)
assert {r["area"] for r in coverage} == {
    "text",
    "results",
    "tables",
    "supplements",
    "figures",
    "linked sources",
}
assert round(205 / 63, 1) == 3.3 and 30 / 20 == 1.5
sources = json.loads((base / "sources.json").read_text())["items"]
assert len(sources) == 21
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    html = (raw / "pocket2").read_text()
    assert html.count("C28/I2") == 3 and "17302560" in html
    for name, meta in sources.items():
        data = (raw / name).read_bytes()
        assert (
            len(data) == meta["bytes"]
            and hashlib.sha256(data).hexdigest() == meta["sha256"]
        )
        if name.endswith(".jpg"):
            assert meta["url"] in html and data.startswith(b"\xff\xd8")
        if name.endswith("core") or name == "series":
            record = json.loads(data)["resultList"]["result"][0]
            assert record["pmid"] == ("10366145" if name == "series" else name[:-4])
            assert record["abstractText"]
    cells = (raw / "cells").read_text()
    assert all(x in cells for x in ["CVCL_0187", "C28/I2", "Rib, costal cartilage"])

    def sequence(key):
        return "".join((raw / key).read_text().splitlines()[1:])

    assert len(sequence("Q92570")) + 159 == 785
    gap = sequence("P04406")
    assert len(gap) == 335 and gap[219:227] == "VIPELNGK"
    for pos, label in zip(
        [21, 56, 108, 140, 187, 228, 255, 255, 264],
        [
            "AAFNSGK",
            "FHGTVK",
            "AGAHLQGGAK",
            "YDNSLK",
            "TVDGPSGK",
            "LTGMAFR",
            "YDDIK",
            "YDDIKK",
            "QASEGPLK",
        ],
    ):
        assert gap.startswith(label, pos - 1)
print("17 checks, six coverage rows, one model label conflict")
