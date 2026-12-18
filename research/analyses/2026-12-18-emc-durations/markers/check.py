"""Verify ledger, counts and optional local receipts. Images require human review."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())


def read(filename, fields):
    with (here / filename).open(encoding="utf8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == fields.split()
        rows = list(reader)
        assert all(None not in row and all(row.values()) for row in rows)
        return rows


checks = read(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
coverage = read("coverage.csv", "record area locator assessment outcome")
assert [r["id"] for r in checks] == [f"durmarkers-{i:02}" for i in range(1, 53)]
assert all(r["root"].startswith("durmarkers-") for r in checks)
assert {r["report"] for r in checks if r["status"] == "conflict_as_printed"} == {
    "pmid:9060841",
    "pmid:12598313",
}
ids = {"PMID:" + n for n in sources["identifiers"]}
assert ids == {r["record"] for r in coverage} == {r["report"].upper() for r in checks}
assert len(coverage) == 30
for key in ids:
    group = [r for r in coverage if r["record"] == key]
    assert {r["area"] for r in group} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "results",
        "linked sources",
    }
    assert any(r["outcome"] == "Unresolved" for r in group) == (
        key not in {"PMID:9060841", "PMID:12598313"}
    )

# Brody Table 1
rna, dna = {1, 19, 40, 51}, {1, 6, 38}
assert len(rna | dna) == 6 and dna - rna - {6} == {38}
assert 22 + 12 + 3 * 4 == 44 + 2 == 25 + 21
assert {1, 6, 19, 38} <= rna | dna
# Sjögren Tables 1 and 3. Count both metastases as specimens only.
assert sorted([42, 57, 52, 71, 57, 46, 55, 71, 69])[4] == 57
assert sorted([7, 11, 10, 14, 4, 12, 6, 22, 20])[4] == 11
local, distant = {1, 3, 7, 8, 9}, {2, 6, 7, 8, 9}
assert local & distant == {7, 8, 9} and len(local | distant) == 7
taf_samples = (4, 6, 6, 9)
assert len(taf_samples) == 4 and len(set(taf_samples)) == 3
fish, whole = {1, 2, 3, 4, 5, 7, 9}, {2, 4, 6, 8, 9}
assert len(fish | whole) == 9
gains = [{1, 4, 5, 7}, {1, 2, 4, 5, 6}, {4, 9}, {2, 3, 4, 8}, {2, 8}]
assert set.union(*gains) == fish | whole
for multiple in [5, 4]:
    assert sum(sum(i in g for g in gains) > 1 for i in range(1, 10)) == multiple
    assert all(len(group) >= 2 for group in gains) and len(set.union(*gains)) == 9
    gains[1].discard(5)
assert round(6900 / 685, 1) == 10.1 and 685 - 69 == 616
assert 1 + 18 - 14 - 2 == 3
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for name, info in sources["items"].items():
        data = (raw / name).read_bytes()
        assert (
            len(data) == info["bytes"]
            and hashlib.sha256(data).hexdigest() == info["sha256"]
        ), name
    for i in range(1, 11):
        assert (raw / f"p{i}.png").read_bytes().startswith(b"\x89PNG")
    for i in range(1, 6):
        assert (raw / f"fig{i}").read_bytes().startswith(b"\xff\xd8")
    refs = ET.parse(raw / "refs").findall("PubmedArticle")
    assert (
        refs[15].findtext(".//PMID") == "11156374"
        and refs[15].findtext(".//Volume") == "60"
    )
    assert refs[24].findtext(".//PMID") == "9060841"
    assert "contains exons 2b and 3 of TEC" in (raw / "gen2").read_text()
    assert "69 of 685" in (raw / "ep").read_text()
print("Verified 52 checks and 30 section assessments")
