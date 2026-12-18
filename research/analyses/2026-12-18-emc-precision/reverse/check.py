"""Check the four targeted records, receipt hashes and selected source rows."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

base = Path(__file__).resolve().parent


def read(name):
    with (base / name).open() as f:
        return list(csv.DictReader(f))


checks = read("checks.csv")
coverage = read("coverage.csv")
items = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"inv26-{i:02}" for i in range(1, 9)]
assert len(coverage) == 24
assert [r["id"] for r in checks if r["status"] == "conflict_as_printed"] == ["inv26-01"]
for pmid in ("34989160", "32028661", "27506935", "32987860"):
    assert sum(r["report"] == "pmid:" + pmid for r in checks) == (
        2 if pmid == "32987860" else 4 if pmid == "27506935" else 1
    )
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + pmid} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert (189 - 2, 287 - 2, 80 + 2, 196 + 2) == (187, 285, 82, 198)
assert (187 + 82, 285 + 198) == (269, 483)

if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for name, meta in items.items():
        data = (raw / name).read_bytes()
        assert (
            len(data) == meta["bytes"]
            and hashlib.sha256(data).hexdigest() == meta["sha256"]
        ), name
        if name.startswith("PMC"):
            rows = [
                ["".join(c.itertext()).strip() for c in row]
                for row in ET.fromstring(data).iter("tr")
            ]
            hits = [r for r in rows if "extraskeletal myxoid" in " ".join(r).lower()]
            assert len(hits) == 1
            assert {
                "PMC5308635": "612237",
                "PMC7073901": "TAF15",
                "PMC7600768": "TAF15",
                "PMC8801143": "TFG",
            }[name] in hits[0]
            if name == "PMC5308635":
                assert hits[0][-3:] == ["1", "0.768", "0.232"]
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "oncotarget-07-61054-s001.pdf"), "-"]
    ).decode()
    rows = re.findall(r"^ *(\d{6}) .*? +([HS]) +(\d+) +(\d+) *$", pdf, re.MULTILINE)
    assert len(rows) == len({r[0] for r in rows}) == 35
    assert ("612237", "H", "2", "2") in rows and "H: Haematological, S:Solid" in pdf
    assert [
        sum(int(r[i]) for r in rows if r[1] == group) for group in "HS" for i in (3, 2)
    ] == [189, 287, 80, 196]
    assert (
        "soft tissue sarcomas"
        in json.loads((raw / "24746215").read_text())["resultList"]["result"][0][
            "abstractText"
        ]
    )
