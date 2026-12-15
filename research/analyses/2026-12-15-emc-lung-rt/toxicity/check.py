"""A conditional numerical audit of the Singh review's toxicity plot."""

import csv
from math import erfc, exp, gamma, isclose, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT.parent / "us" / "table.csv").open() as f:
    rows = list(csv.DictReader(f))
counts = {
    r["author"]: int(r["table_SBRT_people"]) for r in rows if r["table_SBRT_people"]
}
display = {r["author"]: float(r["Fig3_G3to5"]) for r in rows}
# Right endpoints in the source figure, visually transcribed, as proportions.
uppers = {
    "Navarria": 0.01,
    "Frakulli": 0.01,
    "Gutkin": 0.02,
    "Lindsay": 0.06,
    "Baumann": 0.01,
    "Asha": 0.06,
    "Lebow": 0.01,
    "Dhakal": 0.02,
    "Mehta": 0.02,
    "Farooqi": 0.01,
    "Lee": 0.08,
    "Gutkin 2022 label": 0.01,
    "Soyfer": 0.13,
    "Singh": 0.01,
}
extra = "Gutkin 2022 label"
N = 533
Z = 1.96
assert set(uppers) == set(display) == set(counts) | {extra}
assert sum(counts.values()) == 512 and len(counts) == 13
assert max(display.values()) + 0.005 < 0.05


def chi2_tail(q, df):
    # Upper regularized incomplete gamma at integer/half-integer df/2.
    x = q / 2
    s = 0.5 if df % 2 else 1.0
    tail = erfc(sqrt(x)) if df % 2 else exp(-x)
    while s < df / 2:
        tail += x**s * exp(-x) / gamma(s + 1)
        s += 1
    return tail


def pool(ns, ps):
    assert ns.keys() == ps.keys() and all(0 < p < 1 for p in ps.values())
    var = {k: p * (1 - p) / ns[k] for k, p in ps.items()}

    def weighted(tau2):
        w = {k: 1 / (v + tau2) for k, v in var.items()}
        total = sum(w.values())
        mu = sum(w[k] * ps[k] for k in w) / total
        return mu, w, total

    fixed, w, total = weighted(0)
    q = sum(w[k] * (ps[k] - fixed) ** 2 for k in w)
    df = len(ns) - 1
    tau2 = max(0, (q - df) / (total - sum(v**2 for v in w.values()) / total))
    mu, w, total = weighted(tau2)
    return mu, mu + Z / sqrt(total), q, chi2_tail(q, df), tau2, w


def run(ns, values, zero):
    ps = {k: values[k] or zero for k in ns}
    if zero == "half":
        ps = {k: (0.5 / (ns[k] + 1) if v == "half" else v) for k, v in ps.items()}
    mu, u, q, p, tau2, w = pool(ns, ps)
    share = sum(v for k, v in w.items() if values[k] == 0) / sum(w.values())
    assert tau2 == 0 and 0 < mu < 1 and 0 < u < 1
    return mu, u, q, p, share


# One family of hypothetical rates. Fractions need not be integer case rates.
# 21 is the arithmetic gap, not an extracted denominator.
trial = {**counts, extra: N - sum(counts.values())}
example = {**display, "Lee": 0.027, "Soyfer": 0.042, "Lindsay": 0.019, "Asha": 0.020}
for name, n in trial.items():
    v = example[name] or 0.001
    width = Z * sqrt(v * (1 - v) / n)
    assert abs(v - display[name]) < 0.005
    assert abs((v + width) - uppers[name]) < 0.005
    assert v - width < 0
mu, u, q, p, share = run(trial, example, 0.001)
assert round(p, 3) == 0.995 and round(mu, 3) == 0.001 and round(u, 3) == 0.005
assert 0.98 < share < 0.99
# If the reported row estimates were exact, not all upper limits would follow.
assert round(0.04 + Z * sqrt(0.04 * 0.96 / counts["Soyfer"]), 2) == 0.12

events = {k: int(k in ("Lee", "Lindsay", "Soyfer")) / v for k, v in counts.items()}
assert sum(round(events[k] * counts[k]) for k in events) == 3
assert not any(abs(x / 22 - 0.04) <= 0.005 for x in range(23))
cases = [
    ("13 rows, printed positives", counts, display, 0.001),
    ("14 rows, printed positives", trial, display, 0.001),
    ("14 rows, rounding example", trial, example, 0.001),
    ("13 rows, three event entries", counts, events, 0.001),
    ("13 rows, lower replacement", counts, display, 0.0005),
    ("13 rows, higher replacement", counts, display, 0.002),
    ("13 rows, half correction", counts, display, "half"),
]
print("Scenario | mean | upper | Q | tail | weight share of replacement rows")
for label, ns, values, z in cases:
    print(label, *[f"{v:.6f}" for v in run(ns, values, z)], sep=" | ")


# A universal lower bound conditional on weights, normal intervals and total N.
def limit(n):
    return 0.0005 + Z * sqrt(0.0005 * 0.95 / n)


assert limit(N) > 0.00235 and limit(512) > 0.00235
print("Lower bound for upper limit under stated model:", limit(N))

# Recheck chi-square tails without numerical library dependencies.
assert isclose(chi2_tail(2, 2), exp(-1))
assert isclose(chi2_tail(3.548491742632067, 13), 0.9951151223739425)
