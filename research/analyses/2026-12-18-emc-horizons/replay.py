"""Check packet 29 offline. Optionally supply the private source-cache root."""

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
assert len(ev) == len({r["id"] for r in ev}) == 178
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == 31 and len(reports) == 27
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
assert seen == set(changes)
assert seen - set(reports) == {
    k for k, x in changes.items() if x["after"] == "Inaccessible"
}
assert len(seen - set(reports)) == 4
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
    "Inaccessible": 4,
    "Partial": 15,
    "Fully audited": 12,
}
full = {k for k, v in changes.items() if v["after"] == "Fully audited"}
new_full = {k for k in full if changes[k]["before"] != "Fully audited"}
assert len(new_full) == 11 and full - new_full == {
    "10.20873/10.20873/uft.2446-6492.2023v10n1p77"
}
assert Counter(changes[k]["tier"] for k in new_full) == {
    "Tier 1": 10,
    "Tier 2": 1,
}
assert sum(changes[k]["before"] == "Partial" for k in new_full) == 3
new = {k for k, x in changes.items() if not x["before"]}
assert len(new) == 4 and {r["record"] for r in load("additions/records.csv")} == new
assert Counter(r["action"] for r in load("additions/discovery.csv")) == {
    "linked": 196,
    "new": 4,
}
votes = load("screen/votes.csv")
roster = {r["rank"]: r for r in load("screen/roster.csv")}
assert {r["record"] for r in roster.values()} == new
assert len(roster) == len(load("screen/decisions.csv")) == 4
for r in load("screen/decisions.csv"):
    v = [x for x in votes if x["rank"] == r["rank"]]
    assert len(v) == len({x["reader"] for x in v}) == 2
    assert r["record"] == roster[r["rank"]]["record"]
    for col in ["code", "material"]:
        assert "".join(x[col] for x in v) == r[col + "_pair"]
challenge = load("challenge.csv")
assert (
    len({(r["task"], r["record"], r["id"]) for r in challenge}) == len(challenge) == 166
)
assert all(
    all(r[k] for k in ("locator", "reading", "resolution", "reader")) for r in challenge
)
assert Counter(r["task"] for r in challenge if r["routed"] == "Yes") == {
    "screen": 4,
    "report": 2,
    "check": 109,
}
screens = {r["record"] for r in challenge if r["task"] == "screen"}
assert len(screens) == 4 and screens == new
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
assert len(pri) == 36 and {
    r["id"] for r in ev if r["status"] == "conflict_as_printed"
} <= {r["id"] for r in pri}
previous = {
    e["id"]: e
    for e in load("../2026-12-16-emc-diagnosis/evidence.csv")
    if e["id"] in ("eleven-18", "figures-01")
}
assert {e["root"] for e in previous.values()} == {"oliveira-size"}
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
assert len(added) == 8 and added <= new_full
assert len(active) == 11 and "drilon-entries" in active
fresh = active - {"drilon-entries"}
assert fresh == {
    "rt29-direction",
    "path29-citation",
    "path29-volume",
    "path29-pages",
    "path29-initial",
    "gala-bone",
    "path29-name",
    "oka29-cytoband",
    "trbr29-panel",
    "path29-band",
}
assert {v for k in added for v in changes[k]["flag_roots"].split("|")} == active | {
    "oliveira-size"
}
assert changes["PMID:10955458"]["flag_roots"] == "oliveira-size"
assert changes["10.36348/sjpm.2020.v05i06.001"]["flag_roots"] == "drilon-entries"
assert Counter(x["stream"] for x in ev if x["status"] == "conflict_as_printed") == {
    "primary": 4,
    "secondary": 7,
    "research": 1,
    "mixed_context": 11,
}
assert not any(x["status"] == "publicly_corrected" for x in ev)
assert Counter(
    (x["old_tier"], x["tier"]) for x in changes.values() if x["old_tier"] != x["tier"]
) == {
    ("Tier 2", "Tier 1"): 1,
    ("Tier 3", "Tier 1"): 3,
    ("Unassigned", "Tier 1"): 1,
    ("", "Tier 3"): 4,
}
p = load("run.csv")[0]
assert int(p["tasks"]) == sum(r["routed"] == "Yes" for r in challenge)
assert int(p["net_full"]) == len(new_full) and int(p["added"]) == len(new)
assert int(p["backlog_after"]) - int(p["backlog_before"]) == len(new) - len(new_full)
assert {row["id"] for row in challenge if row["task"] == "check"} <= (
    claims | previous
).keys()
assert Counter(x["status"] for x in ev) == {
    "compatible": 77,
    "conditional": 29,
    "unresolved": 49,
    "conflict_as_printed": 23,
}
print(
    "Verified 178 checks on 27 reports, four access barriers, 11 new full audits, four paired screens, 166 challenges and 36 priorities."
)
