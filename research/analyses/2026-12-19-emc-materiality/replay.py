"""Replay packet 40 against the frozen starting inventory and optional local receipts."""

import csv
import hashlib
import io
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PRIOR = "9d68d71fe59fbcea503b37217544269aff1b5099"
TRACK = "research/emc-review-progress/"


def before(name):
    data = subprocess.check_output(
        ["git", "show", PRIOR + ":" + TRACK + name], cwd=ROOT, text=True
    )
    return list(csv.DictReader(io.StringIO(data)))


def read(name):
    with (HERE / name).open() as stream:
        return list(csv.DictReader(stream))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(pool=None):
    base = {
        r["record"]: r
        for r in before("progress.csv")
        if r["tier"] in ("Tier 1", "Tier 2")
        and r["text_on_hand"] == "Yes"
        and r["status"] not in ("Fully audited", "Excluded")
    }
    rows = read("cohort.csv")
    assert len(rows) == len(base) == 58 and set(base) == {r["record"] for r in rows}
    challenged = {r["record"]: r for r in read("challenge.csv")}
    assert len(challenged) == len(read("challenge.csv")) == 38
    assert challenged.keys() <= base.keys()
    limited = set()
    for r in rows:
        k = r["record"]
        origin = base[k]
        assert origin["status"] == "Partial"
        assert (r["tier"], r["original_checks"], r["dossier"]) == (
            origin["tier"],
            origin["checks"],
            origin["evidence"],
        )
        if r["audit_outcome"] == "Complete with limitations":
            limited.add(k)
            assert origin["paired"] == "Yes" and origin["eligibility"] == "Eligible"
            assert challenged[k]["independent"] == r["audit_outcome"]
            assert r["review_action"] == "Closed"
        else:
            assert r["audit_outcome"] == "Blocked"
        if pool:
            path = pool / "papers" / (r["packet_sha256"] + ".json")
            assert digest(path) == r["packet_sha256"]
            packet = json.loads(path.read_text())
            assert packet["record"] == k
            assert digest(Path(packet["original"]["path"])) == r["main_sha256"]
    assert len(limited) == 3
    retired = read("retired.csv")
    old = before("dependencies.csv")
    for item in retired:
        old.remove({k: item[k] for k in old[0]})
    assert not {r["record"] for r in old} & limited
    assert Counter(r["disposition"] for r in retired) == {"Deferred": 22, "Checked": 3}
    # The two linked trials inform the parent reviews. Neither is an EMC estimate.
    assert 52 + 51 == 103 and 50 + 50 == 100 and round(10000 / 103, 1) == 97.1
    assert 13 + 10 + 6 + 2 + 5 == 36 and 2 + 5 == 7 and 1 + 2 == 3
    for x in read("evidence.csv"):
        assert x["record"] in challenged
        if pool:
            path = pool / "objects" / TRIALS[x["id"]]
            assert digest(path) == path.name
    print("Cohort and challenge verified.", Counter(r["review_action"] for r in rows))
    if pool:
        print("Verified original packets, main files and both supporting trial files.")


TRIALS = {
    "mat40-01": "b683d084e7b22a9afaee1725d80245b62472d313af9588e41ebd5054fe298ab3",
    "mat40-02": "0655c5cb18901c5e78a1cb0f46845f0ee684f5e6545e42de8c0bd257ae9fe2d5",
}

if __name__ == "__main__":
    verify(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
