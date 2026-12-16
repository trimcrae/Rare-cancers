"""Synthetic logical counterexamples, never use as clinical data."""

import hashlib
import json
import re
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import erfc, exp, log, sqrt
from pathlib import Path
from statistics import median


def possible_risk_sets():
    # With 23 starters, a third death would leave at most 20/23 alive.
    # A single death at risk 10 rounds to 90% but has a wider linear CI.
    assert F(20, 23) < F(895, 1000)
    ans = set()
    for k in [1, 2]:
        for ns in combinations(range(23, 1, -1), k):
            prob = F(1)
            g = F(0)
            for n in ns:
                prob *= F(n - 1, n)
                g += F(1, n * (n - 1))
            lower = prob * (1 - 1.96 * sqrt(g))
            if F(895, 1000) <= prob < F(905, 1000) and 0.765 <= lower < 0.775:
                ans.add(ns)
    assert ans == {(23, 17), (22, 18), (21, 19), (21, 18), (20, 19)}
    assert min(22 - n2 for _, n2 in ans) == 3
    return sorted(ans)


# The next rows are artificial choices of exit times in months. A plus
# sign means an event. A minus sign means last follow-up without that event.
# Align entries within each group to enforce PFS exit <= OS exit.
PFS_A = [-1.8, 4, 6.3, 7, 15, 16.5]
PFS_B = [-5.5, 2, 3.7, 3.8, 5.3, 7.3, 8, -9, 10.9, 13.2, 17, 18, 19, 20, 21, -26, -27]
OS_A = [-8, 13, -14, 16, -17, 28]
OS_B = [
    -8.5,
    -9,
    10,
    11,
    -15,
    -17.5,
    -18,
    -18,
    -18,
    -28.1,
    -28.2,
    -28.3,
    -28.4,
    -28.5,
    -28.6,
    -28.7,
    -29,
]
# Alternate three-death scenario. Same six and seventeen, different exit order.
ALT_A = [-8, 10, -13, -14, -17, 28]
ALT_B = [
    -8.5,
    -9,
    11,
    -15,
    -16,
    -17.5,
    -18,
    -18,
    -18,
    -19,
    -28.1,
    -28.2,
    -28.3,
    -28.4,
    -28.5,
    -28.6,
    -29,
]


def km(y, t):
    risk = len(y)
    s = F(1)
    g = F(0)
    mid = None
    bytime = s
    gtime = g
    # Events before censoring at tied exits
    for m in sorted(y, key=lambda x: (abs(x), x < 0)):
        if m > 0:
            s *= F(risk - 1, risk)
            if risk > 1:
                g += F(1, risk * (risk - 1))
            if mid is None and s <= F(1, 2):
                mid = m
        risk -= 1
        if abs(m) <= t:
            bytime = s
            gtime = g
    return float(bytime), mid, float(bytime) * sqrt(gtime)


def lr(a, b):
    # No tied event times. Each event contributes one Bernoulli variance.
    o = e = v = 0
    for t in sorted(x for x in a + b if x > 0):
        assert sum(abs(x) == t for x in a + b) == 1
        p = F(sum(abs(x) >= t for x in a), sum(abs(x) >= t for x in a + b))
        o += int(t in a)
        e += p
        v += p * (1 - p)
    return erfc(abs(o - e) / sqrt(2 * v))


def reverse_followup(y):
    return km([-x for x in y], 0)[1]


def compatible_paths():
    # Dimensionless event order. The first seven leave follow-up by month six.
    for order in product((-1, 1), repeat=7):
        path = [i * x for i, x in enumerate(order, 1)] + [-9] * 16
        if round(100 * km(path, 8)[0]) == 77:
            yield path


def ci_challenge():
    paths = list(compatible_paths())
    assert len(paths) == 13
    assert all(sum(x > 0 for x in path) == 5 for path in paths)
    low = []
    for path in paths:
        for t in path:
            if t > 0:
                s, _, se = km(path, t)
                low.append(
                    (s - 1.96 * se, exp(log(s) * exp(-1.96 * se / (s * log(s)))))
                )
    mins = [min(u) for u in zip(*low, strict=True)]
    assert all(x > 0.50 for x in mins)
    print("Smallest lower limits by month six", mins)


def groups():
    # The last two cases instead exclude a treatment-naive enrollee.
    for ids in [{2, 3, 4, 5}, {14, 15, 16, 17}, {2, 3, 4, 5, 6}, {13, 14, 15, 16, 17}]:
        for a, b, t in [(PFS_A, PFS_B, 6), (OS_A, OS_B, 12)]:
            naive = [x for i, x in enumerate(b, 1) if i not in ids]
            prior = a + [x for i, x in enumerate(b, 1) if i in ids]
            yield ids, t, naive, prior


