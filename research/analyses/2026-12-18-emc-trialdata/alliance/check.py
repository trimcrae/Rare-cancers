"""Run offline with Python 3. Optionally pass the raw receipt directory."""

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

base = Path(__file__).resolve().parent


def rows(file):
    with (base / file).open() as f:
        return list(csv.DictReader(f))


def upper(k, n, level):
    lo, hi = 0, 1
    for _ in range(60):
        p = (lo + hi) / 2
        cdf = sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))
        if cdf > 1 - level:
            lo = p
        else:
            hi = p
    return 100 * p


checks = rows("checks.csv")
cov = rows("coverage.csv")
assert all(None not in x and all(x.values()) for x in checks + cov)
assert [x["id"] for x in checks] == [f"all33-{i:02}" for i in range(1, 16)]
assert {x.get("record", x.get("report")) for x in checks + cov} == {"CTG:NCT02500797"}
assert len(cov) == 6 and {x["area"] for x in cov} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
starts = [43, 42, 15, 14, 14, 15, 10, 11]
treated = [42, 42, 15, 14, 13, 14, 10, 11]
assert sum(starts) == 164 and sum(treated) == 161
assert 37 - 11 + 3 == 47 - 18 == 29 and 24 - 3 == 21
assert [sum(x) for x in [(19, 3, 5), (25, 4, 6)]] == [27, 35]
assert [19 + 39 - 42, 21 + 40 - 42] == [16, 19]
assert 0.2 < (65 - 50) / 50 < 0.5 and 65 - 50 >= 5
benefit = [4, 5, 1, 5, 2, 5, 1, 6]
rates = [10, 12, 6.7, 35.7, 15.4, 35.7, 10, 54.5]
for i, (k, n, r) in enumerate(zip(benefit, treated, rates)):
    assert [j for j in range(n + 1) if round(100 * j / n, int(i >= 2)) == r] == [k]
assert [round(upper(k, 42, 0.95), 2) for k in (5, 6)] == [23.42, 26.26]
assert [round(100 - upper(42 - k, 42, 0.95), 2) for k in (5, 6)] == [4.81, 6.41]
assert [
    round(upper(k, n, 0.85 if i < 4 else 0.80), places)
    for i, (k, n, places) in enumerate(
        zip(benefit[2:], treated[2:], [0, 1, 1, 1, 1, 2])
    )
] == [21, 53.1, 32.7, 53.1, 27.1, 70.47]
sources = json.loads((base / "sources.json").read_text())["items"]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for name, item in sources.items():
        assert hashlib.sha256((raw / name).read_bytes()).hexdigest() == item["sha256"]
    d = json.loads((raw / "02500797").read_text())
    assert not any(s in str(d).lower() for s in ("extraskeletal", "myxoid", "nr4a3"))
    p = d["protocolSection"]
    assert p["identificationModule"]["nctId"] == "NCT02500797"
    assert {x["pmid"] for x in p["referencesModule"]["references"]} == {
        "29370992",
        "39343511",
    }
    results = d["resultsSection"]
    flow = results["participantFlowModule"]["periods"][0]
    assert [
        [int(v["numSubjects"]) for v in x["achievements"]] for x in flow["milestones"]
    ] == [
        starts,
        [4, 0, 6, 0, 1, 0, 2, 0],
        treated,
        [a - b for a, b in zip(starts, treated)],
    ]
    baseline = results["baselineCharacteristicsModule"]
    age = baseline["measures"][0]["classes"][0]["categories"][0]["measurements"]
    assert (
        min(float(x["lowerLimit"]) for x in age[:-1])
        == 21
        != float(age[-1]["lowerLimit"])
        == 27
    )
    assert (
        max(float(x["upperLimit"]) for x in age[:-1])
        == float(age[-1]["upperLimit"])
        == 85
    )
    for m in baseline["measures"][1:]:
        vals = [
            [int(v["value"]) for v in c["measurements"]]
            for u in m["classes"]
            for c in u["categories"]
        ]
        assert all(sum(row[:-1]) == row[-1] for row in vals)
        assert list(map(sum, zip(*vals))) == starts + [164]
    o = results["outcomeMeasuresModule"]["outcomeMeasures"]
    assert [x["reportingStatus"] for x in o] == ["POSTED"] * 8 + ["NOT_POSTED"] * 7
    assert [
        (x["measure"], x["description"])
        for q in p["outcomesModule"].values()
        for x in q
    ] == [(x["title"], x["description"]) for x in o]
    assert all("50%" in x["description"] for x in o[2:7])
    surv = [42, 41] + treated[2:]
    response = [2, 6, 1, 2, 1, 2, 0, 0]
    assert [[int(v["value"]) for v in x["denoms"][0]["counts"]] for x in o[:8]] == [
        treated,
        treated,
        response,
        treated[:2],
        treated[2:6],
        treated[6:],
        surv,
        surv,
    ]

    def values(x):
        return [v["value"] for v in x["categories"][0]["measurements"]]

    assert list(map(int, values(o[0]["classes"][0]))) == response
    assert [values(x)[:2] for x in o[1]["classes"]] == [
        ["19", "25"],
        ["3", "4"],
        ["5", "6"],
    ]
    assert [float(v) for x in o[3:6] for v in values(x["classes"][0])] == rates
    ae = results["adverseEventsModule"]
    for cat, size in [("serious", 81), ("other", 138)]:
        terms = ae[cat + "Events"]
        assert len(terms) == size
        for term in terms:
            assert [s["numAtRisk"] for s in term["stats"]] == treated
            for j, s in enumerate(term["stats"]):
                assert 0 <= s["numAffected"] <= s["numEvents"]
                assert (
                    s["numAffected"]
                    <= ae["eventGroups"][j][cat + "NumAffected"]
                    <= treated[j]
                )
print("Alliance registry checks passed")
