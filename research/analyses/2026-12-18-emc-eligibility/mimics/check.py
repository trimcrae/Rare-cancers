"""Offline validation. Supply a source directory and openpyxl for row replay."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent
manifest = json.loads((here / "sources.json").read_text())
ids = (here / "plan.txt").read_text().splitlines()[1:]
assert len(ids) == 3 and set(ids) == set(manifest["identifiers"])


def rows(name, size):
    with (here / name).open() as f:
        records = list(csv.DictReader(f))
    assert len(records) == size and all(all(r.values()) for r in records)
    return records


checks = rows("checks.csv", 16)
coverage = rows("coverage.csv", 20)
for i, r in enumerate(checks, 1):
    assert r["id"] == r["root"] == f"mimic27-{i:02}"
    assert r["report"] == "pmid:" + ids[int(i > 9) + int(i > 12)]
for p in ids:
    parts = [r for r in coverage if r["record"] == "PMID:" + p]
    assert {r["area"] for r in parts} == {
        "text",
        "results",
        "tables",
        "figures",
        "supplements",
        "linked sources",
    }
    assert any(r["outcome"] == "Unresolved" for r in parts) == (p != ids[0])
for k, v in manifest["items"].items():
    assert v["status"] == 200 and v["url"].startswith("https://")
    assert len(v["sha256"]) == 64 and v["bytes"] > 0
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        b = (raw / k).read_bytes()
        assert len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"]
assert 21 == 11 + 10 != 22 and 11 + 14 == 25 and 3 + 5 == 8
assert 57 == 15 + 13 + 29 != 58
assert 74 + 13 == 46 + 41 == 87

if len(sys.argv) > 1:
    import openpyxl

    def sheet(name):
        return list(openpyxl.load_workbook(raw / name, data_only=True).active.values)

    data = sheet("2_13569_2019_113_MOESM1_ESM.xlsx")
    all_rows = [r[i : i + 7] for r in data[1:] for i in (0, 8) if r[i]]
    assert len(all_rows) == len({r[0] for r in all_rows}) == 228
    skin = [r for r in all_rows if r[1] in ("AFX", "PDS", "BCC", "cSCC")]
    assert Counter(r[2] for r in skin) == {"P": 57, "R": 2, "U": 2}
    assert {101176, 101174, 101166, 101152, 101158} - {r[0] for r in all_rows} == {
        101174
    }
    index = {r[0]: r for r in all_rows if r[1] == "EMCS"}
    assert set(index) == {r[0] for r in data[52:61]}
    other = {r[0]: r for r in sheet("previous.xlsx")[80:90]}
    assert len(index) == 9 and set(other) - set(index) == {98358}
    sites = {
        "Upper limb girdle": "shoulder girdle",
        "Upper extremity": "forearm",
        "U": "N/A",
        "Lower extremity": "thigh",
        "Foot": "foot",
    }
    ref = {r[9]: r for r in sheet("class4.xlsx")[1:] if r[9]}
    val = {r[14] for r in sheet("class6.xlsx")[1:]}
    numbers = set()
    for k, r in index.items():
        s = other[k]
        assert s[5] == "Extraskeletal myxoid chondrosarcoma" and s[6] == "FFPE"
        assert r[2] == "P" and s[3] == "Primary" and s[2][0].lower() == r[4]
        lo, hi = map(int, r[3].split("-"))
        assert lo <= s[1] <= hi and s[4].endswith(sites[r[5]])
        assert r[6] == "450k" and s[8].endswith(r[6])
        assert s[7] not in val and ref[s[7]][4] == s[5]
        numbers.add(int(ref[s[7]][0].split()[-1]))
    assert numbers == {422, 651, *range(665, 671), 935}
    ages = [other[k][1] for k in index]
    assert (min(ages), median(ages), max(ages)) == (42, 57, 79)
    for key in ("2_cr", "9_cr", "update6"):
        assert json.loads((raw / key).read_text())["message"]["total-results"] == 0
print("16 checks across three reports")
