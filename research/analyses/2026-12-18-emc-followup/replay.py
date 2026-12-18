"""Check packet 32 offline. Optionally supply the private source-cache root."""

import csv
import subprocess
import sys
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parent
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
assert len(modules) == 8
ev = load("evidence.csv")
assert len(ev) == len({r["id"] for r in ev}) == 195
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == 33 and len(reports) == 25
claims = {r["id"]: r for r in ev}
seen = set()
for f in modules:
    section = f.parent.name
    run(f, base / section / "raw" if base else None)
    coverage = load(f.parent / "coverage.csv")
    keys = {r["record"] for r in coverage}
    assert not keys & seen
    seen |= keys
    for row in load(f.parent / "checks.csv"):
        e = claims[row["id"]]
        assert e["section"] == section and e["record"] in keys
        assert all(e[k] == v for k, v in row.items())
        assert reports[e["record"]]["report"] == e["report"]
        assert reports[e["record"]]["link"] == e["source"]
    for k in keys:
        if changes[k]["after"] == "Fully audited":
            assert {
                "text",
                "figures",
                "tables",
                "supplements",
                "linked sources",
                "results",
            } <= {r["area"] for r in coverage if r["record"] == k}

    for k in keys:
        areas = [r for r in coverage if r["record"] == k]
        assert len(areas) == 6 and len({r["area"] for r in areas}) == 6
        assert all(r["assessment"] and r["locator"] for r in areas)
assert seen == set(changes)
assert sum(len(load(f.parent / "checks.csv")) for f in modules) == len(ev)
numbers = Counter(x["record"] for x in ev)
for k, x in changes.items():
    assert int(x["checks_after"]) - int(x["checks_before"]) == numbers[k]
    if k in reports:
        assert numbers[k] == int(reports[k]["new_tests"])
        assert x["checks_before"] == reports[k]["previous_tests"]
    else:
        assert x["after"] == "Inaccessible" and x["before"] == "Pending"
assert Counter(x["after"] for x in changes.values()) == {
    "Inaccessible": 8,
    "Fully audited": 5,
    "Partial": 20,
}
full = {k for k, x in changes.items() if x["after"] == "Fully audited"}
assert all(
    changes[k]["before"] == "Pending" and changes[k]["tier"] == "Tier 1" for k in full
)
moves = Counter(
    (x["old_tier"], x["tier"]) for x in changes.values() if x["tier"] != x["old_tier"]
)
assert moves == {("Tier 1", "Tier 3"): 1, ("Tier 2", "Tier 1"): 2}
challenge = load("challenge.csv")
assert len(challenge) == 228 and all(
    all(r[k] for k in ("locator", "reading", "resolution", "reader")) for r in challenge
)
assert Counter(r["task"] for r in challenge if r["routed"] == "Yes") == {
    "check": 113,
    "report": 1,
}
assert {x["record"] for x in challenge if x["task"] == "report"} == seen
assert {x["id"]: x["record"] for x in challenge if x["task"] == "check"} == {
    k: x["record"] for k, x in claims.items()
}
high = load("priorities.csv")
assert len(high) == len({x["id"] for x in high}) == 24
for r in high:
    q = claims[r["id"]]
    assert (
        r["human"] == "Pending"
        and r["question"]
        and r["interpretation"] == q["reader_guidance"]
        and r["comparison"] == q["test"]
    )
issues = [x for x in ev if x["status"] == "conflict_as_printed"]
assert {x["id"] for x in issues} <= {x["id"] for x in high}
assert Counter(x["stream"] for x in issues) == {
    "mixed_context": 5,
    "downstream": 3,
    "primary": 3,
    "secondary": 3,
}
assert Counter(x["status"] for x in ev) == {
    "conflict_as_printed": 14,
    "conditional": 49,
    "compatible": 92,
    "unresolved": 40,
}
(a,) = load("baseline.csv")
(p,) = load("run.csv")
assert (
    int(p["tasks"]) == 114
    and int(p["screens_to_check"])
    == int(p["title_only"])
    == int(p["type_disagreements"])
    == int(p["material_disagreements"])
    == 0
)
assert (
    int(p["net_full"]) == len(full)
    and int(p["added"]) == int(p["new_exclusions"]) == 0
    and int(p["merged"]) == 1
)
assert a["retained"] in changes and a["merged"] not in changes
assert changes[a["context"]]["tier"] == "Tier 3"
assert (
    int(a["priority_after"])
    == int(a["priority_before"]) - len(full) - 1 - int(p["merged"])
    == 391
)
assert (
    int(p["backlog_after"])
    == int(p["backlog_before"]) - len(full) - int(p["merged"])
    == 6319
)
fresh = [x for x in changes.values() if x["flag_roots"] and not x["old_roots"]]
assert len(fresh) == 6 and all(x["after"] == "Partial" for x in fresh)
groups = {k for x in fresh for k in x["flag_roots"].split("|")}
assert (
    groups
    == set(a["newly_counted"].split("|"))
    == {r["root"] for r in issues if r["stream"] in ("primary", "secondary")}
    | {a["prior_conflict"]}
)
assert len(groups) == 7 and a["prior_conditional"] == claims["mee32-05"]["root"]
for path, i, status in [
    ("2026-12-16-emc-systematic", "pairs-01", "conflict_as_printed"),
    ("2026-12-16-emc-survival", "imaging-37", "conflict_as_printed"),
    ("2026-12-18-emc-attribution", "laser30-22", "conditional"),
]:
    (row,) = [x for x in load("../" + path + "/evidence.csv") if x["id"] == i]
    assert row["status"] == status and row["root"] in groups
print(
    "Verified 195 checks, 33 decisions, five full audits, one duplicate, 228 challenges and 24 human review questions."
)
