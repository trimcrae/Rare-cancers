"""Validate the packet. Supply raw directory for source replay."""

import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

home = Path(__file__).resolve().parent
studies = {
    "00921336": ("4832855", 13, [1, 2], 3, []),
    "01462175": ("8541972", 99, [3, 29], 8, ["34180037"]),
    "03277924": (
        "7674086",
        197,
        [5, 11],
        13,
        ["41836677", "39356980", "33203665", "31401903"],
    ),
    "03536728": ("12451337", 56, [2, 5, 1], 4, ["40913836"]),
    "03792542": ("11443219", 44, [1, 4], 1, []),
}


def rows(f, header):
    with (home / f).open() as s:
        r = csv.DictReader(s)
        assert r.fieldnames == header.split()
        out = list(r)
        assert all(all(x.values()) and None not in x for x in out)
        return out


checks = rows(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
coverage = rows("coverage.csv", "record area locator assessment outcome")
assert [r["id"] for r in checks] == [f"dursched-{i:02}" for i in range(1, 24)]
assert len(coverage) == 30
assert {r["report"] for r in checks} == {"CTG:NCT" + k for k in studies}
assert {r["status"] for r in checks} == {
    "compatible",
    "conditional",
    "unresolved",
    "conflict_as_printed",
}
assert sum(r["status"] == "conflict_as_printed" for r in checks) == 4
for k in studies:
    assert {x["area"] for x in coverage if x["record"] == "CTG:NCT" + k} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
assert {x["outcome"] for x in coverage} == {"Checked", "Unresolved"}
assert 6 + 7 == 13 and 4 + 6 == 13 - 3
assert 36 + 15 + 34 + 10 + 4 == 99 and 28 - 5 == 23 and 28 - 5 != 13
assert 20 + 22 + 14 == 56 and 35 + 21 == 56
assert 2 + 18 + 2 == 22 and round(200 / 22) == 9 and round(1600 / 23, 1) == 69.6
assert 15 - (22 - 20) == 13
assert sum(math.comb(22, k) for k in range(15, 23)) == 280600
assert 280600 / 2**22 > 0.05
items = json.loads((home / "sources.json").read_text())["items"]
assert len(items) == 22
print("Five records, 23 comparisons and 30 coverage rows verified")
if len(sys.argv) == 1:
    sys.exit()
raw = Path(sys.argv[1])
for f, v in items.items():
    b = (raw / f).read_bytes()
    assert hashlib.sha256(b).hexdigest() == v["sha256"] and len(b) == int(v["bytes"]), f
    assert int(v.get("status", 200)) == (403 if f.endswith("-history") else 200)
arms = {}
articles = {}
for k, (pmc, count, endpoints, sites, refs) in studies.items():
    n = "NCT" + k
    d = json.loads((raw / n).read_text())
    assert (
        set(d) == {"protocolSection", "derivedSection", "hasResults"}
        and not d["hasResults"]
    )
    p = d["protocolSection"]
    assert p["identificationModule"]["nctId"] == n
    assert p["designModule"]["enrollmentInfo"] == {
        "count": count,
        "type": "ESTIMATED" if count == 44 else "ACTUAL",
    }
    assert [len(v) for v in p["outcomesModule"].values()] == endpoints
    assert len(p["contactsLocationsModule"]["locations"]) == sites
    assert [
        r["pmid"] for r in p.get("referencesModule", {}).get("references", [])
    ] == refs
    assert ("myxoid" in str(d).lower()) == (count == 197)
    t = " ".join("".join(ET.parse(raw / ("PMC" + pmc)).getroot().itertext()).split())
    assert n in t and re.search(
        "extra-?skeletal myxoid chondrosarcoma", t, re.IGNORECASE
    )
    articles[count] = t
    arms[count] = p
for c in (44, 99):
    assert arms[c]["designModule"]["designInfo"]["allocation"] in (
        "NA",
        "NON_RANDOMIZED",
    )
    assert "Randomization" in str(arms[c]["outcomesModule"]) or "randomization" in str(
        arms[c]["outcomesModule"]
    )
assert (
    "5 followed by 13 days"
    in arms[99]["armsInterventionsModule"]["armGroups"][1]["description"]
)
assert "5 days followed by 23 days" in articles[99] and "696 days" in articles[99]
assert "no public results" in (raw / "eudract").read_text()
assert "one level below" in str(arms[56]["armsInterventionsModule"])
for text in [
    "20 patients received AMXT 1501 in combination",
    "22 patients received AMXT 1501 in combination",
    "14 patients received AMXT 1501 in combination",
]:
    assert text in articles[56]
assert "April 2019 to June 2022" in articles[44]
assert "at least one dose" in articles[13]
abs2 = json.loads((raw / "newconf").read_text())["message"]["abstract"]
assert all(s in abs2 for s in ["NCT03277924", "42-83", "July 2024", "16/23", "77%"])
assert arms[197]["eligibilityModule"]["maximumAge"] == "80 Years"
assert arms[197]["statusModule"]["completionDateStruct"]["date"] == "2024-06-30"
print("Originals, registry fields and publication links verified")
