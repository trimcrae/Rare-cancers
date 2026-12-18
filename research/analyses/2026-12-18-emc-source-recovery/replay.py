"""Check packet 36 offline. Optionally supply the private source-cache root."""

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


run(D / "test_pool.py")
modules = sorted(D.glob("*/check.py"))
assert len(modules) == 6
ev = load("evidence.csv")
assert len(ev) == len({r["id"] for r in ev})
reports = {r["record"]: r for r in load("reports.csv")}
changes = {r["record"]: r for r in load("transitions.csv")}
assert len(changes) == len(reports) == 8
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
        assert (
            len(areas) == 6 + 9 * int(k == "PMID:14657948")
            and len({r["area"] for r in areas}) == 6
        )
        assert all(r["assessment"] and r["locator"] for r in areas)
assert seen == set(changes) == set(reports)
assert len(ev) == sum(len(load(f.parent / "checks.csv")) for f in modules)
for k, row in changes.items():
    assert (
        int(row["checks_after"]) - int(row["checks_before"])
        == sum(x["record"] == k for x in ev)
        == int(reports[k]["new_tests"])
    )
    assert (row["old_tier"] != row["tier"]) == (k == "W3126313433")
full = {
    k
    for k, r in changes.items()
    if r["after"] == "Fully audited" and r["before"] != "Fully audited"
}
assert full == {
    "PMID:11259746",
    "PMID:23599152",
    "10.18231/j.ijpo.2019.136",
    "10.18231/pjms.v.15.i.2.488-490",
    "10.21203/rs.3.rs-10959636/v1",
}
assert Counter(changes[k]["before"] for k in full) == {
    "Pending": 2,
    "Partial": 2,
    "Inaccessible": 1,
}
assert Counter(changes[k]["tier"] for k in full) == {"Tier 1": 3, "Tier 2": 2}
assert (
    changes["PMID:14657948"]["before"]
    == changes["PMID:14657948"]["after"]
    == "Fully audited"
)
challenge = load("challenge.csv")
assert all(
    all(r[k] for k in ("locator", "reading", "reader", "resolution")) for r in challenge
)
pairs = {(x["task"], x["id"] or x["record"]) for x in challenge}
assert len(challenge) == len(pairs)
assert all(
    (r["id"] in claims and claims[r["id"]]["record"] == r["record"])
    if r["task"] == "check"
    else r["task"] == "report" and r["record"] in changes
    for r in challenge
)
assert all(("check", x["id"]) in pairs for x in ev if x["status"] != "compatible")
assert any(("check", x["id"]) in pairs for x in ev if x["status"] == "compatible")
assert any(("report", k) in pairs for k in full)
high = load("priorities.csv")
assert len(high) == len({x["id"] for x in high})
assert all(
    r["human"] == "Pending"
    and r["question"]
    and r["interpretation"] == claims[r["id"]]["reader_guidance"]
    and r["comparison"] == claims[r["id"]]["test"]
    for r in high
)
assert {x["id"] for x in ev if x["status"] == "conflict_as_printed"} <= {
    x["id"] for x in high
}
for k, r in changes.items():
    new = set(filter(None, r["flag_roots"].split("|"))) - set(
        filter(None, r["old_roots"].split("|"))
    )
    assert new == {
        x["root"]
        for x in ev
        if x["record"] == k
        and x["status"] == "conflict_as_printed"
        and x["stream"] in {"primary", "secondary"}
    } - set(r["old_roots"].split("|"))
access = load("access.csv")
assert len(access) == len({x["record"] for x in access})
assert set(reports) <= {x["record"] for x in access}
assert full <= {x["record"] for x in access if x["route"] == "ready"}
assert all(
    r["source"].startswith("https://") and r["reason"] and r["next_step"]
    for r in access
)
intake = load("intake.csv")
urls = load("routes.csv")
assert len(intake) == len({r["record"] for r in intake}) == 378
assert len(urls) == 733 and len({x["url"] for x in urls}) == 726
assert {r["record"] for r in access} - {r["record"] for r in intake} == {
    "W3126313433",
    "PMID:14657948",
}
files = {r["record"] for r in intake if int(r["pdf"]) + int(r["xml"])}
assert files <= {r["record"] for r in access}
assert len(files) == 43 and full <= files
assert len(ev) == 122 and len(challenge) == 94 and len(high) == 20
assert Counter(r["status"] for r in ev) == {
    "conditional": 44,
    "compatible": 57,
    "unresolved": 13,
    "conflict_as_printed": 8,
}
assert {
    x["root"]
    for x in ev
    if x["status"] == "conflict_as_printed" and x["stream"] in ("primary", "secondary")
} == {"cardiac36-11", "cardiac36-13", "hand36-panel"}
assert all(
    r["checked"] and r["status"] and (not r["object"] or len(r["object"]) == 64)
    for r in urls
)
assert sum(int(x["routes"]) for x in intake) == len(urls)
for r in intake:
    rows = [x for x in urls if x["record"] == r["record"]]
    assert int(r["routes"]) == len(rows)
    for kind in ("PDF", "XML", "HTML"):
        assert int(r[kind.lower()]) == sum(x["format"] == kind for x in rows)
