"""Check packet 34 offline. Optionally supply the private source-cache root."""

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
assert len(modules) == 6
ev = load("evidence.csv")
assert len(ev) == len({r["id"] for r in ev}) == 101
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == 20 and len(reports) == 16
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
assert seen | {"PMID:34340159"} == set(changes)
assert sum(len(load(f.parent / "checks.csv")) for f in modules) == len(ev)
numbers = Counter(x["record"] for x in ev)
for k, x in changes.items():
    assert int(x["checks_after"]) - int(x["checks_before"]) == numbers[k]
    if k in reports:
        assert numbers[k] == int(reports[k]["new_tests"])
        assert x["checks_before"] == reports[k]["previous_tests"]
    else:
        assert k in {
            "CiNii:1573105975743576576",
            "PMID:34340159",
            "PMID:36944557",
            "10.1016/j.labinv.2024.102252",
        }
assert Counter((x["before"], x["after"]) for x in changes.values()) == {
    ("Pending", "Inaccessible"): 2,
    ("Pending", "Pending"): 1,
    ("Partial", "Partial"): 9,
    ("Pending", "Partial"): 7,
    ("Partial", "Fully audited"): 1,
}
full = {k for k, x in changes.items() if x["after"] == "Fully audited"}
assert full == {"10.7860/jcdr/2021/47753.15319"}
assert all(
    r["outcome"] in {"Checked", "Not applicable"}
    for r in load("response/coverage.csv")
    if r["record"] in full
)
assert {k: x["old_tier"] for k, x in changes.items() if x["tier"] != x["old_tier"]} == {
    "PMID:34340159": "Tier 3",
    "PMID:41644428": "Tier 2",
    "PMID:36948401": "Tier 2",
}
assert all(
    x["tier"] == "Tier 1" for x in changes.values() if x["tier"] != x["old_tier"]
)
assert {
    k: x["flag_roots"] for k, x in changes.items() if x["old_roots"] != x["flag_roots"]
} == {"CTIS:2024-514776-40-00": "geis52-drilon-landmark"}
challenge = load("challenge.csv")
assert len(challenge) == 121 and all(
    all(r[x] for x in ("locator", "reading", "reader", "resolution")) for r in challenge
)
assert Counter(r["task"] for r in challenge if r["routed"] == "Yes") == {
    "check": 69,
    "report": 1,
}
assert {x["record"] for x in challenge if x["task"] == "report"} == set(changes)
assert {x["id"]: x["record"] for x in challenge if x["task"] == "check"} == {
    k: x["record"] for k, x in claims.items()
}
high = load("priorities.csv")
assert len(high) == len({x["id"] for x in high}) == 26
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
    "secondary": 2,
    "mixed_context": 9,
    "research": 1,
}
assert Counter(x["status"] for x in ev) == {
    "compatible": 36,
    "conditional": 33,
    "unresolved": 20,
    "conflict_as_printed": 12,
}
(a,) = load("baseline.csv")
(p,) = load("run.csv")
assert int(p["tasks"]) == 70
assert int(p["net_full"]) == int(p["from_partial"]) == len(full) == 1
assert (
    int(p["added"])
    == int(p["merged"])
    == int(p["new_exclusions"])
    == int(p["screens_to_check"])
    == 0
)
assert int(p["backlog_after"]) == int(p["backlog_before"]) - 1 == 6313
assert int(a["priority_before"]) == int(a["priority_after"]) == 386
assert int(a["original_still_open"]) == int(a["original_still_open_before"]) - 1 == 383
assert a["entered_priority"] == "PMID:34340159"
assert (
    a["moved_to_full"] == changes[next(iter(full))]["flag_roots"] == "cases32-36-limbs"
)
if base:
    assert not (base / "inputs.jsonl").read_text().strip()
    tasks = [json.loads(t) for t in (base / "challenge.jsonl").read_text().splitlines()]
    assert {
        (t["task"], t["id"] if t["task"] == "check" else t["record"]) for t in tasks
    } == {
        (r["task"], r["id"] or r["record"]) for r in challenge if r["routed"] == "Yes"
    }
for folder, key, root in [
    ("2026-12-18-emc-followup", "cases32-34", a["moved_to_full"]),
    ("2026-12-18-emc-trialdata", "uk33-13", claims["geis34-08"]["root"]),
    ("2026-12-17-emc-sunitinib", "course-22", claims["geis34-06"]["root"]),
    ("2026-12-17-emc-sunitinib", "course-23", claims["geis34-05"]["root"]),
    ("2026-12-18-emc-trialdata", "all33-09", claims["jp34-07"]["root"]),
]:
    (old,) = [r for r in load(D.parent / folder / "evidence.csv") if r["id"] == key]
    assert old["root"] == root
print(
    "Verified 20 report decisions, 101 checks, 121 independent AI challenges and one full audit."
)
