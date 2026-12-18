"""Huang, Modern Pathology 100161. Recompute from printed cells only."""

from itertools import product
from math import comb, erfc, log, prod, sqrt


def fisher(rows):
    # Two-sided probability-ordering conditional on both margins.
    cols = tuple(map(sum, zip(*rows)))

    def weights(rem, totals, wt):
        if len(totals) == 1:
            yield wt
            return
        n = totals[0]
        for v in product(*(range(min(c, n) + 1) for c in rem[1:])):
            x = (n - sum(v),) + v
            if 0 <= x[0] <= rem[0]:
                yield from weights(
                    tuple(a - b for a, b in zip(rem, x)),
                    totals[1:],
                    wt * prod(map(comb, rem, x)),
                )

    obs = 1
    rem = cols
    for row in rows:
        obs *= prod(map(comb, rem, row))
        rem = tuple(a - b for a, b in zip(rem, row))
    ws = list(weights(cols, list(map(sum, rows)), 1))
    assert obs in ws and not any(rem)
    return sum(w for w in ws if w <= obs) / sum(ws)


for name, rows in [
    ("age", [(36, 5, 1), (10, 4, 2)]),
    ("sex", [(14, 3, 0), (32, 6, 3)]),
    ("site", [(8, 0, 2), (4, 0, 0), (34, 9, 1)]),
    ("size", [(13, 1, 2), (18, 1, 0), (12, 7, 1)]),
    ("pattern", [(35, 6, 2), (6, 2, 1), (2, 0, 0), (3, 1, 0)]),
    ("nuclear", [(26, 4, 2), (17, 4, 1), (3, 1, 0)]),
    ("mitoses", [(39, 8, 3), (3, 0, 0), (4, 1, 0)]),
    ("pan-Trk", [(25, 4, 2), (12, 4, 1)]),
    ("local", [(30, 6, 2), (12, 2, 1)]),
    ("spread", [(8, 1, 0), (8, 3, 1), (26, 4, 2)]),
    ("status", [(25, 4, 1), (12, 0, 1), (5, 4, 1)]),
    ("death alone", [(37, 4, 2), (5, 4, 1)]),
    ("large alone TAF vs all", [(7, 13), (2, 33)]),
    ("rhabdoid large vs rest", [(3, 17), (1, 34)]),
    ("rhabdoid 3 sizes", [(1, 0, 3), (15, 19, 17)]),
]:
    print(name, tuple(map(sum, zip(*rows))), round(fisher(rows), 6))
for h, l, u in [
    (5.53, 0.73, 42.07),
    (30.6, 2.93, 319.52),
    (11.74, 0.37, 376.8),
    (0.21, 0.02, 2.61),
    (8.14, 1.20, 55.13),
    (0.42, 0.04, 4.61),
]:
    se = log(u / h) / 1.96
    print(h, "implied lower and Wald p", h * h / u, erfc(abs(log(h) / se) / sqrt(2)))
print("rhabdoid largest three mean", sum([10.5, 16, 18]) / 3)
print("IHC", [100 * x / y for x, y in [(17, 48), (10, 19), (12, 22)]])
