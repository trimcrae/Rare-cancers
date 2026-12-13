"""GEIS-52 Simon illustration, exact integer comparisons, standard library only."""

from fractions import Fraction
from functools import lru_cache
from math import comb

# Full CTIS contract_12 PDF pp.106–107. Only sections naming a Simon design.
# Cohort, P0 and P1 percentages, initial N, continuation minimum, total N, final minimum.
DESIGNS = (
    ("EMC", 50, 80, 20, 13, 22, 15),
    ("VS", 30, 60, 18, 8, 23, 11),
    ("SFT", 35, 65, 14, 6, 24, 13),
    ("ASPS", 40, 75, 12, 7, 18, 11),
    ("CCS", 25, 55, 13, 4, 23, 10),
)


@lru_cache(None)
def mass(p, n, i):
    return comb(n, i) * p**i * (100 - p) ** (n - i)


@lru_cache(None)
def upper(p, n, k):
    return sum(mass(p, n, i) for i in range(max(0, k), n + 1))


def positive(p, m, a, n, b):
    return sum(
        mass(p, m, i) * upper(p, n - m, b - i) for i in range(a, m + 1)
    )


def minimax(p0, p1, max_n):
    for n in range(2, max_n + 1):
        denom = 100**n
        eligible = []
        for m in range(1, n):
            for a in range(1, m + 1):
                for b in range(a, n + 1):
                    design = (m, a, n, b)
                    if positive(p0, *design) * 20 > denom:
                        continue
                    if positive(p1, *design) * 10 < 9 * denom:
                        continue
                    en0 = m + (n - m) * Fraction(upper(p0, m, a), 100**m)
                    eligible.append((en0, design))
        if eligible:
            return len(eligible), min(eligible)[1]
    raise ValueError("No eligible rule")


def report(label, p0, p1, design):
    scaled = 100 ** design[2]
    alpha, power = (positive(p, *design) / scaled for p in (p0, p1))
    print(label, design, f"alpha={alpha:.9f} power={power:.9f}")


if __name__ == "__main__":
    for name, p0, p1, m, a, n, b in DESIGNS:
        count, best = minimax(p0, p1, n)
        report(name + " written", p0, p1, (m, a, n, b))
        report(name + f" minimax ({count} feasible at N={n})", p0, p1, best)
        if name == "EMC":
            assert count == 1 and best == (20, 14, 22, 15)
        else:
            assert best == (m, a, n, b)
    for a in (13, 14):
        report("Alternative final threshold", 50, 80, (20, a, 22, 16))
    # a=0 removes the interim gate.
    report("Fixed 23", 50, 80, (20, 0, 23, 16))
