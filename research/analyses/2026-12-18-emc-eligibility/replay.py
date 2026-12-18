"""Check packet 27 offline. Optionally supply the private source-cache root."""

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
assert len(modules) == 9
ev = load("evidence.csv")
assert len(ev) == len({r["id"] for r in ev}) == 213
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == 123 and len(reports) == 36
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
assert seen == set(reports)
assert sum(len(load(f.parent / "checks.csv")) for f in modules) == len(ev)
if base:
    run(D / "discovery.py", base)
numbers = Counter(r["record"] for r in ev)
for key, x in changes.items():
    assert int(x["checks_after"]) - int(x["checks_before"]) == numbers[key]
    if key in reports:
        assert numbers[key] == int(reports[key]["new_tests"])
        assert x["checks_before"] == reports[key]["previous_tests"]
assert Counter(x["after"] for x in changes.values()) == {
    "Pending": 87,
    "Inaccessible": 1,
    "Partial": 22,
    "Fully audited": 13,
}
full = {k for k, v in changes.items() if v["after"] == "Fully audited"}
new_full = {k for k in full if changes[k]["before"] != "Fully audited"}
assert full == new_full
assert Counter(changes[k]["tier"] for k in new_full) == {
    "Tier 1": 11,
    "Tier 2": 2,
}
assert sum(changes[k]["before"] == "Partial" for k in new_full) == 6
new = {k for k, x in changes.items() if not x["before"]}
assert len(new) == 101 and {r["record"] for r in load("additions/records.csv")} == new
assert Counter(r["action"] for r in load("additions/discovery.csv")) == {
    "linked": 138,
    "new": 101,
}
votes = load("screen/votes.csv")
roster = {r["rank"]: r for r in load("screen/roster.csv")}
assert {r["record"] for r in roster.values()} == new
assert len(roster) == len(load("screen/decisions.csv")) == 101
for r in load("screen/decisions.csv"):
    v = [x for x in votes if x["rank"] == r["rank"]]
    assert len(v) == len({x["reader"] for x in v}) == 2
    assert r["record"] == roster[r["rank"]]["record"]
    for col in ["code", "material"]:
        assert "".join(x[col] for x in v) == r[col + "_pair"]
challenge = load("challenge.csv")
assert (
    len({(r["task"], r["record"], r["id"]) for r in challenge}) == len(challenge) == 300
)
assert all(
    all(r[k] for k in ("locator", "reading", "resolution", "reader")) for r in challenge
)
assert Counter(r["task"] for r in challenge if r["routed"] == "Yes") == {
    "screen": 90,
    "report": 2,
    "check": 137,
}
screens = {r["record"] for r in challenge if r["task"] == "screen"}
assert len(screens) == 101 and screens == new
assert all(
    r["record"] in screens
    for r in load("screen/decisions.csv")
    if r["route"] == "verify"
)
assert full <= {r["record"] for r in challenge if r["task"] == "report"}
assert {e["id"] for e in ev if e["status"] != "compatible"} <= {
    r["id"] for r in challenge if r["task"] == "check"
}
pri = load("priorities.csv")
assert len(pri) == 35 and {
    r["id"] for r in ev if r["status"] == "conflict_as_printed"
} <= {r["id"] for r in pri}
assert {r["id"] for r in pri} <= claims.keys()
active = {
    r["root"]
    for r in ev
    if r["stream"] in {"primary", "secondary"} and r["status"] == "conflict_as_printed"
}
added = {k for k, x in changes.items() if x["flag_roots"] and not x["old_roots"]}
assert added == {"PMID:41852361"} and added <= new_full
old = {v for x in changes.values() for v in x["old_roots"].split("|") if v}
now = {v for x in changes.values() for v in x["flag_roots"].split("|") if v}
assert old <= now and now - old == active == {"safety27-22"}
assert Counter(r["stream"] for r in ev if r["status"] == "conflict_as_printed") == {
    "secondary": 1,
    "mixed_context": 22,
}
assert [r["id"] for r in ev if r["status"] == "publicly_corrected"] == ["safety27-20"]
assert Counter(
    (r["old_tier"], r["tier"])
    for r in changes.values()
    if r["old_tier"] and r["old_tier"] != r["tier"]
) == {
    ("Tier 1", "Tier 3"): 1,
    ("Unassigned", "Tier 1"): 2,
    ("Tier 3", "Tier 2"): 1,
    ("Tier 3", "Tier 1"): 3,
}
p = load("run.csv")[0]
assert int(p["tasks"]) == sum(r["routed"] == "Yes" for r in challenge)
assert int(p["net_full"]) == len(new_full) and int(p["added"]) == len(new)
assert int(p["backlog_after"]) - int(p["backlog_before"]) == len(new) - len(new_full)
assert {row["id"] for row in challenge if row["task"] == "check"} <= claims.keys()
print(
    "Verified 213 checks across 36 records, 13 new full audits, 101 paired screens, 300 challenges and 35 priorities."
)
