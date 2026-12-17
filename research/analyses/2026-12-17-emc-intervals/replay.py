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
        "drug",
        "growth",
        "markers",
        "origin",
        "radiation",
        "screen",
        "series",
        "sites",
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
        ("Fully audited", "Fully audited"): 1,
        ("Pending", "Partial"): 8,
        ("Partial", "Excluded"): 2,
        ("Partial", "Fully audited"): 26,
        ("Pending", "Fully audited"): 15,
        ("Partial", "Partial"): 12,
        ("New", "Pending"): 39,
        ("Pending", "Excluded"): 2,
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
    assert len(review) == 263 and all(x["reading"] and x["resolution"] for x in review)
    assert len({(x["task"], x["record"], x["id"]) for x in review}) == 263
    assert {x["record"] for x in review if x["task"] == "screen"} == {
        x["record"] for x in votes
    }
    screened = {x["id"] for x in review if x["task"] == "check"}
    assert len(screened) == 215 and screened <= seen
    assert {
        x["id"] for x in read("evidence.csv") if x["status"] != "compatible"
    } <= screened
    assert {x["record"] for x in changes if x["after"] == "Excluded"} <= {
        x["record"] for x in review if x["task"] == "report"
    }
    assert {x["id"] for x in read("priorities.csv")} <= screened
    assert len(read("run.csv")) == 1
    print("Replayed all nine sections. Independent human review remains open.")


if __name__ == "__main__":
    run()
