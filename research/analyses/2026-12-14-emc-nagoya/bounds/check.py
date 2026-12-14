"""Illustrative compatibility test, not a recovery of study observations."""

import csv
from fractions import Fraction
from itertools import product
from math import comb, erfc, log, sqrt
from pathlib import Path


def likelihood(s, o):
    """Likelihood ratio with a chi-square(1) reference."""
    k = s + o
    g = 2 * sum(
        x * log(34 * x / (n * m))
        for x, n, m in ((s, 6, k), (6 - s, 6, 34 - k), (o, 28, k), (28 - o, 28, 34 - k))
        if x
    )
    return erfc(sqrt(g / 2))


def exact(s, o):
    k = s + o
    weights = [comb(6, j) * comb(28, k - j) for j in range(min(k, 6) + 1)]
    return Fraction(sum(v for v in weights if v <= weights[s]), comb(34, k))


# Nodes only, nodes then lung, pre-op lung, post-op lung without either pre-op mark.
totals = (2, 2, 3, 3)
splits = [
    [(i, j, n - i - j) for i in range(n + 1) for j in range(n - i + 1)] for n in totals
]
margins = {}
for cells in product(*splits):
    solid, other, unclassified = map(tuple, zip(*cells, strict=True))
    if sum(other[:2]) < 2:
        continue
    s, o = sum(solid), sum(other)
    if s > 6 or 28 * s <= 6 * o:
        continue
    if sum(solid[:3]) >= 6:
        continue
    diff = Fraction(solid[3], 6 - sum(solid[:3])) - Fraction(
        other[3], 28 - sum(other[:3])
    )
    lung = Fraction(solid[1] + solid[3], 6 - solid[2]) - Fraction(
        other[1] + other[3], 28 - other[2]
    )
    margins.setdefault((s, o), []).append((solid, other, diff, lung))


def summarize(rows):
    return [
        (min(z), max(z), min(z) < 0 < max(z)) for z in list(zip(*rows, strict=True))[2:]
    ]


records = []
for (s, o), r in sorted(margins.items()):
    (a, b, flip), (c, d, flip2) = summarize(r)
    records.append(
        [
            s,
            o,
            10 - s - o,
            len(r),
            a,
            b,
            flip,
            c,
            d,
            flip2,
            f"{likelihood(s, o):.8f}",
            f"{float(exact(s, o)):.8f}",
        ]
    )
path = Path(__file__).with_name("hypothetical.csv")
columns = [
    "solid_any",
    "mixed_sparse_any",
    "unknown_any",
    "allocations",
    "min_diff_neither_mark",
    "max_diff_neither_mark",
    "both_signs_neither_mark",
    "min_diff_no_lung_mark",
    "max_diff_no_lung_mark",
    "both_signs_no_lung_mark",
    "asymptotic_G_p",
    "two_sided_Fisher_p",
]
assert list(csv.reader(path.open())) == [columns] + [list(map(str, r)) for r in records]
possible = [
    (s, o)
    for s in range(7)
    for o in range(11 - s)
    if s + o and round(likelihood(s, o), 3) == 0.035
]
assert [(s, o) for s, o in possible if s * 28 > o * 6] == [(4, 6)]
r = margins[4, 6]
examples = {((1, 0, 3, 0), (1, 2, 0, 3)), ((1, 0, 0, 3), (1, 2, 3, 0))}
assert examples <= {(s, o) for s, o, _, _ in r}
print("Any spread 4/6 vs 6/28:", len(r), "allocations", summarize(r))
print(
    len(records),
    "margins",
    sum(v[6] for v in records),
    "both signs for neither;",
    sum(v[9] for v in records),
    "both signs for no lung",
)
