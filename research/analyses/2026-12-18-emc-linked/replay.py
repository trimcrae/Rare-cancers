"""Recheck packet 38 on its own, with optional verified local originals."""

import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / f"{name}.csv").open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def keyed(name, key="record"):
    data = rows(name)
    table = {r[key]: r for r in data}
    assert len(data) == len(table)
    return table


def run(name, *args):
    subprocess.run(
        [sys.executable, "-B", str(ROOT / (name + ".py")), *map(str, args)], check=True
    )


def verify():
    src = keyed("sources")
    dec = keyed("decisions")
    ev = keyed("evidence", "id")
    cov = rows("coverage")
    assert (
        set(src)
        == set(dec)
        == {r["record"] for r in cov}
        == {r["record"] for r in ev.values()}
    )
    assert len(src) == 18 and len(ev) == 219
    assert len(cov) == 6 * len(src)
    assert {r["record"] for r in dec.values() if r["status"] == "Fully audited"} == {
        "PMID:39099398"
    }
    for k, r in src.items():
        local = [a for a in cov if a["record"] == k]
        assert {a["area"] for a in local} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        }
        if dec[k]["status"] == "Fully audited":
            assert all(a["outcome"] in ("Checked", "Not applicable") for a in local)
        else:
            assert dec[k]["next_step"]
        assert int(r["current_checks"]) == sum(a["record"] == k for a in ev.values())
        assert all(a["assessment"] and a["locator"] for a in local)
    checks = rows("challenge")
    seen = {(r["record"], r["id"]) for r in checks}
    assert len(checks) == len(seen) == 159
    assert all(r["reading"] and r["resolution"] for r in checks)
    assert all(
        (r["record"], i) in seen for i, r in ev.items() if r["status"] != "compatible"
    )
    assert ("PMID:39099398", "") in seen
    assert [r for r in ev.values() if r["status"] != "compatible"] == rows(
        "comparisons"
    )
    direct = [
        a
        for a in ev.values()
        if a["stream"] in ("primary", "secondary")
        and a["status"] == "conflict_as_printed"
    ]
    assert len(direct) == 5 and {a["root"] for a in direct} == {
        "brown-curves",
        "brown-chemo",
    }
    assert (
        len({a["root"] for a in ev.values() if a["status"] == "publicly_corrected"})
        == 2
    )
    assert (
        sum(
            a["stream"] == "mixed_context" and a["status"] == "conflict_as_printed"
            for a in ev.values()
        )
        == 8
    )
    entry = keyed("entry")
    assert set(keyed("access")) == set(src) | set(entry)
    assert len(entry) == 351 and len(set(entry) & set(src)) == 16
    with_text = {k for k, r in entry.items() if r["text_on_hand"] == "Yes"}
    assert len(with_text) == 58 and all(
        entry[k]["prior"] == "Partial" for k in with_text
    )
    assert len({r["url"] for r in rows("routes")}) == 674
    assert sum(bool(int(r["pdf"]) + int(r["xml"])) for r in entry.values()) == 52
    assert {k for k, r in keyed("gaps").items() if r["text_on_hand"] == "Yes"} == (
        with_text - {"PMID:39099398"}
    ) | {"W2395271253"}
    assert (
        dec["PMID:30384013"]["prior_tier"] == "Tier 3"
        and dec["PMID:30384013"]["tier"] == "Tier 1"
    )
    runlog = rows("run")[0]
    assert int(runlog["tasks"]) == sum(r["routed"] == "Yes" for r in checks)
    assert len(entry) - int(runlog["net_priority"]) + int(runlog["moved_in"]) == int(
        runlog["priority_backlog_after"]
    )
    assert (
        sum(map(int, runlog["rolling_five"].split())) / 5
        == float(runlog["rolling_mean"])
        == 7.4
    )
    # Test and reject one proposed denominator convention using every grade x time.
    matched = []
    for n, levels in [
        (41, [97.6, 97.6, 90.2]),
        (71, [92.5, 73.2, 63.4]),
        (35, [62.9, 57.1, 54.3]),
    ]:
        matched.append(
            [[j for j in range(n + 1) if abs(100 * j / n - y) < 0.05] for y in levels]
        )
    assert matched == [[[40], [40], [37]], [[], [52], [45]], [[22], [20], [19]]]
    for name in ("ortho", "versions", "guidance", "busan"):
        run("rechecks/" + name)
    run("curves")
    if len(sys.argv) > 1:
        x = Path(sys.argv[1])
        for r in src.values():
            file = (
                x / "linked/guidelines.json"
                if r["n"] == "98"
                else x / "originals" / (r["n"] + ".pdf")
            )
            assert hashlib.sha256(file.read_bytes()).hexdigest() == r["sha256"], r[
                "record"
            ]
        routed = {
            (r["record"], r.get("id", ""))
            for r in map(json.loads, (x / "finish.jsonl").read_text().splitlines())
        }
        assert routed == {
            (r["record"], r["id"]) for r in checks if r["routed"] == "Yes"
        }
        run("curves", x / "originals/12.pdf")
        run("rechecks/review38", x / "originals/100.pdf")
    print(
        "Verified",
        len(src),
        "reports,",
        len(ev),
        "checks,",
        len(checks),
        "challenges.",
        Counter(a["status"] for a in dec.values()),
    )


if __name__ == "__main__":
    verify()
