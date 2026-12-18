"""Check packet 33 offline. Optionally supply the private source-cache root."""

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
assert len(ev) == len({r["id"] for r in ev}) == 118
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == 20 and len(reports) == 13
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
        assert x["after"] == "Inaccessible" and x["before"] in {
            "Pending",
            "Inaccessible",
        }
assert Counter(x["after"] for x in changes.values()) == {
    "Inaccessible": 7,
    "Fully audited": 6,
    "Partial": 7,
}
full = {k for k, x in changes.items() if x["after"] == "Fully audited"}
assert all(
    changes[k]["before"] in {"Pending", "Partial"} and changes[k]["tier"] == "Tier 1"
    for k in full
)
moves = Counter(
    (x["old_tier"], x["tier"]) for x in changes.values() if x["tier"] != x["old_tier"]
)
assert moves == {("", "Tier 1"): 1, ("Tier 2", "Tier 1"): 1}
challenge = load("challenge.csv")
assert len(challenge) == 139 and all(
    all(r[k] for k in ("locator", "reading", "resolution", "reader")) for r in challenge
)
assert Counter(r["task"] for r in challenge if r["routed"] == "Yes") == {
    "check": 72,
    "screen": 1,
    "report": 1,
}
assert {x["record"] for x in challenge if x["task"] == "report"} == seen
assert {x["id"]: x["record"] for x in challenge if x["task"] == "check"} == {
    k: x["record"] for k, x in claims.items()
}
high = load("priorities.csv")
assert len(high) == len({x["id"] for x in high}) == 23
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
    "mixed_context": 12,
    "research": 1,
}
assert Counter(x["status"] for x in ev) == {
    "conflict_as_printed": 13,
    "conditional": 34,
    "compatible": 52,
    "unresolved": 19,
}
(a,) = load("baseline.csv")
(p,) = load("run.csv")
assert int(p["tasks"]) == sum(r["routed"] == "Yes" for r in challenge) == 74
assert (
    int(p["net_full"]) == len(full) == 6
    and int(p["from_partial"])
    == sum(changes[k]["before"] == "Partial" for k in full)
    == 4
)
assert int(p["added"]) == 1 and int(p["merged"]) == int(p["new_exclusions"]) == 0
assert int(a["priority_after"]) == int(a["priority_before"]) - len(full) + 1 == 386
assert (
    int(a["original_still_open"])
    == int(a["original_still_open_before"]) - len(full)
    == 384
)
assert int(p["backlog_after"]) == int(p["backlog_before"]) - len(full) + 1 == 6314
assert all(x["flag_roots"] == x["old_roots"] for x in changes.values())
assert [changes[k]["flag_roots"] for k in sorted(full) if changes[k]["flag_roots"]] == [
    a["moved_to_full"]
] * 2
assert sum(x["before"] == "Inaccessible" for x in changes.values()) == 1
(roster,) = load("screen/roster.csv")
votes = load("screen/votes.csv")
(screen,) = load("screen/decisions.csv")
(new,) = load("additions/records.csv")
(discovery,) = load("additions/discovery.csv")
assert (
    roster["record"]
    == screen["record"]
    == new["record"]
    == discovery["record"]
    == a["added"]
)
assert (
    roster["title"] == new["title"]
    and new["source"] == discovery["source"] == changes[a["added"]]["source"]
)
assert len({v["reader"] for v in votes}) == 2 and all(
    v["rank"] == screen["rank"] == roster["rank"] == "1" for v in votes
)
assert "".join(v["code"] for v in votes) == screen["code_pair"] == "UP"
assert "".join(v["material"] for v in votes) == screen["material_pair"] == "??"
assert (
    int(p["type_disagreements"]) == int(p["title_only"]) == 1
    and int(p["material_disagreements"]) == 0
)
assert (
    hashlib.sha256(f"1. {roster['title']}\n\n".encode()).hexdigest() == roster["digest"]
)
assert [x["record"] for x in challenge if x["task"] == "screen"] == [a["added"]]
if base:
    assert json.loads((base / "inputs.jsonl").read_text()) == {
        "rank": 1,
        "title": roster["title"],
        "abstract": "",
    }
    for v, name in zip(votes, ["voteA.csv", "voteB.csv"], strict=True):
        (src,) = load(base / name)
        assert (
            all(v[k] == src[k] for k in ("rank", "code", "material"))
            and src["reason"] in screen["rationale"]
        )
for folder, key, expected in [
    ("2026-12-18-emc-horizons", "al29-13", "Grade ≥3"),
    ("2026-12-18-emc-followup", "reg32-10", "1.8 months"),
    ("2026-12-17-emc-transfer", "wang-30", "35/57"),
    ("2026-12-17-emc-transfer", "wang-34", "35/57"),
]:
    (old,) = [x for x in load(D.parent / folder / "evidence.csv") if x["id"] == key]
    assert expected in " ".join(old.values())
    if key.startswith("wang-"):
        assert old["root"] == a["moved_to_full"]
assert claims["design33-02"]["status"] == claims["all33-07"]["status"] == "conditional"
print(
    "Verified 20 reports, 118 checks, 139 challenge rows, 6 full AI audits and 1 additional source."
)
