"""Replay packet 54 with exact arithmetic. All event schedules are hypothetical."""

import csv
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def read(name):
    with (HERE / (name + ".csv")).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def survival(start, blocks):
    """Apply blocks of failures and subsequent censors in the given order."""
    s = F(1)
    for events, censors in blocks:
        assert start > 0 and events >= 0 and censors >= 0 and events + censors <= start
        s *= F(start - events, start)
        start -= events + censors
    return s


def compatible(n, events, rate):
    return F(2 * rate - 1, 200) <= F(n - events, n) < F(2 * rate + 1, 200)


def clinical_checks():
    # Moving a censor ahead of a failure makes that failure's risk set smaller.
    # Putting them all first gives a lower survival bound at each censor count.
    assert min(survival(60, [(0, c), (e, 0)]) for c in range(18) for e in range(26)) == F(18, 43)
    assert F(18, 43) > F(4145, 10000)
    us = survival(60, [(3, 18), (22, 0)])
    assert F(4135, 10000) <= us == F(323, 780) < F(4145, 10000)
    assert [n for n in range(12, 45) if F(2995, 10000) <= F(12, n) < F(3005, 10000)] == [40]

    def options(rate, maximum):
        return {(n, e) for n in range(15, 35) for e in range(min(n, maximum) + 1)
                if compatible(n, e, rate)}

    dfs, mfs = options(43, 15), options(53, 11)
    assert dfs == {(21, 12), (23, 13)} and mfs == {(15, 7), (17, 8), (19, 9)}
    assert {n for n, _ in dfs}.isdisjoint(n for n, _ in mfs)
    assert {(n, a, b) for n, a in options(43, 34) for m, b in options(53, 34)
            if m == n} == {(30, 17, 14)}
    # First four metastatic and two local events. Local-only remains at risk for MFS.
    d = survival(20, [(6, 1), (5, 0)])
    m = survival(20, [(4, 1), (5, 0)])
    assert d == F(28, 65) and m == F(8, 15)
    assert F(425, 1000) <= d < F(435, 1000) and F(525, 1000) <= m < F(535, 1000)
    assert 4 + 5 + 2 == 11 and 11 + 2 + 2 == 15 and 20 - 1 - 15 >= 0
    print("Illustrative five-year RFS, DFS and MFS (%)", [round(float(100 * x), 3) for x in (us, d, m)])

    # All allocations of five local relapses across lung, bone and other patients.
    # Among 15 recurring, 13 had distant disease and two had nodal recurrence.
    possible = {(lung, bone, other) for lung in range(13) for bone in range(2)
                for other in range(3) if lung + bone + other == 5}
    assert {lung + bone for lung, bone, _ in possible} == {3, 4, 5}
    assert {13 - lung - bone for lung, bone, _ in possible} == {8, 9, 10}
    assert {12 - lung for lung, _, _ in possible} == {7, 8, 9, 10}
    assert 1 - F(14, 16) == F(1, 8) < 1 - F(135, 165) == F(2, 11) < F(3, 10)
    assert 1 - F(14 * 12 * 10, 16 * 13 * 12) == F(17, 52)


def verify(path, sha, size):
    b = path.read_bytes()
    assert len(b) == int(size) and hashlib.sha256(b).hexdigest() == sha
    return b


def dossier(scratch):
    decisions = {x["record"]: x for x in read("decisions")}
    evidence = read("evidence")
    checks = {x["id"]: x for x in evidence}
    assert len(checks) == len(evidence) == 5 and len(decisions) == 4
    assert {x["id"] for x in read("challenge")} == checks.keys()
    assert {x["root"] for x in evidence} == {x["root"] for x in read("impact")}
    assert all(x["grade"] == "Not major" and x["reader"] != x["challenger"]
               for x in read("impact"))
    assert Counter(x["decision"] for x in decisions.values()) == {
        "Access exhausted": 2, "Await new evidence": 2}
    for k, x in decisions.items():
        assert x["status"] == "Partial" and x["votes"] == "PP"
        assert sum(z["record"] == k for z in evidence) == int(x["new_checks"])
        assert {z["area"] for z in read("coverage") if z["record"] == k} == {
            "text", "tables", "figures", "supplements", "linked sources", "results"}
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({x["url"] for x in sources.values()}) == 24
    assert Counter(x["status"] for x in sources.values()) == {"200": 22, "403": 1, "TimeoutError": 1}
    versions = read("versions")
    assert len(versions) == 12
    for x in versions:
        if x["manifest"] != "emc-source-pool":
            saved = json.loads((ROOT / x["manifest"]).read_text())["items"][x["item"]]
            assert saved["sha256"] == x["sha256"] and x["url"] == saved["url"]
    if scratch:
        pool = scratch / "emc-source-pool"
        for x in sources.values():
            if x["sha256"]:
                json.loads(verify(pool / "priority1635/objects" / x["sha256"], x["sha256"], x["size"]))
        directories = {"response": "1218-1235", "cases": "1218-1400", "hand": "1218-1826"}
        for x in versions:
            if x["manifest"] == "emc-source-pool":
                b = verify(pool / "objects" / x["sha256"], x["sha256"], x["bytes"])
                z = next(r for r in json.loads(b)["resultList"]["result"]
                         if "MED" + r["id"] == x["item"])
                assert z["hasPDF"] == z["inPMC"] == "N" and z["abstractText"]
            else:
                sub = Path(x["manifest"]).parent.name
                verify(scratch / ("emc-" + directories[sub]) / sub / "raw" / x["item"],
                       x["sha256"], x["bytes"])
        print("Verified 22 new responses and 12 reused source entries.")
    print("Verified four reports, five independent comparisons and two access closures.")


if __name__ == "__main__":
    clinical_checks()
    dossier(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
