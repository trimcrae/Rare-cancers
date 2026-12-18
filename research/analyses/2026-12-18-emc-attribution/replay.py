"""Check packet 30 offline. Optionally supply the private source-cache root."""

import csv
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
assert len(ev) == len({r["id"] for r in ev}) == 153
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == 41 and len(reports) == 41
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
for section, key, record in [
    ("jp", "tj", "W606068179"),
    ("laser", "poster", "W370199406"),
]:
    receipt = json.loads((D / section / "sources.json").read_text())["items"][key]
    assert (
        receipt["status"] == 200 and receipt["record"] == record and record in changes
    )
    assert receipt["citation_doi"] in (D / section / "README.md").read_text()
    if base:
        page = (base / section / "raw" / key).read_text()
        for field in ["citation_doi", "citation_firstpage", "citation_title"]:
            assert '<meta name="' + field + '" content="' + receipt[field] + '"' in page
assert seen == set(changes)
assert seen - set(reports) == {
    k for k, x in changes.items() if x["after"] == "Inaccessible"
}
assert len(seen - set(reports)) == 0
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
    "Partial": 35,
    "Fully audited": 6,
}
full = {k for k, v in changes.items() if v["after"] == "Fully audited"}
new_full = {k for k in full if changes[k]["before"] != "Fully audited"}
assert len(new_full) == 6 and new_full == full
assert {changes[k]["tier"] for k in new_full} == {"Tier 1"}
assert sum(changes[k]["before"] == "Partial" for k in new_full) == 1
new = {k for k, x in changes.items() if not x["before"]}
assert len(new) == 16 and {r["record"] for r in load("additions/records.csv")} == new
assert Counter(r["action"] for r in load("additions/discovery.csv")) == {
    "linked": 43,
    "new": 16,
}
votes = load("screen/votes.csv")
roster = {r["rank"]: r for r in load("screen/roster.csv")}
assert {r["record"] for r in roster.values()} == new
assert len(roster) == len(load("screen/decisions.csv")) == 16
for r in load("screen/decisions.csv"):
    v = [x for x in votes if x["rank"] == r["rank"]]
    assert len(v) == len({x["reader"] for x in v}) == 2
    assert r["record"] == roster[r["rank"]]["record"]
    for col in ["code", "material"]:
        assert "".join(x[col] for x in v) == r[col + "_pair"]
challenge = load("challenge.csv")
assert (
    len({(r["task"], r["record"], r["id"]) for r in challenge}) == len(challenge) == 182
)
assert all(
    all(r[k] for k in ("locator", "reading", "resolution", "reader")) for r in challenge
)
assert Counter(r["task"] for r in challenge if r["routed"] == "Yes") == {
    "screen": 14,
    "report": 1,
    "check": 92,
}
screens = {r["record"] for r in challenge if r["task"] == "screen"}
assert len(screens) == 16 and screens == new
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
assert len(pri) == 25 and {
    r["id"] for r in ev if r["status"] == "conflict_as_printed"
} <= {r["id"] for r in pri}
previous = {
    e["id"]: e
    for e in load("../2026-12-16-emc-diagnosis/evidence.csv")
    if e["id"] in ("language-17",)
}
assert {e["root"] for e in previous.values()} == {"antonescu-volume"}
assert {r["id"] for r in pri} - claims.keys() == previous.keys()
for p in pri:
    x = (claims | previous)[p["id"]]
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
    if r["stream"] in {"primary", "secondary"} and r["status"] == "conflict_as_printed"
}
added = {k for k, x in changes.items() if x["flag_roots"] and not x["old_roots"]}
assert len(added) == 4 and added & full == {"PMID:19174999"}
assert changes["PMID:19174999"]["flag_roots"] == "antonescu-volume"
assert active == {"safe30-taf", "jr30-bras-year", "laser30-clock"}
assert {changes[k]["flag_roots"] for k in added - full} == active
assert Counter(x["stream"] for x in ev if x["status"] == "conflict_as_printed") == {
    "primary": 2,
    "secondary": 2,
    "mixed_context": 7,
    "downstream": 2,
}
assert not any(x["status"] == "publicly_corrected" for x in ev)
assert Counter(
    (x["old_tier"], x["tier"]) for x in changes.values() if x["old_tier"] != x["tier"]
) == {
    ("Tier 3", "Tier 1"): 3,
    ("Unassigned", "Tier 1"): 1,
    ("", "Tier 3"): 13,
    ("", "Tier 1"): 3,
}
p = load("run.csv")[0]
assert int(p["tasks"]) == sum(r["routed"] == "Yes" for r in challenge)
assert int(p["net_full"]) == len(new_full) and int(p["added"]) == len(new)
assert int(p["backlog_after"]) - int(p["backlog_before"]) == len(new) - int(
    p["merged"]
) - len(new_full)
assert {row["id"] for row in challenge if row["task"] == "check"} <= (
    claims | previous
).keys()
assert Counter(x["status"] for x in ev) == {
    "compatible": 68,
    "conditional": 18,
    "unresolved": 54,
    "conflict_as_printed": 13,
}
assert all(
    x["routed"] == "Yes"
    for x in challenge
    if x["task"] == "screen" and x["rank"] == "3"
)
assert {
    r["rank"] for r in challenge if r["task"] == "screen" and r["routed"] == "Yes"
} >= {"3", "15"}
print(
    "Verified 153 checks on 41 records, six new full audits, 16 paired screens, 182 challenges and 25 priorities."
)
