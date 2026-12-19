"""Replay the static evidence decisions against the inventory preceding packet 41."""

import csv
import hashlib
import io
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "1da60c99df25fbe18c8f51483ac9bb88e63591bd"
TRACK = "research/emc-review-progress/"


def before(name):
    data = subprocess.check_output(
        ["git", "show", BASE + ":" + TRACK + name], cwd=ROOT, text=True
    )
    return list(csv.DictReader(io.StringIO(data)))


def read(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f))


def verify(pool=None):
    old = {r["record"]: r for r in before("progress.csv")}
    decisions = read("decisions.csv")
    evidence = read("evidence.csv")
    index = {r["id"]: r for r in evidence}
    assert len(index) == len(evidence) == 149
    original = {
        k for k, r in old.items() if r["review_action"] == "Check available evidence"
    }
    waiting = {k for k, r in old.items() if r["review_action"] == "Await new evidence"}
    assert {r["record"] for r in decisions[:23]} == original and len(original) == 23
    assert {r["record"] for r in decisions[23:55]} == waiting and len(waiting) == 32
    assert len({r["record"] for r in decisions}) == len(decisions) == 58
    prior = {r["record"]: r for r in read("prior.csv")}
    assert set(prior) == original | waiting
    checked = {r["record"]: r for r in read("challenge.csv")}
    assert len(checked) == 32
    assert sum(int(d["new_checks"]) for d in decisions[:23]) == 99
    for n, d in enumerate(decisions, 1):
        k = d["record"]
        assert int(d["item"]) == n and old[k]["tier"] == d["prior_tier"]
        assert old[k]["paired"] == old[k]["text_on_hand"] == "Yes"
        assert all(d.values()) and d["source"] == old[k]["text_link"]
        assert d["decision"] == (
            "Complete with limitations" if n == 56 else "Audited to available evidence"
        )
        if n > 55:
            assert d["tier"] == "Tier 1" and old[k]["status"] == "Pending"
        else:
            assert old[k]["status"] == "Partial"
            assert len(prior[k]["sha256"]) == 64
            for path in prior[k]["prior_coverage"].split(" | "):
                assert k in (ROOT / "research" / path).read_text()
        for i in range(1, int(d["new_checks"]) + 1):
            assert index[f"av41-{n:02}-{i:02}"]["record"] == k and k in checked
    assert sum(int(d["new_checks"]) for d in decisions) == len(evidence)
    assert all(
        c["id"] in checked[c["record"]]["routed"].split(" | ")
        for c in evidence
        if c["status"] != "compatible"
    )
    assert {r["area"] for r in read("coverage.csv")} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
    assert {r["record"] for r in read("coverage.csv")} == {"PMID:29657999"}
    edges = before("dependencies.csv")
    for row in read("retired.csv"):
        assert row["record"] in original and row["recheck"].split("–")[0] in index
        edges.remove({k: row[k] for k in edges[0]})
    assert len(edges) == 125
    old_flags = {k for k, r in old.items() if r["flagged"] == "Yes"}
    roots = {g for k in old_flags for g in old[k]["flag_roots"].split("|")}
    eligible = {d["record"] for d in decisions if d["eligibility"] == "Eligible"}
    now = {r["record"]: r["decision"] for r in decisions}
    direct = [
        c
        for c in evidence
        if c["record"] in eligible
        and c["stream"] in {"primary", "secondary"}
        and c["status"] == "conflict_as_printed"
    ]
    added = {c["root"] for c in direct} - roots
    assert len(roots) == 589 and len(old_flags) == 245
    assert len(added) == 7 and len({c["record"] for c in direct} - old_flags) == 3
    assert {
        c["root"] for c in direct if now[c["record"]] == "Complete with limitations"
    } == {"cirt56-time", "cirt56-links"}
    assert len({r["url"] for r in read("sources.csv")}) == 13
    if pool:
        for row in read("sources.csv"):
            if row["status"] == "200":
                content = (pool / "objects" / row["sha256"]).read_bytes()
                assert (
                    len(content) == int(row["size"])
                    and hashlib.sha256(content).hexdigest() == row["sha256"]
                )
    months = [19, 30, 6, 12, 15, 22, 3, 9, 20, 6, 27, 3]
    positives = [2, 2, 0, 2, 1, 1, 1]
    assert (
        sum(months) == 172
        and min(months) == 3
        and round(sum(months) / len(months), 1) == 14.3
    )
    assert sum(positives) == 9 and sum(x > 0 for x in positives) == 6
    assert [round(200 / d, 1) for d in (7, 6, 9)] == [28.6, 33.3, 22.2]
    assert round(400 / 26) == 15 and round(400 / 22) == 18
    assert 59 + 114 + 141 + 7 == 321 and 311 - 42 - 73 - 123 == 73
    print(
        Counter(r["decision"] for r in decisions),
        Counter(c["status"] for c in evidence),
    )
    print("Additional active groups", sorted(added))


if __name__ == "__main__":
    verify(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
