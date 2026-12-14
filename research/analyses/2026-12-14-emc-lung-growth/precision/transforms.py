"""Check common two-sided pointwise Greenwood intervals even without a plot."""

import csv
from math import asin, ceil, e, log, sqrt
from pathlib import Path
from statistics import NormalDist

z = NormalDist().inv_cdf(0.975)
with (Path(__file__).parent / "printed.csv").open() as f:
    r = next(csv.DictReader(f))
p, l, u = (int(r[k]) / 100 for k in ("estimate", "low", "high"))
assert r["endpoint"] == "PFS6_central"
for delta in (0.005, 0.01):
    a, b = p - delta, p + delta
    assert a > 1 / e and b < 0.5 and 0 < l - delta < u + delta < 1
    v = a * (1 - a)
    # For each monotone scale use a conservative lower bound on |g'(S)|
    # throughout [a,b]. The function -S log(S) decreases above 1/e.
    methods = {
        "linear": (lambda x: x, 1),
        "log": (log, 1 / b),
        "logit": (lambda x: log(x / (1 - x)), 4),
        "log-log": (lambda x: log(-log(x)), 1 / (-a * log(a))),
        "arcsine": (lambda x: asin(sqrt(x)), 1),
    }
    for name, (g, d) in methods.items():
        h = abs(g(u + delta) - g(l - delta)) / 2
        required = ceil((z * d / h) ** 2 * v)
        print(name, "±", delta * 100, "points, lower bound on N", required)
        assert required > 68
