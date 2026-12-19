"""Verify published version receipts, patient-count bounds and ROC sensitivity."""

import csv
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import erfc, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / (name + ".csv")).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def verify():
    reports, checks, review = read("decisions"), read("evidence"), read("challenge")
    assert len(reports) == len({r["record"] for r in reports}) == 6
    assert Counter(r["decision"] for r in reports) == {
        "Access exhausted": 4,
        "Audited to available evidence": 2,
    }
    assert sum(int(r["prior_checks"]) for r in reports) == 41
    assert len(checks) == len(review) == len({x["id"] for x in review}) == 11
    assert {x["id"] for x in checks} == {x["id"] for x in review}
    assert all(x["grade"] == "Not major" and x["reason"] for x in review)
    for r in reports:
        assert r["status"] == "Partial" and r["tier"] == "Tier 1" and r["votes"] == "PP"
        assert (r["eligibility"] == "Pending") == (r["rank"] in ("251", "344"))
        assert sum(x["record"] == r["record"] for x in checks) == int(r["new_checks"])
        assert r["reopen"] and r["challenge"] and r["gap"] and r["consequence"]
        areas = [x["area"] for x in read("coverage") if x["record"] == r["record"]]
        assert len(areas) == 6 and set(areas) == {
            "text",
            "figures",
            "tables",
            "supplements",
            "linked sources",
            "results",
        }
    impact = read("impact")
    assert len(impact) == 3 and {x["root"] for x in impact} == {
        x["root"] for x in checks if x["status"] == "conditional"
    }
    for x in impact:
        assert (
            x["reader"] != x["challenger"]
            and x["grade"] == x["first_grade"] == x["second_grade"] == "Not major"
        )
    assert len(read("versions")) == 18
    for v in read("versions"):
        old = load(HERE.parents[2] / v["manifest"])["items"][v["item"]]
        assert old["sha256"] == v["sha256"] and old["url"] == v["url"]
    fresh = load(HERE / "sources.json")
    assert len(fresh) == len({x["url"] for x in fresh.values()}) == 25
    assert all(
        x["status"] == "200" and x["sha256"] and x["result"] for x in fresh.values()
    )
    return fresh


def cutoff():
    # Later report, Table 1 printed order. Count Ex versus all others only for the ROC.
    sizes = [5, 12, 11, 8, 11, 14, 9, 17, 7, 9, 13, 10, 9]
    event = [0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1]
    times = [86, 27, 19, 42, 14, 32, 37, 46, 42, 47, 51, 39, 74]

    def score(rows):
        p = sum(event[j] for j in rows)
        n = len(rows) - p
        dist, jstat = {}, {}
        for t in {sizes[j] for j in rows}:
            fn = Fraction(sum(sizes[j] < t and event[j] for j in rows), p)
            fp = Fraction(sum(sizes[j] >= t and not event[j] for j in rows), n)
            dist[t] = fn**2 + fp**2
            jstat[t] = 1 - fn - fp
        return [t for t, v in dist.items() if v == min(dist.values())], [
            t for t, v in jstat.items() if v == max(jstat.values())
        ]

    idx = set(range(13))
    assert score(idx) == ([11], [12])
    assert [score(idx - {j})[0] for j in range(13)] == [[11]] * 4 + [[12]] + [[11]] * 8
    for t, value in [(11, 0.014198), (12, 0.080348)]:
        u = v = 0
        for i in idx:
            if not event[i]:
                continue
            risk = [j for j in idx if times[j] >= times[i]]
            q = Fraction(sum(sizes[j] >= t for j in risk), len(risk))
            u += (sizes[i] >= t) - q
            v += q * (1 - q)
        assert round(erfc(abs(u) / sqrt(2 * v)), 6) == value
    # Restored responses after four interruptions. Check both assumptions explicitly.
    pr = set(range(6))
    low = set(range(4))
    assert {len(low.intersection(x)) for x in combinations(pr, 4)} == {2, 3, 4}
    assert min(len(pr.intersection(x)) for x in combinations(range(6 + 3), 4)) == 1


def verify_local(root, receipts):
    def verify_file(path, sha, size):
        b = path.read_bytes()
        assert hashlib.sha256(b).hexdigest() == sha and len(b) == int(size)
        return b

    for k, r in receipts.items():
        b = verify_file(
            root / "emc-source-pool/priority1635/objects" / r["sha256"],
            r["sha256"],
            r["size"],
        )
        if k == "V18":
            assert (
                r["sha256"]
                == hashlib.sha256(
                    (root / "emc-source-pool/objects" / r["sha256"]).read_bytes()
                ).hexdigest()
            )
            assert all(
                x in b
                for x in [
                    b"10.1093/ajcp/aqw162.013",
                    b"Ammon horn",
                    b"No evidence of residual chondrosarcoma",
                    b"Conclusions:",
                ]
            )
        elif k == "V25":
            assert b"11 cm and above" in b and b"contact the authors directly" in b
        elif "wayback/available" in r["url"]:
            snaps = json.loads(b)["archived_snapshots"]
            if snaps:
                assert snaps["closest"]["url"].replace(
                    "http://web.archive.org", "https://web.archive.org"
                ) in {receipts["V18"]["url"], receipts["V25"]["url"]}
        elif "openaire.eu" in r["url"]:
            z = json.loads(b)["response"]
            assert z["header"]["total"]["$"] == {"V15": 1, "V16": 5, "V17": 1}[k]
        elif "datacite.org" in r["url"]:
            assert json.loads(b)["meta"]["total"] == 0
        else:
            assert json.loads(b)["response"]["numFound"] == 0
    groups = {
        "surgery": "1218-1235",
        "safety": "1218-1103",
        "response": "1218-1659",
        "rtcases": "1217-1404",
    }
    for v in read("versions"):
        name = Path(v["manifest"]).parent.name
        b = verify_file(
            root / ("emc-" + groups[name]) / name / "raw" / v["item"],
            v["sha256"],
            v["bytes"],
        )
        if v["item"] == "ascoOA":
            a = json.loads(b)["abstract_inverted_index"]
            assert sorted(i for ids in a.values() for i in ids) == list(range(379))
        if v["item"] == "tx":
            assert (
                b"11 cm and above" in b
                and b"contact the authors directly" in b
                and b"<fig " not in b
            )


if __name__ == "__main__":
    sources = verify()
    cutoff()
    print(
        "Six decisions, 11 independent checks, version references, cutoff and response bounds verified."
    )
    if len(sys.argv) > 1:
        verify_local(Path(sys.argv[1]), sources)
        print("Checked 25 new responses and 18 earlier receipts.")
