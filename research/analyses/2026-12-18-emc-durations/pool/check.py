"""Run with no argument, or supply directory of cached responses."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

home = Path(__file__).resolve().parent
sources = json.loads((home / "sources.json").read_text())["items"]
ids = sorted(k for k in sources if re.fullmatch("NCT[0-9]{8}", k))
assert len(ids) == 7
checks, areas = (
    list(csv.DictReader((home / f"{name}.csv").open()))
    for name in ["checks", "coverage"]
)
assert [c["id"] for c in checks] == [f"immunepool-{n:02}" for n in range(1, 25)]
assert all(all(c.values()) and None not in c for c in checks + areas)
assert (
    {c["report"] for c in checks}
    == {a["record"] for a in areas}
    == {"CTG:" + i for i in ids}
)
for i in ids:
    assert sorted(a["area"] for a in areas if a["record"] == "CTG:" + i) == [
        "figures",
        "linked sources",
        "results",
        "supplements",
        "tables",
        "text",
    ]
assert 10 + 5 + 5 + 10 == 30
assert sum([10, 10, 10, 10, 10, 8, 4, 5, 10]) == 77
assert sum([1, 2, 1, 0, 0, 3, 1, 0, 1]) == 9
assert 7 + 2 + 2 + 1 + 1 + 10 + 6 + 3 == 32 == 7 + 25
assert 43 - 2 == 41 and round(900 / 41) == 22
assert 51 - 3 == 48 and 48 - 2 == 46
assert 18 + 68 + 28 + 20 == 134
assert (30 - sum([7, 4, 2, 9])) / 30 < 0.5555
if len(sys.argv) == 1:
    print("Seven registry records, 24 comparisons and 42 area decisions")
    sys.exit()

raw = Path(sys.argv[1])
for key, src in sources.items():
    data = (raw / key).read_bytes()
    assert (
        len(data) == int(src["bytes"])
        and hashlib.sha256(data).hexdigest() == src["sha256"]
    ), key
with ZipFile(raw / "CAM4-15-e72066-s001.docx") as archive:
    table = ET.fromstring(archive.read("word/document.xml")).find(".//{*}tbl")
    rows = [
        ["".join(c.itertext()) for c in row.findall("{*}tc")]
        for row in table.findall("{*}tr")[2:]
    ]
    assert sorted(r[0] for r in rows) == ids
    assert sum(int(r[1]) for r in rows) == 251

for i, size in zip(ids, [41, 88, 30, 32, 42, 98, 48]):
    study = json.loads((raw / i).read_bytes())
    p = study["protocolSection"]
    assert p["identificationModule"]["nctId"] == i
    assert p["designModule"]["enrollmentInfo"] == {
        "count": size,
        "type": "ESTIMATED" if size == 98 else "ACTUAL",
    }
    assert study["derivedSection"]["miscInfoModule"]["versionHolder"] == "2026-12-17"
    for doc in (
        study.get("documentSection", {})
        .get("largeDocumentModule", {})
        .get("largeDocs", [])
    ):
        assert (raw / (i + ".pdf")).stat().st_size == doc["size"]
    assert study["hasResults"] == (size in [41, 30, 48])
    if not study["hasResults"]:
        continue
    r = study["resultsSection"]
    flow = r["participantFlowModule"]["periods"][0]
    starts, finishes, stops = [
        [int(x["numSubjects"]) for x in m["achievements"]] for m in flow["milestones"]
    ]
    assert sum(starts) == size
    for j, n in enumerate(starts):
        assert n == finishes[j] + stops[j]
        assert stops[j] == sum(
            int(x["reasons"][j]["numSubjects"]) for x in flow["dropWithdraws"]
        )
    b = r["baselineCharacteristicsModule"]
    counts = [int(v["value"]) for v in b["denoms"][0]["counts"]]
    assert counts == (starts if len(starts) == 1 else starts + [size])
    for measure in b["measures"][1:]:
        values = [v["measurements"] for v in measure["classes"][0]["categories"]]
        assert [sum(int(x["value"]) for x in col) for col in zip(*values)] == counts
    outcomes = r["outcomeMeasuresModule"]["outcomeMeasures"]
    for o in outcomes:
        assert [int(x["value"]) for x in o["denoms"][0]["counts"]] == starts
    categories = outcomes[0]["classes"][0]["categories"]
    values = [[int(x["value"]) for x in c["measurements"]] for c in categories]
    assert list(map(sum, zip(*values))) == starts
    assert values[0] == {41: [13], 30: [0, 1, 0, 0], 48: [0, 2, 0, 3, 1]}[size]
    if size == 48:
        medians = outcomes[1]["classes"][0]["categories"][0]["measurements"]
        assert [float(x["value"]) for x in medians] == [9.8, 25, 34, 28, 22]
    ae = r["adverseEventsModule"]
    if size == 30:
        assert ae["timeFrame"] == "24 weeks"
        assert [x["deathsNumAffected"] for x in ae["eventGroups"]] == [7, 4, 2, 9]
        assert "55.6%" in (raw / "PMC10752758").read_text()
    for j, group in enumerate(ae["eventGroups"]):
        for kind in ["deaths", "serious", "other"]:
            assert (
                0
                <= group[kind + "NumAffected"]
                <= group[kind + "NumAtRisk"]
                == starts[j]
            )
        for kind in ["serious", "other"]:
            for event in ae[kind + "Events"]:
                stat = event["stats"][j]
                assert group["id"] == stat["groupId"]
                assert 0 <= stat["numAffected"] <= group[kind + "NumAffected"]
                assert stat["numAtRisk"] == starts[j]
print(
    "Source identity, enrollment, attachments, flow, baseline, outcomes and adverse-event range checks passed"
)
