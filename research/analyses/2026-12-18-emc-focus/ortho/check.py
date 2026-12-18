"""Replay printed denominators, timing, coverage and optional source integrity."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / filename).open()))
    for filename in ("checks.csv", "coverage.csv")
]
items = json.loads((base / "sources.json").read_text())["items"]
keys = ["34", "35", "36", "42"]
reports = [items[k]["identifier"] for k in keys]
assert Counter(r["report"] for r in checks) == dict(zip(reports, [10, 11, 9, 6]))
assert [r["id"] for r in checks] == [f"or31-{i:02}" for i in range(1, 37)]
assert [r["id"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "or31-01",
    "or31-07",
    "or31-20",
    "or31-22",
    "or31-36",
]
assert len(coverage) == 24
for report in reports:
    assert {r["area"] for r in coverage if r["record"] == report} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }

assert [1925 + year for year in [52, 58, 61]] == [1977, 1983, 1986]
assert 1986 - 1983 == 1989 - 1986 == 3 and 1988 + 8 == 1996
# Table 3 in printed order, excluding the final index row.
ct = "MMMMMMMMMMG---"
mri = "MM--M--SMM-NMM"
biopsy = "EEA-ELL-EA----"
assert len(ct) == len(mri) == len(biopsy) == 14
assert ct.count("M") == 10 and mri.count("M") == 7
assert [i for i, (a, b) in enumerate(zip(ct, mri), 1) if a == "G" or b in "SN"] == [
    8,
    11,
    12,
]
assert Counter(biopsy) == {"E": 4, "A": 2, "L": 2, "-": 6}
assert round(400 / 14, 1) == 28.6 and 400 / 8 == 50
assert round(1400 / 603, 2) == 2.32
assert [round(100 * n / d) for n, d in [(40, 83), (35, 76)]] == [48, 46]
for k, receipt in items.items():
    assert receipt["checked"] and len(receipt["sha256"]) == 64
    if len(sys.argv) > 1:
        body = (Path(sys.argv[1]) / k).read_bytes()
        assert len(body) == receipt["bytes"]
        assert hashlib.sha256(body).hexdigest() == receipt["sha256"]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k in keys:
        html = (raw / k).read_text()
        assert items[k]["identifier"] in html and "電子付録 (0)" in html
        assert (raw / (k + "p")).read_bytes().startswith(b"%PDF")
        oa = json.loads((raw / (k + "oa")).read_text())
        cr = json.loads((raw / (k + "cr")).read_text())["message"]
        assert not oa["is_retracted"] and oa["cited_by_count"] == 0
        assert not cr.get("update-to") and not cr["relation"]
    assert "右足関節" in (raw / "36").read_text()
    record = json.loads((raw / "mats2").read_text())["results"][0]
    assert record["biblio"]["first_page"] == "292"
    assert record["biblio"]["last_page"] == "296"
print("36 checks across four partial AI reviews")