def audit():
    ci_challenge()
    print(
        "Risk sets before first and second deaths, conditional:", possible_risk_sets()
    )
    y = PFS_A + PFS_B
    assert sum(abs(t) > 6 for t in y) == 16
    assert km(y, 6)[:2] == (17 / 22, 13.2)
    assert km(PFS_A, 6)[1] == 7
    assert km(PFS_B, 6)[1] == 13.2
    assert round(lr(PFS_A, PFS_B), 2) == 0.11
    print("Synthetic PFS p", lr(PFS_A, PFS_B))
    for a, b in [(OS_A, OS_B), (ALT_A, ALT_B)]:
        z = a + b
        assert len(a) == 6 and len(b) == 17
        assert all(abs(p) <= abs(o) for p, o in zip(y, z, strict=True))
        follow = list(map(abs, z))
        assert (min(follow), median(follow), max(follow)) == (8, 18, 29)
        assert reverse_followup(z) == 18
        os, med, se = km(z, 12)
        assert med is None and km(a, 12)[1] == 28 and km(b, 12)[1] is None
        assert (
            os,
            round(100 * (os - 1.96 * se)),
            min(100, round(100 * (os + 1.96 * se))),
        ) == (0.9, 77, 100)
        assert round(lr(a, b), 3) == 0.038
        print("Synthetic deaths", sum(x > 0 for x in z), "p", lr(a, b))
    for ids, t, naive, prior in groups():
        assert len(naive) == 17 - len(ids) and len(prior) == 6 + len(ids)
        rates = km(naive, t)[0], km(prior, t)[0]
        if 2 in ids:
            assert rates[0] > rates[1]
        else:
            assert rates[0] < rates[1]
        if len(ids) == 4:
            if 2 in ids:
                assert rates == ((1.0, 4 / 9) if t == 6 else (1.0, 3 / 4))
            else:
                assert rates == ((9 / 13, 8 / 9) if t == 6 else (9 / 11, 1.0))
        print("Other prior slots", sorted(ids), "month", t, rates)


def verify(raw):
    import warnings

    import pymupdf
    from scipy import __version__
    from scipy.stats import CensoredData, ecdf, logrank

    def c(y):
        return CensoredData(
            uncensored=[x for x in y if x > 0], right=[-x for x in y if x < 0]
        )

    for a, b, t in [(PFS_A, PFS_B, 6), (OS_A, OS_B, 12), (ALT_A, ALT_B, 12)]:
        assert abs(logrank(c(a), c(b)).pvalue - lr(a, b)) < 1e-12
        for y in [a, b, a + b]:
            sf = ecdf(c(y)).sf
            assert abs(sf.evaluate(t) - km(y, t)[0]) < 1e-12
            median_candidates = sf.quantiles[sf.probabilities <= 0.50000000001]
            assert (median_candidates[0] if len(median_candidates) else None) == km(
                y, t
            )[1]
    for _, t, naive, prior in groups():
        for y in [naive, prior]:
            assert abs(ecdf(c(y)).sf.evaluate(t) - km(y, t)[0]) < 1e-12
    for path in compatible_paths():
        sf = ecdf(c(path)).sf
        for method in ("linear", "log-log"):
            # Before the first event log-log limits are undefined at S=1.
            with warnings.catch_warnings():
                warnings.filterwarnings(
                    "ignore",
                    message="The confidence interval is undefined at some observations.*",
                    category=RuntimeWarning,
                )
                ci = sf.confidence_interval(method=method)
            assert all(ci.low.evaluate(t) > 0.5 for t in path if t > 0)
    print("SciPy", __version__, "checks passed")
    for k, m in json.loads(Path("sources.json").read_text()).items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"]
    abstract = json.loads((raw / "source").read_bytes())["message"]["abstract"]
    text = " ".join(re.sub(r"<[^>]+>", "", abstract).split())
    for bit in [
        "Twenty-four pts",
        "Thirteen (54%) pts were treatment naïve",
        "18 mos (8-29)",
        "77% with 16/23",
        "13.2 mos (95%CI 5.7-20.7)",
        "90% ( 95%CI 77-100)",
        "(6/23) previously treated with antiangiogenic",
        "7mos vs 13 mos, p = 0.11",
        "28 mos vs NR, p = 0.038",
        "upfront lines",
    ]:
        assert bit in text, bit
    with pymupdf.open(raw / "contract_8.pdf") as d:
        for page, bit in [
            (62, "last date a subject was known to be alive"),
            (65, "estimations for PFS"),
            (66, "occur at last tumor assessment"),
        ]:
            assert bit in " ".join(d[page - 1].get_text().split()), bit


if __name__ == "__main__":
    audit()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
