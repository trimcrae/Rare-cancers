"""Standalone Python 3 checks for the companion data. Run with assertions enabled."""

import csv
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / (name + ".csv")).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def km(n, seq):
    p = Fraction(1)
    for x in seq:
        if x == "E":
            p *= Fraction(n - 1, n)
        n -= 1
    return p


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O.")
    rows = read("bounds")
    for x in rows:
        n, s = int(x["pool"]), int(x["known_successes"])
        counts = [
            (i, i + j) for i in range(21) for j in range(3) if 0 <= s - i - j <= n - 22
        ]
        pair = tuple(map(min, zip(*counts)))
        assert pair in counts and pair == (int(x["min20"]), int(x["min22"]))
        assert all(i >= 13 and j >= 15 for i, j in counts) == (
            x["always_clears"] == "Yes"
        )
    assert len(rows) == 7
    alpha = sum(
        comb(20, i) * comb(2, j) for i in range(13, 21) for j in range(3) if i + j >= 15
    )
    assert alpha == sum(comb(22, i) for i in range(15, 23)) == 280600
    fits = [x for x in product("CE", repeat=7) if round(100 * km(23, x)) == 77]
    assert (
        len(fits) == 13
        and all(x.count("E") == 5 for x in fits)
        and sum(x[-1] == "C" for x in fits) == 2
    )
    assert km(23, "CEEEEEC") == Fraction(17, 22)
    surgery = [km(11, x) for x in product("EC", repeat=6) if x.count("C") >= 2]
    assert len(surgery) == 57 and min(surgery) == Fraction(5, 9)
    print(
        f"Six-month tests passed. Written null probability {alpha / 2**22:.4%}. Compatible event orders {len(fits)}/128."
    )
    top = read("reach")
    affected = {
        x["record"]
        for x in top
        if x["major"] == "Yes" and x["eligibility"] == "Eligible"
    }
    c = read("catalogue")
    assert len({x["finding"] for x in c}) == len(c) == 111
    assert {
        k for x in c for k in x["affected_records"].split(" | ")
    } == affected and len(affected) == 85
    assert Counter(x["evidence"] for x in c) == {
        "Conditional": 26,
        "Printed conflict": 81,
        "Both": 4,
    }
    assert sum(int(x["full_audits"]) > 0 for x in c) == 77
    surv = read("survival")
    assert len({x["record"] for x in surv}) == 23 and Counter(
        x["form"] for x in surv
    ) == {"Point": 14, "Lower bound": 9}
    assert (
        len(top) == 792
        and sum(x["coverage"] == "Fully audited" for x in top) == 405
        and len(read("links")) == 3773
    )
    assert len(read("support")) == 562 and len(read("series")) == 39
    assert {x["record"] for x in top if 0 < int(x["dec18_rank"] or 0) <= 100} == {
        x["record"] for x in top if 0 < int(x["priority_rank"] or 0) <= 100
    }
    print(
        "111 findings, 85 affected records, 23 later survival passages and rank sensitivity verified."
    )


if __name__ == "__main__":
    main()
