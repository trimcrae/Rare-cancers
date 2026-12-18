"""Replay checks with the standard library. For raw receipts also install pdftotext."""

import csv
import datetime
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / name).open()))
    for name in ("checks.csv", "coverage.csv")
]
assert [r["id"] for r in checks] == [f"kit31-{i:02}" for i in range(1, 57)]
assert [r["id"][-2:] for r in checks if r["status"] == "conflict_as_printed"] == [
    "04",
    "14",
    "15",
    "17",
    "27",
    "36",
    "46",
    "47",
    "49",
    "52",
]
items = json.loads((base / "sources.json").read_text())["items"]
assert len(coverage) == 18
for k, n in [("824533", 19), ("2332528", 16), ("2660921", 21)]:
    doi = "10.21203/rs.3.rs-" + k + "/v1"
    assert items["pdf" + k]["identifier"] == doi
    assert sum(r["report"] == doi for r in checks) == n
    assert {r["area"] for r in coverage if r["record"] == doi} == {
        "text",
        "tables",
        "figures",
        "linked sources",
        "supplements",
        "results",
    }
assert round(1400 / 603, 2) == 2.32
assert round(100 - 65 - 23.7, 1) == 11.3
assert round(2800 / 31) == 90
assert 46 + 9 + 2 + 1 == 58
assert round(sum([4, 5, 8, 10, 15, 16, 17]) / 7, 2) == 10.71
assert (datetime.date(2021, 9, 7) - datetime.date(2021, 8, 26)).days == 12
assert divmod(1727 - 1, 3) == (575, 1)
assert all(len(v["sha256"]) == 64 and v["checked"] for v in items.values())
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, v in items.items():
        b = (raw / k).read_bytes()
        assert len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"]

    def pdf(k):
        data = subprocess.check_output(["pdftotext", "-layout", str(raw / k), "-"])
        return " ".join(data.decode().split())

    def xml(k):
        return " ".join("".join(ET.parse(raw / k).getroot().itertext()).split())

    w, l, j = map(pdf, ["pdf824533", "pdf2332528", "pdf2660921"])
    assert "reviewed 177 EMC" in w and w.count("based on 117 cases") == 2
    assert "never received sunitinib" in w and "never received imatinib" in xml("urb")
    assert "treated with sunitinib with a prolonged response" in xml("urb")
    assert "not previously received sunitinib" in xml("wang")
    assert "48-year-old man" in l
    assert "#1 Y F 48 thigh Y (abdomen)" in pdf("s1")
    assert "#7 * Y M 48 thigh N" in pdf("s1")
    assert "in addition to sample #1" in xml("urb")
    assert "stable disease" in xml("jen")
    assert all(
        i in j for i in ["half a year", "1-year follow-up", "18-month follow-up"]
    )
    assert j.count("GTA") == 5 and "Anlotinib" not in j
    assert "Anlotinib" in xml("ji")
    assert "discourages adjuvant RT" in xml("nccnx")
    doc = zipfile.ZipFile(raw / "care").read("word/document.xml")
    assert "10d" in "".join(ET.fromstring(doc).itertext())
    seq = ET.parse(raw / "seq")
    assert (
        seq.findtext(".//GBFeature[GBFeature_key='CDS']/GBFeature_location")
        == "59..2989"
    )
    codon = seq.findtext(".//GBSeq_sequence")[58 + 1725 : 58 + 1728].upper()
    assert codon == "CTT" and codon[0] + "C" + codon[2] == "CCT"
print("56 comparisons across three Research Square versions")
