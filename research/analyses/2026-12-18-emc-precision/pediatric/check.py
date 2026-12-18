"""Check packet offline, optionally supplying the raw source directory."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
manifest = json.loads((here / "sources.json").read_text())
items = manifest["items"]
assert set(manifest["identifiers"]) == {"37771132"}
assert (here / "plan.txt").read_text().splitlines()[-1] == "37771132"


def load(name, header, size):
    with (here / name).open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == header.split()
        rows = list(reader)
    assert len(rows) == size and all(None not in r and all(r.values()) for r in rows)
    return rows


checks = load(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
    15,
)
coverage = load("coverage.csv", "record area locator assessment outcome", 12)
for n, r in enumerate(checks, 1):
    assert r["root"] == r["id"] == f"pediatric26-{n:02}"
    assert r["report"] == "pmid:37771132"
assert {r["record"] for r in coverage} == {"PMID:37771132"}
assert {r["area"] for r in coverage} == {
    "text",
    "results",
    "tables",
    "figures",
    "supplements",
    "linked sources",
}
for k, v in items.items():
    assert v["status"] == 200 and v["url"].startswith("https://")
    assert len(v["sha256"]) == 64 and v["bytes"] > 0
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        blob = (raw / k).read_bytes()
        assert (
            len(blob) == v["bytes"] and hashlib.sha256(blob).hexdigest() == v["sha256"]
        )

assert 24 / 78 < 1 / 3 < 30 / 85
assert round(100 * (30 / 85 - 24 / 78), 2) == 4.52
assert 117 + 28 == 145 == 40 + 36 + 69
assert [round(100 * n / 145) for n in [40, 36, 69]] == [28, 25, 48]
assert 40 - 39 == 1 and 36 - 21 - 1 == 21 - 7
if len(sys.argv) > 1:
    s = ET.parse(raw / "PMC10800079")
    assert [
        len(s.findall(".//" + tag))
        for tag in ("fig", "table", "supplementary-material", "ref")
    ] == [6, 4, 1, 33]
    table = [
        [c.text for c in row] for row in s.findall(".//table")[0].findall("tbody/tr")
    ]
    name = "Chondrosarcoma, extraskeletal myxoid"
    assert len(table) == 32 and table[3] == [name, "1", "1", "0"]
    assert all(int(t) == int(a) + int(b) for _, t, a, b in table)
    assert [sum(int(r[j]) for r in table[:-2]) for j in (1, 2, 3)] == [78, 54, 24]
    assert table[-2][1:] == ["7", "1", "6"]
    with zipfile.ZipFile(raw / "supp") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
    rows = [
        [
            "".join(t.text or "" for t in c.findall(".//{*}t")).strip()
            for c in tr.findall("{*}tc")
        ]
        for tr in doc.findall(".//{*}tr")
    ][1:]
    assert len(rows) == 85 and sum(r[0] == "EQA" for r in rows) == 7
    assert [r for r in rows if r[0] == name or "NR4A3" in r[2]] == [
        [name, "Knee", "EWSR1::NR4A3", "I"]
    ]
    assert Counter(r[3] for r in rows) == {"I": 39, "II": 21, "III": 25}
    assert "tumors carrying a canonical driver fusion" in (raw / "haglund").read_text()
print(len(checks), len(coverage), len(items))
