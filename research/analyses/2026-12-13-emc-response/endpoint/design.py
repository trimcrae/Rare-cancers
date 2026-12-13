"""Exact operating characteristics of deterministic two-stage binary futility rules.

For every maximum sample size up to 22, search every nonempty first stage,
inclusive continuation threshold and final threshold. Count probability mass
as integers with common denominator q**n for p=a/q. No simulation.
"""

import argparse
import csv
import io
from fractions import Fraction as F
from functools import lru_cache
from math import comb
from pathlib import Path


@lru_cache(None)
def masses(n, a, q):
    return tuple(comb(n, k) * a**k * (q - a) ** (n - k) for k in range(n + 1))


@lru_cache(None)
def tail(n, k, a, q):
    return sum(masses(n, a, q)[max(0, k) :])


def positive(n1, n, need, total, a, q):
    # First-stage successes fix how many are still needed among n-n1.
    numer = sum(
        masses(n1, a, q)[i] * tail(n - n1, total - i, a, q) for i in range(need, n1 + 1)
    )
    return F(numer, q**n)


def oc(n1, n, need, total, null=(1, 2), alt=(4, 5)):
    alpha = positive(n1, n, need, total, *null)
    power = positive(n1, n, need, total, *alt)
    en = n1 + (n - n1) * F(tail(n1, need, *null), null[1] ** n1)
    return alpha, power, en


def search(limit=22, null=(1, 2), alt=(4, 5)):
    count = 0
    solutions = []
    for n in range(2, limit + 1):
        for n1 in range(1, n):
            for need in range(n1 + 1):  # zero includes the no-futility case
                for total in range(1, n + 1):
                    count += 1
                    alpha, power, en = oc(n1, n, need, total, null, alt)
                    if alpha <= F(1, 20) and power >= F(9, 10):
                        solutions.append((n, en, n1, need, total))
    return count, sorted(solutions)


def main(write=False):
    count, solutions = search()
    print(count, "rules tested,", len(solutions), "feasible:", solutions)
    assert len(solutions) == 1
    n, _, n1, need, total = solutions[0]
    assert (n1, n, need, total) == (20, 22, 14, 15)
    assert oc(20, 22, 13, 15)[:2] == oc(0, 22, 0, 15)[:2]
    # The only newly excluded passing path is exactly 13 then 2.
    for i, (a, q) in enumerate([(1, 2), (4, 5)]):
        loss = F(masses(20, a, q)[13] * a**2, q**22)
        assert oc(20, 22, 13, 15)[i] - oc(20, 22, 14, 15)[i] == loss
    buf = io.StringIO()
    rows = csv.writer(buf, lineterminator="\n")
    rows.writerow(
        [
            "scenario",
            "n1",
            "total_n",
            "need_first",
            "need_final",
            "alpha",
            "power",
            "mean_n_null",
            "alpha_exact",
            "power_exact",
        ]
    )
    for name, rule in [
        ("written", (20, 22, 13, 15)),
        ("reconstructed", (20, 22, 14, 15)),
        ("fixed22", (0, 22, 0, 15)),
        ("fixed23", (0, 23, 0, 16)),
    ]:
        stats = oc(*rule)
        rows.writerow([name, *rule, *(f"{float(s):.9f}" for s in stats), *stats[:2]])
    verify("design", buf, write)
    # v8 pp.63–65. Use all six named cohorts, even the subsequently changed
    # first cohort. Only cohorts 2–6 retain these Simon rules in the later file.
    data = [
        ("CCh_DCh_v8_only", 30, 70, 10, 24, 5, 15),
        ("EMC", 50, 80, 20, 22, 13, 15),
        ("VS", 30, 60, 18, 23, 8, 11),
        ("SFT", 35, 65, 14, 24, 6, 13),
        ("ASPS", 40, 75, 12, 18, 7, 11),
        ("CCS", 25, 55, 13, 23, 4, 10),
    ]
    buf = io.StringIO()
    rows = csv.writer(buf, lineterminator="\n")
    rows.writerow(
        [
            "v8",
            "null_pct",
            "alt_pct",
            "written_first_n",
            "written_n",
            "need_first",
            "need_total",
            "written_alpha",
            "written_power",
            "minimax_first_n",
            "minimax_n",
            "minimax_need_first",
            "minimax_need_total",
            "minimax_alpha",
            "minimax_power",
        ]
    )
    for name, p0, p1, m, n, first, final in data:
        rates = ((p0, 100), (p1, 100))
        alpha, power, _ = oc(m, n, first, final, *rates)
        _, feasible = search(n, *rates)
        size, _, mstar, astar, bstar = feasible[0]
        a1, pwr1, _ = oc(mstar, size, astar, bstar, *rates)
        if name in ("VS", "SFT", "ASPS", "CCS"):
            assert (m, n, first, final) == (mstar, size, astar, bstar)
        rows.writerow(
            [
                name,
                p0,
                p1,
                m,
                n,
                first,
                final,
                f"{float(alpha):.9f}",
                f"{float(power):.9f}",
                mstar,
                size,
                astar,
                bstar,
                f"{float(a1):.9f}",
                f"{float(pwr1):.9f}",
            ]
        )
    verify("cohorts", buf, write)


def verify(stem, buf, write):
    path = Path(__file__).with_name(stem + ".csv")
    if write:
        path.write_text(buf.getvalue())
    elif path.read_text() != buf.getvalue():
        raise ValueError("Design results changed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    main(parser.parse_args().write)
