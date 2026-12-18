"""Validate the partial assessments offline and optionally verify raw receipts."""

import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / f).open())) for f in ("checks.csv", "coverage.csv")
]
assert [row["id"] for row in checks] == [f"safe30-{i:02}" for i in range(1, 35)]
reports = {row["report"] for row in checks}
assert len(reports) == 7 and len(coverage) == 42
for key in reports:
    rows = [r for r in coverage if r["record"] == key]
    assert {r["area"] for r in rows} == {
        "text",
        "results",
        "figures",
        "tables",
        "supplements",
        "linked sources",
    }
    assert any(r["outcome"] == "Unresolved" for r in rows)
assert {
    (r["report"], r["root"], r["stream"])
    for r in checks
    if r["status"] == "conflict_as_printed"
} == {
    ("PMID:31796520", "safe30-death", "mixed_context"),
    ("10.21276/apalm.3332", "safe30-taf", "secondary"),
}
assert 18 + 36 + 6 == 60 and (round(100 / 6, 1), round(100 / 60, 2)) == (16.7, 1.67)
assert [round(x / 60 * 100, 1) for x in (27, 22, 15)] == [45, 36.7, 25]
reduction = int(
    next(r["reported"] for r in checks if r["id"] == "safe30-07").split("%")[0]
)
assert reduction < 30 and 15 - 9 == 6 and 3 + 1 + 0 == 4
items = json.loads((base / "sources.json").read_text())["items"]
assert items["oxpdf"]["status"] == items["trpdf"]["status"] == 403
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, item in items.items():
        data = (raw / k).read_bytes()
        assert len(data) == item["bytes"]
        assert hashlib.sha256(data).hexdigest() == item["sha256"]

    def read(k):
        return json.loads((raw / k).read_text())

    for k in ("pdf", "ts0", "eppdf", "cpdf", "rpdf", "angpdf"):
        assert (raw / k).read_bytes().startswith(b"%PDF")
    assert read("trial")["hasResults"] is False
    assert (
        read("trial")["protocolSection"]["designModule"]["enrollmentInfo"]["count"]
        == 398
    )
    assert (
        read("trialcr")["message"]["reference"][8]["DOI"]
        == read("crp")["message"]["DOI"]
    )
    assert "t(9;17)(q22;q11)" in (raw / "ag").read_text()
    assert "17q11" in (raw / "n").read_text()
    assert "4/10 cases" in (raw / "st").read_text()
    x, y = [read(k)["message"] for k in ("cr1", "cr2")]
    assert x["title"] == y["title"] and x["alternative-id"] != y["alternative-id"]
    assert [x["page"], y["page"]] == ["e24", "e50"]
    assert "e50.21310350" in (raw / "child").read_text()
    assert "apical leakage" in read("pmed")["resultList"]["result"][0]["title"]
    assert not any(
        read(k)["is_retracted"] for k in ("oa0", "oa1", "oa2", "oa3", "trp", "oap")
    )
print("34 checks, seven partial records")
