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
        "breastmix",
        "headneck",
        "images",
        "penile",
        "screen",
        "subtype",
        "survreg",
        "velz",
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
        ("Pending", "Fully audited"): 22,
        ("Pending", "Partial"): 10,
        ("New", "Pending"): 139,
        ("Pending", "Excluded"): 11,
        ("New", "Partial"): 1,
        ("New", "Fully audited"): 1,
        ("Partial", "Fully audited"): 2,
        ("New", "Excluded"): 2,
        ("Partial", "Partial"): 2,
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
