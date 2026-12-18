"""Offline checks. Supply the raw directory for source replay."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree

here = Path(__file__).resolve().parent


def rows(name):
    with (here / name).open() as file:
        return list(csv.DictReader(file))


checks = rows("checks.csv")
assert [r["id"] for r in checks] == [f"combo32-{i:02}" for i in range(1, 29)]
assert all(all(r.values()) for r in checks)
assert [r["id"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "combo32-16",
    "combo32-24",
    "combo32-27",
    "combo32-28",
]
samples = {"NCT01154452": [6, 4, 35, 33], "NCT03833427": [4, 3, 11, 14]}
for trial in samples:
    assert {
        r["area"] for r in rows("coverage.csv") if r["record"] == "CTG:" + trial
    } == {"text", "tables", "figures", "linked sources", "results", "supplements"}

assert (2022 - 2010) * 12 + 4 - 6 < 200
assert not any(round(i * 100 / 33) == 60 for i in range(34))
assert [n // 2 for n in [3, 11, 14]] == [1, 5, 7]
assert [round(100 * i / n, 1) for i, n in [(2, 11), (3, 14)]] == [18.2, 21.4]
assert sum([4, 2, 9, 11]) == 26 < sum([4, 2, 10, 11]) == 27
sources = json.loads((here / "sources.json").read_text())["items"]


def values(measure):
    return [
        [int(m["value"]) for m in cat["measurements"]]
        for block in measure["classes"]
        for cat in block["categories"]
    ]


def counts(block):
    return [int(c["value"]) for c in block["denoms"][0]["counts"]]


def replay(raw):
    for name, item in sources.items():
        if item["status"] == 200:
            assert (
                hashlib.sha256((raw / name).read_bytes()).hexdigest() == item["sha256"]
            )
    for trial, starts in samples.items():
        first = trial == "NCT01154452"
        data = json.loads((raw / (trial + ".json")).read_text())
        if not first:
            assert (
                "unless related to study drug"
                in data["resultsSection"]["adverseEventsModule"]["description"]
            )
        protocol = data["protocolSection"]
        assert protocol["designModule"]["enrollmentInfo"]["count"] == sum(starts)
        result = data["resultsSection"]
        totals = [0] * 4
        for period in result["participantFlowModule"]["periods"]:
            milestones = {
                m["type"]: [int(c["numSubjects"]) for c in m["achievements"]]
                for m in period["milestones"]
            }
            for i in range(len(milestones["STARTED"])):
                lost = sum(
                    int(r["reasons"][i]["numSubjects"]) for r in period["dropWithdraws"]
                )
                assert lost == milestones["NOT COMPLETED"][i]
                assert lost + milestones["COMPLETED"][i] == milestones["STARTED"][i]
                if i < 4:
                    totals[i] += milestones["STARTED"][i]
                else:
                    assert milestones["STARTED"][i] == 0
        assert totals == starts
        baseline = result["baselineCharacteristicsModule"]["measures"]
        for measure in baseline:
            vector = values(measure)
            assert all(sum(v[:-1]) == v[-1] for v in vector)
            assert list(map(sum, zip(*vector))) == starts + [sum(starts)]
        events = result["adverseEventsModule"]
        for group, size in zip(["serious", "other"], [31, 26] if first else [13, 137]):
            terms = events[group + "Events"]
            assert len(terms) == size
            for term in terms:
                assert len(term["stats"]) == 4
                for stat, arm, n in zip(term["stats"], events["eventGroups"], starts):
                    assert arm["id"] == stat["groupId"]
                    assert stat["numAtRisk"] == n == arm[group + "NumAtRisk"]
                    assert 0 <= stat["numAffected"] <= arm[group + "NumAffected"] <= n
                    assert stat["numAffected"] <= stat["numEvents"]
                    if not first and n == 14:
                        assert stat["numAffected"] < n
        outcomes = result["outcomeMeasuresModule"]["outcomeMeasures"]
        if first:
            assert protocol["statusModule"]["startDateStruct"]["date"] == "2010-06"
            assert values(outcomes[0]) == [[15]]
            assert counts(outcomes[1]) == [35, 33] and values(outcomes[1]) == [[60, 60]]
            assert (
                list(map(sum, zip(*values(outcomes[2]))))
                == counts(outcomes[2])
                == [3, 3, 30, 27]
            )
        else:
            assert values(baseline[1]) == [[2, 1, 4, 3, 10], [2, 2, 7, 11, 22]]
            assert [counts(m) for m in outcomes] == [[2, 3, 11, 14]] + [starts] * 4 + [
                [2, 3, 7, 12]
            ]
            assert [values(m)[0] for m in outcomes[:3]] == [
                [0, 0, 2, 3],
                starts,
                [0, 1, 4, 3],
            ]
            assert values(outcomes[3]) == [
                [2080, 3800, 4660, 4430],
                [2160, 4220, 5060, 4760],
            ]
            assert values(outcomes[4]) == [[852, 1400, 1690, 1410]]
            assert outcomes[5]["unitOfMeasure"] == "%GCV"
            assert counts(outcomes[5]["classes"][-1]) == [1, 3, 7, 12]
    table = ElementTree.parse(raw / "11164811.xml").find(".//table-wrap")
    sex = [
        [int("".join(c.itertext()).split()[0]) for c in row[1:]]
        for row in table.iter("tr")
        if "".join(row[0].itertext()).strip() in ("Male", "Female")
    ]
    assert sex == [[2, 1, 4, 3, 10], [2, 2, 7, 11, 22]]


if len(sys.argv) > 1:
    replay(Path(sys.argv[1]))
print("Two registry records and 28 comparisons checked.")
