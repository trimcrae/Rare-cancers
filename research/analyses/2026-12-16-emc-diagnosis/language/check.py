"""Validate local reconciliation and optionally pinned public sources."""

import csv
import hashlib
import json
import re
import statistics
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
book = json.loads((HERE / "sources.json").read_text())
ids = book["identifiers"]
checks = list(csv.DictReader((HERE / "checks.csv").open()))
routes = list(csv.DictReader((HERE / "routing.csv").open()))
assert [r["id"] for r in checks] == [f"language-{i:02d}" for i in range(1, 27)]
assert {r["report"] for r in checks} <= {
    v.get("doi") or "PMID:" + k for k, v in ids.items()
}
assert [(int(r["rank"]), r["pmid"]) for r in routes] == list(
    zip((72, 73, 74, 75, 77), ("7447334", "3387620", "4088903", "470177", "7374077"))
)
assert 26 - (18 + 2 + 2 + 1 + 1 + 1) == 1
episodes = {1: 17, 2: 14, 3: 4, 4: 3, 5: 1, 7: 1}
assert sum(episodes.values()) == 40 and 40 - episodes[1] == 23
assert sum(x * y for x, y in episodes.items()) == 81
alive = [13, 14, 16]
years = [4, 5, 8, 10, 15, 16, 17] + alive
assert (
    sum(years) == 118
    and statistics.mean(years) == 11.8
    and statistics.median(years) == 13.5
)
assert round(statistics.mean(alive), 2) == 14.33 and statistics.mean(years) + 0.5 < 13.5
assert round(1400 / 603, 1) == 2.3
annual = [15, 12, 20, 11]
n = sum(annual)
assert (
    n == 58
    and round(n / sum([65.56, 66.13, 66.42, 66.6]), 3) == 0.219
    and round(n / 264, 3) == 0.220
)
assert [f for f in range(n) if round(f / (n - f), 2) == 0.81] == [26]
sites = [0, 0, 0, 1, 34, 16, 5, 2]
assert sum(sites) == n and [round(100 * s / n, 1) for s in sites] == [
    0,
    0,
    0,
    1.7,
    58.6,
    27.6,
    8.6,
    3.4,
]
six = [1345, 630, 1556, 442, 173, n]
bone = [152, 40, 9, 9, 6, 4, 4, 171]
assert sum(six) == 4204 and sum(bone) == 395
assert round(n * 100 / (sum(six) - sum(bone)), 3) == 1.523
print("Five historical leads and 26 checks, arithmetic and report links verified.")
if len(sys.argv) == 1:
    sys.exit()
assert len(sys.argv) == 2
raw = Path(sys.argv[1])
for k, v in book["files"].items():
    if "sha256" in v:
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k


def read(key):
    return (raw / key).read_text()


def obj(key):
    return json.loads(read(key))


orig = {r.findtext(".//PMID"): r for r in ET.parse(raw / "pm.xml").getroot()}
for r in routes:
    art = orig[r["pmid"]]
    assert not art.findall(".//AbstractText")
    assert r["title"] == (
        art.findtext(".//VernacularTitle") or obj("j79title")["items"][0]["title"]
    )
refs = {
    r.findtext(".//PMID"): " ".join(r.itertext())
    for r in ET.parse(raw / "refs.xml").getroot()
}
assert (
    "4, 5, 8, 10, 15, 16, and 17" in refs["1451062"]
    and "13, 14, and 16" in refs["1451062"]
)
assert "14 cases" in refs["7270148"] and "603 cases" in refs["7270148"]
assert "14%" in refs["12599237"] and "88% at 10 years" in refs["12599237"]
assert str(obj("j98cr")["message"]["volume"]) == "83"
for k in ["j83notice", "jfrnotice", "fcorrection"]:
    assert obj(k)["message"]["total-results"] == 0
for k, rid, num in [
    ("PMC3506900", "B4", 1),
    ("PMC3177793", "B1", 1),
    ("PMC4845627", "ref2", 2),
]:
    text = read(k)
    assert len(re.findall(r'2\.5%[^<]{0,50}<xref[^>]*rid="' + rid + '"', text)) == num
    ref = " ".join(ET.fromstring(text).find(f'.//ref[@id="{rid}"]').itertext())
    assert "Tsuneyoshi" in ref and "1981" in ref
rows = [
    " ".join(" ".join(r.itertext()).split())
    for r in ET.parse(raw / "fx").findall(".//tr")
]
emc = [
    r.split("chondrosarcoma ")[1]
    for r in rows
    if r.startswith("Extraskeletal myxoid chondrosarcoma ")
]
assert emc == ["15 12 20 11 58 0,220", "58,2 0,81 0,0 0,0 0,0 1,7 58,6 27,6 8,6 3,4"]
labels = [
    "Liposarcoma–dedifferentiated",
    "Myxofibrosarcoma",
    "• Undifferentiated pleomorphic sarcoma",
    "Synovial sarcoma",
    "Malignant peripheral nerve sheath tumour",
    "Extraskeletal myxoid chondrosarcoma",
    "All undifferentiated sarcoma of bone",
    "Leiomyosarcoma of bone",
    "Synovial sarcoma of bone",
    "Rhabdomyosarcoma of bone",
    "BCOR Sarcoma of bone",
    "Myoepithelioma of bone",
    "Liposarcoma of bone",
    "Other histological subtypes of bone sarcomas",
]
for label, val in zip(labels, six + bone, strict=True):
    assert any(
        " ".join(r.split()[:-6]) == label
        and r.split()[-2:-1] == [str(val)]
        and sum(map(int, r.split()[-6:-2])) == val
        for r in rows
        if r.split()[-2:-1] == [str(val)]
    ), label


def supp(k):
    with ZipFile(raw / k) as z:
        return "".join(ET.fromstring(z.read("word/document.xml")).itertext()).lower()


assert "extraskeletal myxoid chondrosarcoma9231/3" in supp("f2")
assert "mesenchymal chondrosarcoma" in supp(
    "f3"
) and "extraskeletal myxoid" not in supp("f3")
print(
    "Source hashes and selected XML, supplement and linked citation passages verified. Japanese scans require visual review."
)
