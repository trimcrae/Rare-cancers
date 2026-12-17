"""Verify the dated report packet offline or against the external source archive."""

import csv
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def run():
    raw = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else None
    folders = sorted(p.parent.name for p in here.glob("*/check.py"))
    assert folders == [
        "additions",
        "burden",
        "chondroid",
        "imaging",
        "lesions",
        "models",
        "profiles",
        "regimens",
        "screen",
        "stains",
        "targets",
    ]
    for k in folders:
        print(k, flush=True)
        subprocess.run(
            [
                sys.executable,
                "-B",
                "check.py",
                *([str(raw / k / "raw")] if raw else []),
            ],
            cwd=here / k,
            check=True,
        )
    subprocess.run([sys.executable, "-B", "catalogue.py"], cwd=here, check=True)
    from collections import Counter

    changes = read("transitions.csv")
    delta = {
        r["record"]: int(r["checks_after"]) - int(r["checks_before"]) for r in changes
    }
    assert len(delta) == len(changes)
    assert Counter((r["before"], r["after"]) for r in changes) == {
        ("New", "Partial"): 1,
        ("New", "Pending"): 41,
        ("Pending", "Fully audited"): 47,
        ("Partial", "Fully audited"): 18,
        ("Pending", "Partial"): 22,
        ("Partial", "Partial"): 9,
        ("Pending", "Excluded"): 3,
    }
    assert Counter({k: v for k, v in delta.items() if v}) == Counter(
        r["record"] for r in read("evidence.csv")
    )
    assert {r["record"] for r in changes if r["before"] == "New"} == {
        r["record"] for r in read("screen/roster.csv")
    }
    seen = {r["id"] for r in read("evidence.csv")}
    assert all(
        r["id"] in seen and r["independent_question"].endswith("?")
        for r in read("priorities.csv")
    )
    review = read("challenge.csv")
    votes = read("screen/roster.csv")
    assert len(review) == 295 and all(x["reading"] and x["resolution"] for x in review)
    assert len({(x["task"], x["record"], x["id"]) for x in review}) == 295
    assert {x["record"] for x in review if x["task"] == "screen"} == {
        x["record"] for x in votes
    }
    screened = {x["id"] for x in review if x["task"] == "check"}
    assert len(screened) == 243 and screened <= seen
    assert {
        x["id"] for x in read("evidence.csv") if x["status"] != "compatible"
    } <= screened
    assert {x["record"] for x in changes if x["after"] == "Excluded"} <= {
        x["record"] for x in review if x["task"] == "report"
    }
    assert {x["id"] for x in read("priorities.csv")} <= screened
    issued = {x["id"]: x for x in read("evidence.csv")}
    assert (
        len(read("priorities.csv"))
        == len({r["id"] for r in read("priorities.csv")})
        == 32
    )
    assert Counter(x["task"] for x in review) == {
        "check": 243,
        "report": 10,
        "screen": 42,
    }
    by_record = {x["record"]: x["after"] for x in changes}
    ranks = {x["rank"]: x["record"] for x in votes}
    for r in review:
        assert r["reader"] and r["locator"]
        if r["task"] == "check":
            j = issued[r["id"]]
            assert r["record"] == j["record"] and r["reader"] != j["section"]
        if r["task"] == "screen":
            assert r["record"] == ranks[r["rank"]]
    assert Counter(by_record[r["record"]] for r in review if r["task"] == "report") == {
        "Fully audited": 7,
        "Excluded": 3,
    }
    (log,) = read("run.csv")
    assert (
        int(log["compatible_sampled"])
        <= sum(issued[k]["status"] == "compatible" for k in screened)
        == 17
    )
    assert (
        (
            int(log["backlog_before"])
            + int(log["added"])
            - int(log["net_full"])
            - int(log["new_exclusions"])
        )
        == int(log["backlog_after"])
        == 6006
    )
    for stream, count in Counter(x["stream"] for x in issued.values()).items():
        assert int(log["checks_" + stream]) == count
    # Coverage accounting by public report is independent of the number of tests.
    editions = {}
    for k in folders:
        if not (here / k / "coverage.csv").exists():
            continue
        for r in read(k + "/coverage.csv"):
            editions.setdefault(r["record"], set()).add(r["area"])
    assert set(editions) == {x["record"] for x in issued.values()}
    for k, areas in editions.items():
        if by_record[k] == "Fully audited":
            assert areas == {
                "text",
                "figures",
                "tables",
                "results",
                "supplements",
                "linked sources",
            }
    assert Counter(by_record[k] for k in editions) == {
        "Fully audited": 65,
        "Excluded": 3,
        "Partial": 32,
    }
    print("Replayed all eleven sections. Independent human review remains open.")


if __name__ == "__main__":
    run()
