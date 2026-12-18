"""Validate this fixed checkpoint, optionally against external source archives."""

import csv
import subprocess
import sys
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parent
SHARED = {"phaseone", "casecourses", "therapy18", "claims18"}
base = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None


def load(name):
    with (D / name).open(encoding="utf8", newline="") as file:
        return list(csv.DictReader(file))


def run(file, archive=None):
    args = [sys.executable, "-B", file.name]
    if archive:
        args.append(str(archive))
    subprocess.run(args, cwd=file.parent, check=True)


modules = sorted(D.glob("*/check.py"))
assert len(modules) == 9
for file in modules:
    part = file.parent.name
    archive = "courses18" if part in SHARED else part
    run(file, base / archive / "raw" if base else None)
run(D / "trace.py", base)
run(D / "catalogue.py")
claims = {x["id"]: x for x in load("evidence.csv")}
assert len(claims) == 342
counts = Counter(x["record"] for x in claims.values())
assert len(counts) == 77
changes = load("transitions.csv")
assert len(changes) == len({r["record"] for r in changes}) == 351
assert {
    r["record"]: int(r["checks_after"]) - int(r["checks_before"])
    for r in changes
    if r["checks_after"] != r["checks_before"]
} == dict(counts)
assert Counter(x["after"] for x in changes) == {
    "Pending": 266,
    "Partial": 29,
    "Fully audited": 46,
    "Excluded": 10,
}
assert {r["record"] for r in changes if not r["before"]} == {
    x["record"] for x in load("screen/roster.csv")
}
assert (
    sum(x["before"] == "Partial" and x["after"] == "Fully audited" for x in changes)
    == 6
)
assert Counter(r["tier"] for r in changes if r["after"] == "Fully audited") == {
    "Tier 1": 34,
    "Tier 2": 7,
    "Tier 3": 5,
}
covered = {x["record"] for f in D.glob("*/coverage.csv") for x in load(f)}
assert len(covered) == 85
assert {r["record"] for r in changes if r["after"] != "Pending"} == covered
checks = load("challenge.csv")
assert len({(x["task"], x["record"], x["id"]) for x in checks}) == len(checks) == 551
assert all(
    all(x[k] for k in ("reading", "locator", "resolution", "reader")) for x in checks
)
assert Counter(x["task"] for x in checks if x["routed"] == "Yes") == {
    "check": 216,
    "report": 15,
    "screen": 132,
}
assert {(x["rank"], x["record"]) for x in checks if x["task"] == "screen"} == {
    (x["rank"], x["record"]) for x in load("screen/roster.csv")
}
assert {x["record"] for x in changes if x["after"] == "Excluded"} <= {
    r["record"] for r in checks if r["task"] == "report" and r["routed"] == "Yes"
}
assert all(
    x["record"] == claims[x["id"]]["record"] for x in checks if x["task"] == "check"
)
routed = {x["id"] for x in checks if x["task"] == "check" and x["routed"] == "Yes"}
assert {k for k, v in claims.items() if v["status"] != "compatible"} <= routed
assert sum(claims[k]["status"] == "compatible" for k in routed) == 14
flags = {
    x["root"]
    for x in claims.values()
    if x["stream"] in {"primary", "secondary"} and x["status"] == "conflict_as_printed"
}


def roots(field):
    return {k for x in changes for k in x[field].split("|") if k}


assert roots("flag_roots") - roots("old_roots") == flags and len(flags) == 7
assert roots("old_roots") <= roots("flag_roots")
review = load("priorities.csv")
assert {x["id"] for x in review} >= {k for k, v in claims.items() if v["root"] in flags}
for x in review:
    src = claims[x["id"]]
    assert x["human"] == "Pending" and x["question"] and x["importance"]
    for a, b in (
        ("record", "record"),
        ("locator", "locator"),
        ("scope", "stream"),
        ("claim", "reported"),
        ("comparison", "test"),
        ("interpretation", "reader_guidance"),
        ("source", "source"),
        ("status", "status"),
    ):
        assert x[a] == src[b]
print("Reconciled checks, transitions, challenge coverage and reviewer questions")
