"""Verify the dated packet offline. Optional run scratch checks inputs and source files."""

import csv
import hashlib
import json
import runpy
import sys
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent


def rows(name):
    with (root / (name + ".csv")).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def index(name, key="record"):
    data = rows(name)
    result = {r[key]: r for r in data}
    assert len(data) == len(result)
    return result


sources = index("sources")
entry = index("entry")
decisions = index("decisions")
ev = index("evidence", "id")
areas = rows("coverage")
ch = rows("challenge")
log = rows("run")[0]
assert len(entry) == 373 and entry.keys() == index("access").keys()
assert len({r["url"] for r in rows("routes")}) == 762
assert sum(int(r["pdf"]) + int(r["xml"]) > 0 for r in entry.values()) == 74
assert sum(r["text_on_hand"] == "Yes" for r in entry.values()) == 80
assert len(sources) == 34 and sources.keys() == decisions.keys() <= entry.keys()
assert all(
    s["source"].startswith("https://") and len(s["sha256"]) == 64
    for s in sources.values()
)
assert len(ev) == 602 and len(areas) == 6 * len(sources)
assert {r["id"] for r in rows("comparisons")} == {
    i for i, r in ev.items() if r["status"] == "conflict_as_printed"
}
assert Counter(r["status"] for r in decisions.values()) == {
    "Fully audited": 22,
    "Partial": 12,
}
assert all(
    r["prior_status"] != "Fully audited" and r["eligibility"] == "Eligible"
    for r in decisions.values()
)
assert sum(d["prior_tier"] != d["tier"] for d in decisions.values()) == 8
assert (
    sum(
        d["prior_status"] == "Partial" and d["status"] == "Fully audited"
        for d in decisions.values()
    )
    == 8
)
assert (
    sum(
        r["tier"] == "Tier 1" and r["status"] == "Fully audited"
        for r in decisions.values()
    )
    == 21
)
assert 373 - int(log["net_priority"]) == int(log["priority_backlog_after"]) == 351
assert (
    sum(map(int, log["rolling_five"].split())) / 5 == float(log["rolling_mean"]) == 8.4
)
for k, s in sources.items():
    assert entry[k]["text_on_hand"] == "Yes"
    assert {r["area"] for r in areas if r["record"] == k} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert sum(r["record"] == k for r in ev.values()) == int(s["current_checks"])
    assert all(
        r["assessment"].strip() and r["locator"].strip()
        for r in areas
        if r["record"] == k
    )
    assert decisions[k]["next_step"].strip()
assert len(ch) == len({(r["record"], r["id"]) for r in ch}) == 379
for r in ch:
    assert r["record"] in sources and r["reading"].strip() and r["resolution"].strip()
    if r["id"]:
        assert ev[r["id"]]["record"] == r["record"]
routed = {(r["task"], r["id"] or r["record"]) for r in ch if r["routed"] == "Yes"}
assert len(routed) == int(log["tasks"]) == 357
assert all(("check", i) in routed for i, r in ev.items() if r["status"] != "compatible")


def sample(keys):
    return sorted(
        keys, key=lambda k: hashlib.sha256(("emc-qc-v1|" + k).encode()).digest()
    )[: (len(keys) + 9) // 10]


clean = sample([i for i, r in ev.items() if r["status"] == "compatible"])
full = sample([k for k, d in decisions.items() if d["status"] == "Fully audited"])
assert len(clean) == 28 and len(full) == 3
assert routed == {
    ("check", i) for i, r in ev.items() if r["status"] != "compatible" or i in clean
} | {("report", k) for k in full}
# Two different endpoints in Angelucci and two follow-up summaries in Bishop.
assert round(100 * (1 - 9 / 10.93), 2) == 17.66 and round(10.93 * 0.70, 3) == 7.651
assert 56 / (200 / 100) == 28 and 23 + 10 + 8 == 41
for reported_median, landmark, survival in [(89, 120, 0.66), (59, 60, 0.75)]:
    assert reported_median < landmark and survival > 0.5
# Independent transcription of all 26 rows in Dulken.
emc, *controls = rows("controls")
assert emc["overexpressing"] == emc["total"] == "25"
assert len(controls) == 25
assert [
    sum(int(r[c]) for r in controls)
    for c in ("total", "overexpressing", "limited", "negative")
] == [685, 0, 74, 593]
for r in controls:
    n = int(r["total"])
    vals = [int(r[x]) for x in ("overexpressing", "limited", "negative")]
    rates = [int(r[x]) for x in ("percent_over", "percent_limited", "percent_negative")]
    if r["diagnosis"] == "Dermatofibrosarcoma protuberans":
        assert (
            vals == [0, 5, 3]
            and n == 26
            and rates == [0, 19, 81]
            and n - sum(vals) == 18
        )
    else:
        assert sum(vals) == n
        assert all(
            abs(100 * v / n - p) <= 0.500001 for v, p in zip(vals, rates, strict=True)
        )
assert [round(100 * v / 685, 1) for v in (69, 74)] == [10.1, 10.8]
for script in sorted((root / "rechecks").glob("*.py")):
    print(script.stem)
    runpy.run_path(str(script))
if len(sys.argv) > 1:
    scratch = Path(sys.argv[1])
    for s in sources.values():
        with (scratch / "originals" / (s["n"] + ".pdf")).open("rb") as f:
            assert hashlib.file_digest(f, "sha256").hexdigest() == s["sha256"]
    tasks = [
        json.loads(line) for line in (scratch / "finish.jsonl").read_text().splitlines()
    ]
    assert routed == {(r["task"], r.get("id", r["record"])) for r in tasks}
    assert not (scratch / "inputs.jsonl").read_text().strip()
print(
    "34 reports, 602 checks, 357 routed and 22 additional challenges. Arithmetic and coverage verified."
)
