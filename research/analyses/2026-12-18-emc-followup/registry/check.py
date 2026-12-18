import csv
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
checks = list(csv.DictReader((here / "checks.csv").open()))
receipts = json.loads((here / "sources.json").read_text())["items"]
for k, v in receipts.items():
    assert v["url"].startswith("https://") or v["url"].startswith("http://")
    if len(sys.argv) > 1 and v["bytes"]:
        raw = Path(sys.argv[1]) / k
        assert (
            raw.stat().st_size == v["bytes"]
            and hashlib.sha256(raw.read_bytes()).hexdigest() == v["sha256"]
        ), k
assert [r["id"] for r in checks] == [f"reg32-{i:02}" for i in range(1, 15)]
assert (
    round(100 * 2 / 35, 2) == 5.71 and 1 + 30 + 1 + 1 + 3 + 2 + 2 == 40 and 38 - 35 == 3
)
assert 16 + 15 + 11 + 6 + 10 == 58 and 58 + 59 + 61 + 40 + 59 + 42 == 319


def parse(archive):
    data = json.loads((archive / "rom").read_text())
    assert data["protocolSection"]["identificationModule"]["nctIdAliases"] == [
        "NCT01645683"
    ]
    d = data["resultsSection"]
    p = d["participantFlowModule"]["periods"][0]
    assert [int(x["achievements"][0]["numSubjects"]) for x in p["milestones"]] == [
        40,
        1,
        39,
    ]
    assert sorted(int(x["reasons"][0]["numSubjects"]) for x in p["dropWithdraws"]) == [
        1,
        1,
        2,
        2,
        3,
        30,
    ]
    m = d["outcomeMeasuresModule"]["outcomeMeasures"]
    assert [int(x["denoms"][0]["counts"][0]["value"]) for x in m] == [35, 38, 38, 38]
    assert [
        x["classes"][0]["categories"][0]["measurements"][0]["value"] for x in m
    ] == ["2", "1.9", "13", "12.2"]
    for group, count, total in [("seriousEvents", 16, 39), ("otherEvents", 39, 1283)]:
        rows = [s for event in d["adverseEventsModule"][group] for s in event["stats"]]
        assert len(rows) == count and sum(s["numEvents"] for s in rows) == total
        assert all(
            s["numAtRisk"] == 38 and 0 <= s["numAffected"] <= min(38, s["numEvents"])
            for s in rows
        )
    data = json.loads((archive / "pdr").read_text())
    a = data["resultsSection"]
    ps = a["participantFlowModule"]["periods"]
    assert [
        [int(x["numSubjects"]) for x in p["milestones"][0]["achievements"]] for p in ps
    ] == [[16, 15, 11, 6, 10, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 59, 61, 40, 59, 42]]
    measures = a["outcomeMeasuresModule"]["outcomeMeasures"]
    assert len(measures) == 27
    for pos, expected in [
        (12, [0]),
        (13, [20]),
        (14, [1.8]),
        (15, []),
        (16, [0]),
        (17, [30]),
        (18, [1.8]),
        (19, []),
        (27, [2, 7]),
    ]:
        row = measures[pos - 1]
        ids = {g["id"] for g in row["groups"] if g["title"].lower() == "5mg/kg q4w"}
        assert [
            float(r["value"])
            for group in row["classes"]
            for c in group["categories"]
            for r in c["measurements"]
            if r["groupId"] in ids
        ] == expected
        if ids:
            assert {
                int(n["value"])
                for n in row["denoms"][0]["counts"]
                if n["groupId"] in ids
            } == {10}
    safety = a["adverseEventsModule"]
    g = safety["eventGroups"][5]
    assert (
        g["title"],
        g["deathsNumAffected"],
        g["seriousNumAffected"],
        g["otherNumAffected"],
    ) == ("5mg/kg q4w", 2, 2, 10)
    assert (
        sum(
            x["numAffected"] > 0
            for r in safety["seriousEvents"]
            for x in r["stats"]
            if x["groupId"] == g["id"]
        )
        == 9
    )
    assert (
        json.loads((archive / "oa").read_text())["primary_location"]["landing_page_url"]
        == receipts["av"]["url"]
    )
    doi = checks[-1]["report"][4:]
    assert doi in (archive / "tx").read_text().lower()
    assert any(
        doi in tag
        for tag in (archive / "av").read_text().lower().split(">")
        if "citation_link" in tag
    )


if len(sys.argv) > 1:
    parse(Path(sys.argv[1]))
print("Checked study arithmetic and registry comparisons.")