assert Counter(r["prior"] for r in intake if int(r["pdf"]) + int(r["xml"])) == {
    "Partial": 37,
    "Pending": 4,
    "Inaccessible": 2,
}
assert sum(x["routes"] == "0" for x in intake) == 19
assert len(load("attachments.csv")) == 4
(a,) = load("baseline.csv")
(p,) = load("run.csv")
assert int(p["net_full"]) == int(p["net_priority"]) == len(full)
assert int(p["tasks"]) == sum(r["routed"] == "Yes" for r in challenge)
assert (
    int(p["backlog_before"]) - int(p["backlog_after"]) - int(p["merged"])
    == int(a["priority_before"]) - int(a["priority_after"])
    == len(full)
)
assert (
    int(a["original_still_open_before"]) - int(a["original_still_open"])
    == len(full) + 1
)
assert (
    set(a["moved_to_full"].split("|")) == full
    and a["entered_priority"] == "W3126313433"
)
assert not any(
    int(p[k]) for k in ["added", "left_full", "new_exclusions", "screens_to_check"]
)
assert (
    a["merged"] == "10.1038/sj.modpathol.3800036"
    and int(p["merged"]) == 1
    and a["retained"] == "PMID:14657948"
)
assert int(p["ready"]) == len(full) == 5 and int(p["gap_to_25"]) == 20
assert int(p["additional_challenges"]) == 22
assert int(a["priority_after"]) == 373
if base:
    assert not (base / "inputs.jsonl").read_text().strip()
    tasks = [json.loads(t) for t in (base / "challenge.jsonl").read_text().splitlines()]
    assert {
        (t["task"], t["id"] if t["task"] == "check" else t["record"]) for t in tasks
    } == {
        (r["task"], r["id"] or r["record"]) for r in challenge if r["routed"] == "Yes"
    }
print(
    "Verified",
    len(ev),
    "checks,",
    len(challenge),
    "independent AI readings,",
    len(full),
    "new full reviews and all 378 starting source records.",
)
# Freeze the original pass separately. Source recovery changes availability, not membership.
first = load("entry.csv")
assert {r["record"] for r in first} == {r["record"] for r in intake}
old_files = {r["record"] for r in first if int(r["pdf"]) + int(r["xml"])}
assert len(old_files) == 37 and old_files <= files
assert sum(r["prior"] == "Partial" and r["record"] in old_files for r in first) == 34
assert files - old_files == {
    "10.18231/j.ijpo.2019.136",
    "10.18231/pjms.v.15.i.2.488-490",
    "PMID:11259746",
    "PMID:33299576",
    "PMID:41179314",
    "10.1038/sj.modpathol.3800036",
}
assert len(full & old_files) == 2
past = ["followup", "trialdata", "versions", "completion-pilot"]
series = []
for i, name in enumerate(past + ["source-recovery"], 11):
    folder = D.parent / ("2026-12-18-emc-" + name)
    with (folder / "run.csv").open() as f:
        (log,) = csv.DictReader(f)
    assert int(log["pilot"]) == i
    with (folder / "transitions.csv").open() as f:
        items = list(csv.DictReader(f))
    net = sum(
        (int(r["after"] == "Fully audited") - int(r["before"] == "Fully audited"))
        for r in items
        if r["tier"] in ("Tier 1", "Tier 2")
    )
    assert net == int(log["net_full"])
    series.append(net)
assert series == [5, 6, 1, 8, 5] and sum(series) / len(series) == float(
    p["rolling_mean"]
)
