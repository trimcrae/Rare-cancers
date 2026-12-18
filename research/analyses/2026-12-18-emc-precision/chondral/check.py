"""Offline table and arithmetic checks. Optional saved public response directory."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

base = Path(__file__).resolve().parent
doi = "10.5603/ocp.114539"
record = "DOI:" + doi
assert (base / "plan.txt").read_text().splitlines()[-1] == record


def rows(name, fields):
    with (base / name).open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == fields.split()
        data = list(reader)
        assert all(None not in r and all(r.values()) for r in data)
        return data


checks = rows(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
coverage = rows("coverage.csv", "record area locator assessment outcome")
assert len(checks) == 21 and len(coverage) == 13
shared = {3: "reviewfig-rev-order", 9: "im2-six", 12: "im2-line"}
for i, r in enumerate(checks, 1):
    key = f"polish26-{i:02}"
    assert r["report"] == doi and r["id"] == key
    assert r["root"] == shared.get(i, key)
    assert r["stream"] in {"secondary", "downstream"}
    assert r["status"] in {
        "compatible",
        "unresolved",
        "conditional",
        "conflict_as_printed",
    }
    assert (r["status"] == "conflict_as_printed") == (i == 15)
assert {r["area"] for r in coverage} == {
    "text",
    "tables",
    "figures",
    "results",
    "supplements",
    "linked sources",
}
for r in coverage:
    assert r["record"] == record and r["outcome"] in {
        "Checked",
        "Unresolved",
        "Not applicable",
    }

assert 19 + 5 == 24 and 23 - 6 - 13 == 4
assert round(1600 / 23, 1) == 69.6 and round(100 * 22 / 23 * 16 / 20) == 77
assert 77 not in [round(100 * n / 23) for n in range(24)]
assert 69 + 36 == 105 and 10 + 4 == 14
assert 4 + 16 + 2 == 22 and [round(400 / n) for n in (22, 23)] == [18, 17]
assert round(2000 / 22, 1) == 90.9
assert [round(100 * n / 26) for n in (9, 6, 5)] == [35, 23, 19]

s = json.loads((base / "sources.json").read_text())
assert s["identifiers"][record]["doi"] == doi
items = s["items"]
assert len(items) == 41
for k, item in items.items():
    assert k == item["key"] and item["checked"] and item["url"].startswith("https://")
    assert len(item["sha256"]) == 64 and item["bytes"] > 0
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        b = (raw / k).read_bytes()
        assert (
            len(b) == item["bytes"] and hashlib.sha256(b).hexdigest() == item["sha256"]
        )
        if k.startswith("PMC"):
            ET.fromstring(b)
        if k in ("chond", "PAZsup"):
            assert b.startswith(b"%PDF")

if len(sys.argv) > 1:

    def read_json(key):
        return json.loads((raw / key).read_bytes())

    for key, n in [("epall", 26), ("search", 8), ("geis", 11)]:
        data = read_json(key)
        assert data["hitCount"] == len(data["resultList"]["result"]) == n
        if key != "epall":
            assert all(a["pmcid"] in items for a in data["resultList"]["result"])
    assert read_json("oa")["cited_by_count"] == 0
    assert "77% with 16/23" in read_json("11513")["message"]["abstract"]
    abstract = read_json("ref75")["message"]["abstract"]
    assert "NCT04551430" in abstract and "lack of translocations" in abstract
    for key, selection, endpoint in [
        (
            "NCT04551430",
            "Translocation-driven sarcoma except for ASPS",
            "Radiographic response",
        ),
        (
            "NCT05836571",
            "extraskeletal myxoid chondrosarcoma",
            "Progression-free survival",
        ),
    ]:
        data = read_json(key)
        assert not data["hasResults"]
        protocol = data["protocolSection"]
        assert selection in protocol["eligibilityModule"]["eligibilityCriteria"]
        primary = protocol["outcomesModule"]["primaryOutcomes"]
        assert len(primary) == 1 and primary[0]["measure"].startswith(endpoint)
    assert (
        "RB1" not in "".join(ET.parse(raw / "PMC12504171").getroot().itertext()).upper()
    )
print(len(checks), len(coverage), len(items))
