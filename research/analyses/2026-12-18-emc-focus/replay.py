"""Check packet 31 offline. Optionally supply the private source-cache root."""

import csv
import hashlib
import json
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
assert len(ev) == len({r["id"] for r in ev}) == 216
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == 26 and len(reports) == 24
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
assert seen == set(changes) and seen - reports.keys() == {
    "10.1302/3114-210192",
    "CTOS:2019:3217271",
}
assert sum(len(load(f.parent / "checks.csv")) for f in modules) == len(ev)
numbers = Counter(r["record"] for r in ev)
for key, x in changes.items():
    assert int(x["checks_after"]) - int(x["checks_before"]) == numbers[key]
    if key in reports:
        assert numbers[key] == int(reports[key]["new_tests"])
        assert x["checks_before"] == reports[key]["previous_tests"]
assert Counter(x["after"] for x in changes.values()) == {
    "Inaccessible": 2,
    "Partial": 19,
    "Fully audited": 5,
}
full = {k for k, v in changes.items() if v["after"] == "Fully audited"}
new_full = {k for k in full if changes[k]["before"] != "Fully audited"}
assert len(new_full) == 5 and new_full == full
assert {changes[k]["tier"] for k in new_full} == {"Tier 1"}
assert sum(changes[k]["before"] == "Partial" for k in new_full) == 2
new = {k for k, x in changes.items() if not x["before"]}
assert len(new) == 2 and {r["record"] for r in load("additions/records.csv")} == new
assert new == {"FDA:BLA761097-2018", "EMA:004844-2019"}
assert {
    r["record"] for r in load("additions/discovery.csv") if r["action"] == "new"
} == new
votes = load("screen/votes.csv")
roster = {r["rank"]: r for r in load("screen/roster.csv")}
assert {r["record"] for r in roster.values()} == new
assert len(roster) == len(load("screen/decisions.csv")) == 2
for r in load("screen/decisions.csv"):
    v = [x for x in votes if x["rank"] == r["rank"]]
    assert len(v) == len({x["reader"] for x in v}) == 2
    assert r["record"] == roster[r["rank"]]["record"]
    for col in ["code", "material"]:
        assert "".join(x[col] for x in v) == r[col + "_pair"]
challenge = load("challenge.csv")
assert (
    len({(r["task"], r["record"], r["id"]) for r in challenge}) == len(challenge) == 190
)
assert all(
    all(r[k] for k in ("locator", "reading", "resolution", "reader")) for r in challenge
)
assert Counter(r["task"] for r in challenge if r["routed"] == "Yes") == {
    "screen": 2,
    "report": 1,
    "check": 136,
}
screens = {r["record"] for r in challenge if r["task"] == "screen"}
assert len(screens) == 2 and screens == new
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
assert len(pri) == 38 and {
    r["id"] for r in ev if r["status"] == "conflict_as_printed"
} <= {r["id"] for r in pri}

if base:
    texts = [json.loads(t) for t in (base / "inputs.jsonl").read_text().splitlines()]
    assert len(texts) == 2
    for i, t in enumerate(texts, 1):
        assert t["rank"] == i and not t["abstract"]
        row = roster[str(i)]
        assert (
            row["title"] == t["title"]
            and row["digest"]
            == hashlib.sha256(f"{i}. {t['title']}\n\n".encode()).hexdigest()
        )
assert {e["id"] for e in pri} <= claims.keys()
for p in pri:
    x = claims[p["id"]]
    assert (
        p["record"] == x["record"]
        and p["claim"] == x["reported"]
        and p["comparison"] == x["test"]
        and p["human"] == "Pending"
    )
assert {x["record"] for x in challenge if x["task"] == "report"} == seen

active = {
    r["root"]
    for r in ev
    if r["status"] == "conflict_as_printed" and r["stream"] in ("primary", "secondary")
}
flagged = {k for k, x in changes.items() if x["flag_roots"]}
assert len(active) == 26 and len(flagged) == 10 and len(full & flagged) == 2
for k, x in changes.items():
    assert not x["old_roots"]
    assert {g for g in x["flag_roots"].split("|") if g} == {
        r["root"]
        for r in ev
        if r["record"] == k
        and r["status"] == "conflict_as_printed"
        and r["stream"] in ("primary", "secondary")
    }
assert Counter(
    (x["old_tier"], x["tier"]) for x in changes.values() if x["old_tier"] != x["tier"]
) == {("Tier 2", "Tier 1"): 2, ("", "Tier 3"): 1, ("", "Tier 1"): 1}
p = load("run.csv")[0]
assert int(p["tasks"]) == sum(r["routed"] == "Yes" for r in challenge)
assert int(p["net_full"]) == len(new_full) and int(p["added"]) == len(new)
assert int(p["backlog_after"]) - int(p["backlog_before"]) == len(new) - int(
    p["merged"]
) - len(new_full)
assert {row["id"] for row in challenge if row["task"] == "check"} <= claims.keys()
assert Counter(x["status"] for x in ev) == {
    "compatible": 89,
    "conditional": 55,
    "unresolved": 43,
    "conflict_as_printed": 29,
}
prior = load("baseline.csv")
assert len(prior) == 1
a = prior[0]
assert (
    int(a["priority_after"])
    == int(a["priority_before"])
    + sum(changes[k]["tier"] in ("Tier 1", "Tier 2") for k in new)
    - len(full)
    == 398
)
old = set(a["retained"].split("|"))
prior_downstream = set(a["previous_downstream"].split("|"))
assert len(old) == 5 and len(prior_downstream) == 2 and old.isdisjoint(prior_downstream)
assert len(active - old - prior_downstream) == 19
for path in [
    "../2026-12-16-emc-landmarks/evidence.csv",
    "../2026-12-17-emc-transfer/evidence.csv",
]:
    prior_downstream -= {
        r["root"]
        for r in load(path)
        if r["status"] == "conflict_as_printed" and r["stream"] == "downstream"
    }
assert not prior_downstream
print(
    "Verified 216 checks on 24 reports, two access gaps, five full audits, two paired screens, 190 challenges and 38 priorities."
)
