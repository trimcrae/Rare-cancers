"""Verify local cardiac case arithmetic and optionally the source files."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
sources = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"cardiac36-{i:02}" for i in range(1, 28)]
assert [r["report"] for r in checks] == ["PMID:11259746"] * 26 + ["W3126313433"]
assert [r["id"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "cardiac36-11",
    "cardiac36-13",
]
assert checks[23]["root"] == checks[24]["root"]
assert len(coverage) == 12
for key in {r["report"] for r in checks}:
    rows = [r for r in coverage if r["record"] == key]
    assert {r["area"] for r in rows} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert all(r["outcome"] == "Unresolved" for r in rows) == (key == "W3126313433")
assert 46 - 40 == 6 and 9 + 7 == 16
total = 24 + 10
metastases = 5 + 6
assert metastases == 4 + 5 + 2
both = 6
other = metastases - both
assert [
    (n, total - n)
    for n in range(both, total - other + 1)
    if 85.5 <= 100 * both / n < 86.5 and 18.5 <= 100 * other / (total - n) < 19.5
] == [(7, 27)]
for name, item in sources.items():
    assert item["url"].startswith("https://") and len(item["sha256"]) == 64
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / name).read_bytes()
        assert len(data) == item["bytes"]
        assert hashlib.sha256(data).hexdigest() == item["sha256"], name
if len(sys.argv) > 1:
    import fitz

    raw = Path(sys.argv[1])
    with fitz.open(raw / "cmj.pdf") as doc:
        assert len(doc) == 4 and len(doc[1].get_images()) == 3
        pages = [re.sub(r"[-\s]", "", p.get_text()).lower() for p in doc]
        for page, tokens in zip(
            pages,
            [
                ["ageof40", "46yearold", "sevenmonthslater"],
                ["8×6cm", "8×3cm", "10x7cm", "largenuclei"],
                ["smallhyperchromaticovalnuclei", "sixteenmonths", "86%vs19%"],
                ["ozakit", "1996;122:6258"],
            ],
            strict=True,
        ):
            assert all(t in page for t in tokens), tokens
    assert sources["cmj.pdf"]["url"] in (raw / "frames").read_text()
    records = json.loads((raw / "ozaki.json").read_text())["resultList"]["result"]
    assert {r["pageInfo"] for r in records} == {"625-628", "629-632"}
    assert {r["doi"] for r in records} == {"10.1007/bf01221195"}
    assert all(
        "86%" in r["abstractText"] and "19%" in r["abstractText"] for r in records
    )
    assert re.search('86%.{0,150}19%.{0,25}href="#b2', (raw / "geyer.html").read_text())
    idx = json.loads((raw / "sibling.json").read_text())["abstract_inverted_index"]
    assert {"ventricular", "ankle.", "myxoma.", "gelatinous"} <= set(idx)
    article = ET.parse(raw / "pm0400.xml").find(".//MedlineCitation[PMID='11259746']")
    assert article is not None and article.find(".//CommentsCorrections") is None
print("Verified cardiac case arithmetic, 26 checks and one provisional overlap check")
