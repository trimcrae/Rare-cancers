"""Audit published comparisons. Run with plain Python 3.10+ without -O."""

import csv
from fractions import Fraction
from itertools import product
from math import comb, erfc, log, sqrt
from pathlib import Path
from statistics import NormalDist
from subprocess import run
from sys import executable

HERE = Path(__file__).resolve().parent


def rows(fname):
    with (HERE / fname).open() as f:
        return list(csv.DictReader(f))


def bounds(s):
    if s.startswith("<"):
        return 0.0, float(s[1:])
    half = 0.5 * 10 ** (-len(s.partition(".")[2]))
    return float(s) - half, float(s) + half


def overlap(a, b):
    return max(a[0], b[0]) <= min(a[1], b[1])


def interval_checks():
    # Wald diagnostics are conditional on a conventional symmetric log interval.
    # Treat rounding of all fields independently to make incompatibility harder.
    z = NormalDist().inv_cdf(0.975)
    errors = []
    centered = []
    p_errors = []
    data = rows("estimates.csv")
    assert len(data) == 27
    for r in data:
        key = r["year"], r["model"], r["variable"]
        h, l, u, p = (bounds(r[k]) for k in ("hr", "lower", "upper", "p"))
        assert 0 < l[0] < l[1] < u[0]
        center = sqrt(l[0] * u[0]), sqrt(l[1] * u[1])
        if not overlap(h, (l[0], u[1])):
            errors.append(key)
        if not overlap(h, center):
            centered.append(key)
        # Ratio of linear functions of (log L,log U) with positive denominator.
        # Signed extrema occur at corners. Include the possible null.
        test = [z * (log(a) + log(b)) / (log(b) - log(a)) for a, b in product(l, u)]
        if min(test) <= 0 <= max(test):
            test.append(0.0)
        pv = [erfc(abs(t) / sqrt(2)) for t in test]
        if not overlap(p, (min(pv), max(pv))):
            p_errors.append(key)
        if key in p_errors + centered or key == ("2017", "single", "Number"):
            print(key, "center", center, "P range", min(pv), max(pv))
    print(
        "outside interval", errors, "log center misses", centered, "p misses", p_errors
    )
    assert errors == [("2026", "single", "DFI Month")]
    assert centered == errors
    assert p_errors == [("2021", "adjusted", "Size mm")]
    print(
        "12 months under constant log slope:",
        [round(x**12, 5) for x in (0.7989, 0.9626, 0.9955)],
    )


def p_values(a, b, c, d):
    # Table rows (complete, incomplete), columns (yes, no).
    n = a + b + c + d
    r = a + b
    k = a + c
    det = abs(a * d - b * c)

    def pearson(correction):
        stat = n * max(0, det - correction) ** 2 / (r * (n - r) * k * (n - k))
        return erfc(sqrt(stat / 2))

    def mass(i):
        return comb(k, i) * comb(n - k, r - i)

    weights = [mass(i) for i in range(max(0, r + k - n), min(r, k) + 1)]
    fisher = sum(w for w in weights if w <= mass(a)) / sum(weights)
    return fisher, pearson(0), pearson(n / 2)


def exposure():
    mismatches = []
    matches = [0] * 3
    for row in rows("prior.csv"):
        a, b, c, d = (
            int(row[k])
            for k in (
                "complete_first",
                "complete_second",
                "incomplete_first",
                "incomplete_second",
            )
        )
        assert a + b == 27 and c + d == 25
        totals = int(row["all_first"]), int(row["all_second"])
        if (a + c, b + d) != totals:
            mismatches.append((row["variable"], a + c, totals[0]))
        pv = p_values(a, b, c, d)
        print(
            row["variable"],
            row["p"],
            "Fisher, Pearson, Yates",
            *[round(p, 6) for p in pv],
        )
        for i, p in enumerate(pv):
            # Treat '1' as unity to three places, like the other entries.
            matches[i] += int(round(p, 3) == float(row["p"]))
    print("3-place matches", matches)
    assert mismatches == [("Chemotherapy before initial RFA", 32, 18)]
    assert matches == [6, 0, 3]
    options = [p_values(k, 27 - k, 18 - k, 7 + k) for k in range(19)]
    assert all(round(p, 3) != 0.781 for row in options for p in row)
    print(
        "closest for n=18",
        min(
            (abs(p - 0.781), p, i, j)
            for i, o in enumerate(options)
            for j, p in enumerate(o)
        ),
    )


def local():
    assert 28 + 235 == 263 and 266 - 263 == 3 and 10 + 20 == 30
    print("Printed split Fisher, Pearson, Yates", p_values(10, 18, 20, 215))
    known = []
    for i in range(4):
        a, b = 28 + i, 238 - i
        known.append((a, b, 10 / a, 20 / b, 10 / a / (20 / b)))
        print(
            "3 added non-events split",
            i,
            3 - i,
            known[-1],
            p_values(10, a - 10, 20, b - 20),
        )

    # Stress test. Assign all additional large nodules no progression and
    # all additional small nodules progression, minimizing the difference.
    # No imputation, equal follow-up or independence assumption is justified.
    def worst(m):
        return min(
            (Fraction(10, a + j) - Fraction(20 + m - j, b + m - j), a, j, m - j)
            for a, b, *_ in known
            for j in range(m + 1)
        )

    assert worst(51)[0] > 0 >= worst(52)[0]
    print(
        "smallest number of unknown outcomes allowing tie/reversal",
        next(i for i in range(100) if worst(i)[0] <= 0),
    )
    for n in (324, 342):
        print(
            "total, observed fraction, sensitivity interval, worst difference and allocation",
            n,
            266 / n,
            (30 / n, (30 + n - 266) / n),
            worst(n - 266),
        )


if __name__ == "__main__":
    interval_checks()
    exposure()
    local()
    run([executable, "-B", "alternatives.py"], cwd=HERE / "alternate", check=True)
    for folder in sorted(HERE.iterdir()):
        if (folder / "check.py").exists():
            print(folder.name, flush=True)
            run([executable, "-B", "check.py"], cwd=folder, check=True)
