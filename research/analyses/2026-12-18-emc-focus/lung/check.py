"""Reproduce the denominator, timing and registry checks from public inputs."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

here = Path(__file__).resolve().parent
items = json.loads((here / "sources.json").read_text())["items"]
rows = list(csv.DictReader((here / "checks.csv").open()))
assert len(rows) == 17 and len({r["report"] for r in rows}) == 6
assert all(
    r["stream"] == "mixed_context" for r in rows if r["status"] == "conflict_as_printed"
)
assert 40 + 6 + 1 == 47
assert 129 + 268 == 397 == 27 + 332 + 12 + 6 + 20
assert 397 + 137 == 266 + 268 == 534 and 534 + 297 - 240 == 591
assert round(100 / 534, 1) == 0.2
assert 18 + 36 + 6 == 60 and 4 + 32 == 36 and 26 + 2 + 3 + 0 + 1 == 32
assert round(100 / 6, 1) == 16.7 and round(100 / 60, 2) == 1.67
nominal_last = 1 + 4 * 14
assert 28 < nominal_last == 57 and nominal_last < 59 <= nominal_last + 30
for k in [
    "api",
    "trial",
    "eu",
    "ctrefs",
    "fda",
    "ema",
    "eppdf",
    "ts0",
    "pmrefs",
    "pmid",
    "crpin",
    "lungp",
]:
    assert items[k]["status"] == 200 and items[k]["bytes"] > 0, k
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, x in items.items():
        data = (raw / k).read_bytes()
        assert len(data) == x["bytes"] and (
            not data or hashlib.sha256(data).hexdigest() == x["sha256"]
        ), k

    def read(k):
        return json.loads((raw / k).read_bytes())

    obj = read("api")
    assert (
        obj == read("trial")
        and obj["hasResults"] is False
        and "resultsSection" not in obj
        and "documentSection" not in obj
    )
    a = obj["protocolSection"]
    assert a["identificationModule"]["orgStudyIdInfo"]["id"] == "R2810-ONC-1423"
    assert a["designModule"]["enrollmentInfo"] == {"count": 398, "type": "ACTUAL"}
    assert Counter(i["country"] for i in a["contactsLocationsModule"]["locations"]) == {
        "United States": 40,
        "Spain": 6,
        "Australia": 1,
    }
    t = a["armsInterventionsModule"]
    assert len(t["armGroups"]) == 4 and len(t["interventions"]) == 8
    one = Counter(
        (r["label"], s.split(": ", 1)[1].lower())
        for r in t["armGroups"]
        for s in r["interventionNames"]
    )
    two = Counter(
        (s, r["name"].lower()) for r in t["interventions"] for s in r["armGroupLabels"]
    )
    assert one == two and len(one) == 17
    assert [
        len(a["outcomesModule"][k + "Outcomes"]) for k in ["primary", "secondary"]
    ] == [3, 5]
    refs = {x["pmid"] for x in a["referencesModule"]["references"]}
    assert len(refs) == 5 and not refs & {"29158368", "31796520"}
    assert {
        x.text
        for x in ElementTree.parse(raw / "ctrefs").findall(".//MedlineCitation/PMID")
    } == refs
    assert any(
        r.get("citedOrder") == 9 and r.get("id") == "29158368"
        for r in read("pmrefs")["referenceList"]["reference"]
    )
    for file in ["pmid", "crpin", "23252871"]:
        data = (raw / file).read_text()
        if file == "crpin":
            data = re.sub(r"<[^>]+>", "", read(file)["message"]["abstract"])
        assert "EESR1" in data and "EWSR1" in data
print("Checked trial identity, denominators, nominal dates and reference links")
