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
        "falx",
        "lungsites",
        "meds",
        "pathset",
        "resection",
        "screen",
        "trialcut",
        "urology",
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
        ("Pending", "Partial"): 6,
        ("Partial", "Fully audited"): 17,
        ("Pending", "Fully audited"): 13,
        ("New", "Pending"): 417,
        ("Fully audited", "Fully audited"): 3,
        ("Pending", "Excluded"): 2,
        ("New", "Partial"): 1,
        ("Partial", "Partial"): 2,
        ("New", "Fully audited"): 1,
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
    print("Replayed all nine sections. Independent human review remains open.")


if __name__ == "__main__":
    run()
