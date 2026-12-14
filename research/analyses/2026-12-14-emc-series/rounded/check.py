"""Enumerate whole-cohort Kaplan-Meier event orders. Optional local archived HTML."""

import hashlib
import json
import sys
from fractions import Fraction as F
from itertools import combinations
from math import ceil, comb, floor
from pathlib import Path

H = F(1, 2)
RULES = {
    "nearest ties up": lambda x, y: floor(x + H) == y,
    "nearest ties down": lambda x, y: ceil(x - H) == y,
    "nearest ties even": lambda x, y: round(x) == y,
    "truncate": lambda x, y: floor(x) == y,
    "either tie direction": lambda x, y: abs(x - y) <= H,
}


def schedules(events, early, late):
    hits = {rule: [] for rule in RULES}
    total = 0
    for risks in combinations(range(13, 0, -1), events):
        total += 1
        pct = [F(100)]
        for k in risks:
            pct.append(pct[-1] * (k - 1) / k)
        for j, x in enumerate(pct):
            if abs(x - early) > 1:
                continue
            for i in range(j + 1, len(pct)):
                y = pct[i]
                if abs(y - late) > 1:
                    continue
                for name, ok in RULES.items():
                    if ok(x, early) and ok(y, late):
                        hits[name].append((risks, j, i, x, y))
    assert total == comb(13, events)
    for name, rows in hits.items():
        print(name, len(rows), sorted({(j, i) for _, j, i, _, _ in rows}))
    print(*hits["either tie direction"], sep="\n")
    return hits


def joint_example():
    # Hypothetical tenths of years, never interpreted as observed patient times.
    clear = [15, 25, 35, 40, 210]
    relapse = [11, 12, 13, 14, 37, 42, 60, 80]
    deaths = [45, 70, 90, 139]
    other = [44, 108, 110, 125]
    assert all(a < b for a, b in zip(relapse, sorted(deaths + other), strict=True))
    assert sum(clear) == 5 * 65 and sum(deaths) == 4 * 86
    for events, censors, target in [
        (deaths, clear + other, (8, 7, 6, 2)),
        (relapse, clear, (13, 12, 11, 10, 6, 4, 3, 2)),
    ]:
        assert tuple(sum(x >= t for x in events + censors) for t in events) == target
        v = F(100)
        for t, k in zip(events, target, strict=True):
            v *= F(k - 1, k)
            if t <= 50:
                early = v
            if t <= 100:
                late = v
        print("Illustration", early, late)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        p = Path(sys.argv[1])
        rec = json.loads(Path(__file__).with_name("sources.json").read_text())
        assert hashlib.sha256(p.read_bytes()).hexdigest() == rec["sha256"]
        print("Archived HTML hash verified")
    assert 13 * F(15, 100) < 2  # Independent upper bound from the 10-year EFS alone.
    os_hits = schedules(4, 87, 63)
    efs_hits = schedules(8, 43, 14)
    joint_example()
    assert [len(x) for x in os_hits.values()] == [0, 0, 0, 0, 5]
    assert [len(x) for x in efs_hits.values()] == [25, 25, 25, 28, 25]
    assert {r for r, *_ in os_hits["either tie direction"]} == {
        (8, 7, 6, k) for k in range(1, 6)
    }
    assert all(
        (j, i, x, y) == (1, 3, F(175, 2), F(125, 2))
        for r, j, i, x, y in os_hits["either tie direction"]
    )
    for rows in efs_hits.values():
        assert {(j, i) for _, j, i, _, _ in rows} == {(5, 7), (6, 8)}
        assert {r[i - 1] for r, j, i, x, y in rows} == {2}
    print(
        "EFS: at most one still followed event-free after the last event through year 10"
    )
