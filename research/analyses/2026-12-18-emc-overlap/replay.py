"""Check packet 28 offline. Optionally supply the private source-cache root."""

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
assert len(modules) == 7
ev = load("evidence.csv")
assert len(ev) == len({r["id"] for r in ev}) == 156
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == 30 and len(reports) == 27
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
    "Pending": 3,
    "Partial": 22,
    "Fully audited": 5,
}
full = {k for k, v in changes.items() if v["after"] == "Fully audited"}
new_full = {k for k in full if changes[k]["before"] != "Fully audited"}
assert full == new_full
assert Counter(changes[k]["tier"] for k in new_full) == {
    "Tier 1": 4,
    "Tier 2": 1,
}
assert sum(changes[k]["before"] == "Partial" for k in new_full) == 3
new = {k for k, x in changes.items() if not x["before"]}
assert len(new) == 12 and {r["record"] for r in load("additions/records.csv")} == new
assert Counter(r["action"] for r in load("additions/discovery.csv")) == {
    "linked": 28,
    "new": 12,
}
votes = load("screen/votes.csv")
roster = {r["rank"]: r for r in load("screen/roster.csv")}
assert {r["record"] for r in roster.values()} == new
assert len(roster) == len(load("screen/decisions.csv")) == 12
for r in load("screen/decisions.csv"):
    v = [x for x in votes if x["rank"] == r["rank"]]
    assert len(v) == len({x["reader"] for x in v}) == 2
    assert r["record"] == roster[r["rank"]]["record"]
    for col in ["code", "material"]:
        assert "".join(x[col] for x in v) == r[col + "_pair"]
challenge = load("challenge.csv")
assert (
    len({(r["task"], r["record"], r["id"]) for r in challenge}) == len(challenge) == 137
)
assert all(
    all(r[k] for k in ("locator", "reading", "resolution", "reader")) for r in challenge
)
assert Counter(r["task"] for r in challenge if r["routed"] == "Yes") == {
    "screen": 9,
    "report": 1,
    "check": 95,
}
screens = {r["record"] for r in challenge if r["task"] == "screen"}
assert len(screens) == 12 and screens == new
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
assert len(pri) == 32 and {
    r["id"] for r in ev if r["status"] == "conflict_as_printed"
} <= {r["id"] for r in pri}
assert {r["id"] for r in pri} <= claims.keys()
active = {
    r["root"]
    for r in ev
    if r["stream"] in {"primary", "secondary"} and r["status"] == "conflict_as_printed"
}
added = {k for k, x in changes.items() if x["flag_roots"] and not x["old_roots"]}
assert added == {"PMID:17302560"} and added <= new_full
old = {v for x in changes.values() for v in x["old_roots"].split("|") if v}
now = {v for x in changes.values() for v in x["flag_roots"].split("|") if v}
assert old <= now and now - old == active - old == {
    "gap28-model",
    "ma28-class",
    "core28-band",
}
assert active & old == {"specimens18-panels", "genes-tcf12"}
assert (
    claims["geno28-02"]["stream"] == "mixed_context"
    and claims["geno28-02"]["root"] == "phase-genie"
)
assert claims["link28-13"]["root"] == claims["drug28-14"]["root"]
assert Counter(r["stream"] for r in ev if r["status"] == "conflict_as_printed") == {
    "primary": 2,
    "secondary": 3,
    "downstream": 1,
    "mixed_context": 14,
}
assert [r["id"] for r in ev if r["status"] == "publicly_corrected"] == []
assert Counter(
    (r["old_tier"], r["tier"])
    for r in changes.values()
    if r["old_tier"] and r["old_tier"] != r["tier"]
) == {
    ("Tier 2", "Tier 1"): 1,
    ("Tier 3", "Tier 2"): 1,
    ("Tier 3", "Tier 1"): 1,
}
p = load("run.csv")[0]
assert int(p["tasks"]) == sum(r["routed"] == "Yes" for r in challenge)
assert int(p["net_full"]) == len(new_full) and int(p["added"]) == len(new)
assert int(p["backlog_after"]) - int(p["backlog_before"]) == len(new) - len(new_full)
assert {row["id"] for row in challenge if row["task"] == "check"} <= claims.keys()
print(
    "Verified 156 checks across 27 records, 5 new full audits, 12 paired screens, 137 challenges and 32 priorities."
)
