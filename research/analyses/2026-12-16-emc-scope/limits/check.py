"""Illustrative records only. Positive days indicate events, negative days censoring."""

import hashlib
import json
import sys
from fractions import Fraction as F
from itertools import product
from math import erfc, exp, log, sqrt
from pathlib import Path


def km(y):
    # Only event times enter the percentile formulas. No tied exits here.
    assert len({abs(x) for x in y}) == len(y)
    s, g = F(1), F(0)
    curve = {}
    for t in sorted(x for x in y if x > 0):
        n = sum(abs(x) >= t for x in y)
        assert n >= 1
        s *= F(n - 1, n)
        if n > 1:
            g += F(1, n * (n - 1))
        curve[t] = (s, s * sqrt(g))
    return curve


def logrank(a, b):
    score, variance = F(0), F(0)
    for t in km(a + b):
        p = F(sum(abs(x) >= t for x in a), sum(abs(x) >= t for x in a + b))
        score += int(t in a) - p
        variance += p * (1 - p)
    return erfc(abs(score) / sqrt(2 * variance))


def median(curve):
    return min(t for t, (s, _) in curve.items() if s <= F(1, 2))


def inversion():
    # Check every binary event/censor order to a common landmark.
    for low in [14, 13]:
        intervals = []
        counts = set()
        for n in range(22, 25):
            for retained in range(low, n + 1) if low == 14 else [13]:
                for signs in product((-1, 1), repeat=n - retained):
                    exits = [i * x for i, x in enumerate(signs, 1)]
                    sf = km(exits + list(range(-50, -50 + retained)))
                    if sf and F(765, 1000) <= sf[max(sf)][0] < F(775, 1000):
                        counts.add(len(sf))
                        intervals.extend(
                            (s - 1.96 * e, s ** exp(-1.96 * e / (s * log(s))))
                            for s, e in sf.values()
                        )
        mins = [min(x) for x in zip(*intervals, strict=True)]
        if low == 14:
            assert counts == {5} and [round(x, 4) for x in mins] == [0.5826, 0.5201]
        else:
            assert counts == {4, 5} and mins[1] < 0.50
        print(
            "Retained minimum, event counts and smallest linear and log-log lower bounds",
            low,
            counts,
            mins,
        )


def example(month, upper_day, middle_day):
    # Preserve the order, group and censoring of the recheck example.
    a = [-55, 117, 219, 220, upper_day, 499]
    b = [
        -167,
        57,
        111,
        114,
        165,
        222,
        280,
        -283,
        335,
        middle_day,
        502,
        557,
        560,
        613,
        617,
        -781,
        -788,
    ]
    y = a + b
    sf = km(y)
    assert len(a) == 6 and len(b) == 17
    assert max(abs(x - round(x / 56) * 56) for x in y) == (5 if month == 30 else 10)
    for day in (168, 6 * month, 181, 184):
        assert sum(0 < x <= day for x in y) == 5
        assert sum(abs(x) > day for x in y) == 16
        assert sf[max(t for t in sf if t <= day)][0] == F(17, 22)
    p = logrank(a, b)
    assert round(p, 2) == 0.11
    assert [round(median(km(group)) / month) for group in [a, b]] == [7, 13]
    # IBM Statistics 26 KM Algorithms, PDF pp. 597–599. q describes survival.
    u = max(t for t, (s, _) in sf.items() if s >= F(55, 100))
    v = min(t for t, (s, _) in sf.items() if s <= F(45, 100))
    m = median(sf)
    assert (u, m, v) == (280, middle_day, upper_day)
    f = (sf[u][0] - sf[v][0]) / (v - u)
    se = sf[m][1] / f / month
    interval = [m / month + i * 1.96 * se for i in [-1, 0, 1]]
    assert [round(x, 1) for x in interval] == [5.7, 13.2, 20.7]
    # Inversion of either pointwise lower bound would require a later event.
    first_crossings = [
        min(t for t, (s, e) in sf.items() if bound(s, e) <= 0.5)
        for bound in (
            lambda s, e: s - 1.96 * e,
            lambda s, e: s ** exp(-1.96 * e / (s * log(s))),
        )
    ]
    assert all(t > 184 for t in first_crossings)
    print(
        "Synthetic days per month, SE, limits with median, subgroup p, alternative lower days",
        month,
        se,
        interval,
        p,
        first_crossings,
    )
    return a, b


def verify(directory, examples):
    import pymupdf
    from scipy.stats import CensoredData, ecdf
    from scipy.stats import logrank as scipy_lr

    records = json.loads(Path(__file__).with_name("sources.json").read_text())
    for name, record in records.items():
        blob = (directory / name).read_bytes()
        assert len(blob) == record["bytes"]
        assert hashlib.sha256(blob).hexdigest() == record["sha256"]
    abstract = json.loads((directory / "source").read_text())["message"]["abstract"]
    for term in [
        "77% with 16/23",
        "13.2 mos (95%CI 5.7-20.7)",
        "7mos vs 13 mos, p = 0.11",
    ]:
        assert term in abstract
    for file, anchors in {
        "contract_8.pdf": {
            45: "6 months (24 weeks)",
            62: "Brookmeyer-Crowley",
            65: "Kaplan-Meier",
            66: "last tumor assessment",
        },
        "supp": {7: "SPSS Statistics (version 26)"},
        "ibm26": {
            597: "distinct observed failure times",
            599: "Estimation of Percentiles and Standard Error",
        },
    }.items():
        with pymupdf.open(directory / file, filetype="pdf") as doc:
            for page, term in anchors.items():
                assert term in " ".join(doc[page - 1].get_text().split()), (
                    file,
                    page,
                    term,
                )

    def cens(y):
        return CensoredData(
            uncensored=[x for x in y if x > 0], right=[-x for x in y if x < 0]
        )

    for a, b in examples:
        assert abs(scipy_lr(cens(a), cens(b)).pvalue - logrank(a, b)) < 1e-12
        for group in [a, b, a + b]:
            sf = ecdf(cens(group)).sf
            for t, (s, _) in km(group).items():
                assert abs(sf.evaluate(t) - float(s)) < 1e-12
    print("Raw hashes, source anchors, SciPy survival steps and log-rank passed")


if __name__ == "__main__":
    inversion()
    examples = [example(30, 444, 396), example(365.25 / 12, 447, 402)]
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), examples)
