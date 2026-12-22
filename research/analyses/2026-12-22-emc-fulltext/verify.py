"""Offline review of packet linkage. Optional --tracker compares the dated checkpoint."""
import argparse
from collections import Counter
import csv
from io import StringIO
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
TRACKER = HERE.parents[1] / "emc-review-progress" / "progress.csv"
START = "18d0f0971bf4854acd804babf118ef8ab33103de"
ALIAS = "DOI:10.13140/rg.2.2.12815.25769"
ARTICLE = "10.55920/2771-019x/1036"
REOPEN = {"W2362965606", "W2373966478", "W2380516673"}


def read(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def priorities(rows):
    return {r["record"]: r for r in rows if r["tier"] in {"Tier 1", "Tier 2"}}


def missing(data):
    return {key for key, r in data.items() if r["text_on_hand"] != "Yes"}


def validate_snapshot(records):
    raw = subprocess.check_output(
        ["git", "show", f"{START}:research/emc-review-progress/progress.csv"],
        cwd=HERE, encoding="utf-8-sig"
    )
    before = priorities(csv.DictReader(StringIO(raw)))
    current = priorities(read(TRACKER))
    assert missing(before) == records and missing(current) == records - {ALIAS}
    assert set(current) == set(before) - {ALIAS}
    assert all(before[k]["tier"] == row["tier"] for k, row in current.items())
    assert before[ARTICLE]["status"] == "Partial"
    assert current[ARTICLE]["status"] == "Fully audited"
    assert int(current[ARTICLE]["checks"]) == 6 + sum(int(before[k]["checks"]) for k in (ARTICLE, ALIAS))
    assert {k for k in current if before[k]["available_exhausted"] == "Yes"
            and current[k]["available_exhausted"] != "Yes"} == REOPEN
    assert {k for k in current if current[k]["major_roots"]} == {
        k for k in before if before[k]["major_roots"]}
    assert all(before[k]["major_roots"] == current[k]["major_roots"] for k in current)
    assert len({root for r in current.values() for root in r["major_roots"].split("|") if root}) == 118
    for tier in ("Tier 1", "Tier 2"):
        rows = [r for r in current.values() if r["tier"] == tier]
        print(tier, len(rows), Counter(r["status"] for r in rows),
              Counter(r["available_basis"] for r in rows),
              Counter(r["review_action"] for r in rows if r["available_exhausted"] != "Yes"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tracker", action="store_true", help="Run on the packet 81 checkout")
    args = parser.parse_args()
    routes = read("routes.csv")
    records = {row["record"] for row in routes}
    assert len(records) == len(routes) == 270
    assert Counter(r["tier"] for r in routes) == {"Tier 1": 208, "Tier 2": 62}
    assert Counter(r["tier"] for r in routes if 1 <= int(r["rank"] or 0) <= 100) == {
        "Tier 1": 33, "Tier 2": 32}
    sources = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))
    log = {row["key"]: row for row in sources}
    assert len(log) == len(sources) == 782
    assert {k for r in routes for k in r["requests"].split("|")} == set(log)
    assert len({row["url"] for row in sources}) == 773
    assert all(not row["bytes"] or re.fullmatch("[a-f0-9]{64}", row["sha256"]) for row in sources)
    assert len({r["graph_request"] for r in routes}) == 266
    for row in routes:
        keys = set(row["requests"].split("|"))
        key = row["graph_request"]
        assert key in keys and log[key]["status"] == 200
        assert log[key]["url"] == row["linked_query"]
        assert any(log[k]["status"] == 200 and log[k]["format"] in
                   {"text/xml", "application/json"} for k in keys - {key})
    extra = read("catalogues.csv")
    assert len({r["lookup"] for r in extra}) == len(extra) == 32
    assert {r["record"] for r in extra} <= records
    assert {r["record"] for r in routes if r["result"] == "Uploaded journal copy"} == {ALIAS}
    assert log["doc191"]["sha256"] == "229219057e4e5f56dc28d54af8b12517a6683465a5deda106a17021fa28b30fe"
    native = read("native.csv")
    assert {r["record"] for r in native if r["label"] == "Free download listed"} == REOPEN
    assert {r["record"] for r in routes if r["result"] == "Free download lead"} == REOPEN
    evidence = read("evidence.csv")
    assert len({r["id"] for r in evidence}) == len(evidence) == 15
    assert {r["record"] for r in evidence} == {ARTICLE} | {r["record"] for r in native}
    assert {r["record"] for r in evidence} == {r["record"] for r in read("challenge.csv")}
    assert len(read("coverage.csv")) == 7
    print("270 reports, 782 linked lookups, 32 supplemental catalogue routes, 15 checks")
    if args.tracker:
        validate_snapshot(records)


if __name__ == "__main__":
    main()
