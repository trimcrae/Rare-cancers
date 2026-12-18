"""Check packet 25 offline. Optionally supply the private source-cache root."""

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
assert len(ev) == len({r["id"] for r in ev}) == 211
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == 59 and len(reports) == 41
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
    "Pending": 18,
    "Partial": 27,
    "Fully audited": 14,
}
full = {k for k, v in changes.items() if v["after"] == "Fully audited"}
assert all(changes[k]["tier"] == "Tier 1" for k in full)
assert sum(k.startswith("CTG:") for k in full) == 8
assert sum(changes[k]["before"] == "Partial" for k in full) == 3
new = {k for k, x in changes.items() if not x["before"]}
assert len(new) == 19 and {r["record"] for r in load("additions/records.csv")} == new
assert Counter(r["action"] for r in load("additions/discovery.csv")) == {
    "linked": 11,
    "new": 19,
}
votes = load("screen/votes.csv")
roster = {r["rank"]: r for r in load("screen/roster.csv")}
assert {r["record"] for r in roster.values()} == new
assert len(roster) == len(load("screen/decisions.csv")) == 19
for r in load("screen/decisions.csv"):
    v = [x for x in votes if x["rank"] == r["rank"]]
    assert len(v) == len({x["reader"] for x in v}) == 2
    assert r["record"] == roster[r["rank"]]["record"]
    for col in ["code", "material"]:
        assert "".join(x[col] for x in v) == r[col + "_pair"]
challenge = load("challenge.csv")
assert (
    len({(r["task"], r["record"], r["id"]) for r in challenge}) == len(challenge) == 214
)
assert all(
    all(r[k] for k in ("locator", "reading", "resolution", "reader")) for r in challenge
)
assert Counter(r["task"] for r in challenge if r["routed"] == "Yes") == {
    "screen": 19,
    "report": 2,
    "check": 157,
}
assert {r["record"] for r in challenge if r["task"] == "screen"} == new
assert full <= {r["record"] for r in challenge if r["task"] == "report"}
assert {e["id"] for e in ev if e["status"] != "compatible"} <= {
    r["id"] for r in challenge if r["task"] == "check"
}
pri = load("priorities.csv")
assert len(pri) == 40 and {
    r["id"] for r in ev if r["status"] == "conflict_as_printed"
} <= {r["id"] for r in pri}
assert {r["id"] for r in pri} - claims.keys() == {"bleed-11", "bleed-15"}
active = {
    r["root"]
    for r in ev
    if r["stream"] in {"primary", "secondary"} and r["status"] == "conflict_as_printed"
}
added = {k for k, x in changes.items() if x["flag_roots"] and not x["old_roots"]}
assert len(added) == 8 and len(added & full) == 7
assert len(active) == 18 and active | {"bleed-wound", "bleed-center"} == {
    v for k in added for v in changes[k]["flag_roots"].split("|")
}
print(
    "Verified 211 checks, 14 full audits, 19 paired screens, 214 challenge entries and 8 newly counted records."
)
