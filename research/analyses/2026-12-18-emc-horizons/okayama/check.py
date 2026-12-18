"""Check the dossier offline or supply its raw directory."""

import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / name).open()))
    for name in ("checks.csv", "coverage.csv")
]
assert [r["id"] for r in checks] == [f"oka29-{i:02}" for i in range(1, 20)]
assert all(r["report"] == "PMID:28187993" for r in checks)
assert [r["stream"] for r in checks] == ["primary"] * 9 + ["secondary"] * 10
assert [r["domain"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "Cytoband"
]
assert len(coverage) == 6 and all(r["record"] == "PMID:28187993" for r in coverage)
assert {r["area"] for r in coverage} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
assert 3 * 12 == 36 < 5 * 12 and 500 / 50 == 10 > 40 / 20
assert 57 + 29 == 86 and round(100 * (24 + 20) / 86) == 51
assert round(1200 / 28) == 43 and round(1500 / 18, 1) == 83.3
assert 15 + 3 == 11 + 1 + 3 + 3 == 18 and 32 + 7 == 39
items = json.loads((base / "sources.json").read_text())["items"]
assert set(items) == {"28187993pdf2", "hematep", "hematcr"}
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, receipt in items.items():
        data = (raw / key).read_bytes()
        assert len(data) == receipt["bytes"]
        assert hashlib.sha256(data).hexdigest() == receipt["sha256"]
    assert (raw / "28187993pdf2").read_bytes().startswith(b"%PDF")
    ep = json.loads((raw / "hematep").read_text())["resultList"]["result"][0]
    cr = json.loads((raw / "hematcr").read_text())["message"]
    assert ep["doi"] == cr["DOI"] == "10.1016/j.jos.2016.12.011"
    assert ep["hasSuppl"] == "N" and ep["firstPublicationDate"] == "2017-02-08"
    assert len(cr["reference"]) == 25 and not cr["relation"]
    assert "q21" in cr["reference"][11]["article-title"]
print("19 comparisons, one Tier 1 case")
