"""Conditional checks on aggregate data, not estimates from individual records."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from itertools import product
from math import ceil, erfc, exp, log, sqrt
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).resolve().parent
Z = NormalDist().inv_cdf(0.975)


def text(x):
    return " ".join("".join(x.itertext()).split())


def extract(p):
    tree = ET.parse(p)
    for num, t in enumerate(tree.findall(".//table-wrap")[1:], 2):
        for r in t.findall(".//tr"):
            cells = [text(x) for x in r]
            if len(cells) != 5:
                continue
            for j in (1, 3):
                if not re.match(r"\d", cells[j]):
                    continue
                label = cells[0]
                value, interval = cells[j].split(maxsplit=1)
                lo, _, hi = interval[1:-1].partition("–")
                yield [
                    str(num),
                    "crude" if j == 1 else "adjusted",
                    label,
                    value,
                    lo,
                    hi,
                    cells[j + 1],
                ]


def slack(s):
    return 0.5 * 10 ** -len(s.partition(".")[2])


def fits(x, s):
    return abs(x - float(s)) < slack(s) + 1e-11


def odds(a, b, c, d):
    v = (a * d) / (b * c)
    se = sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return v, v * exp(-Z * se), v * exp(Z * se), erfc(abs(log(v)) / se / sqrt(2))


def precision(rows):
    failed = []
    n = 0
    for t, mode, key, v, lo, hi, p in rows:
        if not hi or key.startswith("/"):
            continue
        limit = 4 if t == "3" else 8
        n += 1
        ratio = (float(hi) + slack(hi)) / (float(lo) - slack(lo))
        minimum = ceil((limit * Z / log(ratio)) ** 2)
        if minimum > 95:
            failed.append((t, key))
            print(
                "Insufficient information under binary Wald model", key, ratio, minimum
            )
    print("Intervals tested", n, "of", len(rows))
    assert (n, len(rows)) == (50, 55)
    assert failed == [("3", "≥70 vs. < 70 yrs"), ("4", ">25 vs. ≤25 kg/m2")]
    print(
        "Example continuous age coefficient",
        exp(0.0054),
        exp(0.0054 - Z * 0.00975),
        exp(0.0054 + Z * 0.00975),
        erfc(0.0054 / 0.00975 / sqrt(2)),
    )


def safety(rows):
    # Fill the first cell given the two group sizes and total events.
    # Test every candidate at most 95 participants, without assuming the number affected.
    targets = [
        r[2:] for r in rows if r[0:2] == ["4", "crude"] and not r[2].startswith("/")
    ]
    assert len(targets) == 8
    candidates = [{} for _ in targets]
    for n in range(4, 96):
        for e in range(2, n - 1):
            for a in range(1, e):
                c = e - a
                for j, (_, v, lo, hi, p) in enumerate(targets):
                    # Solve a*(n-e-b)/(b*c) in rounding interval for b.
                    bmin = a * (n - e) / (a + (float(v) + slack(v)) * c)
                    bmax = a * (n - e) / (a + (float(v) - slack(v)) * c)
                    for b in range(
                        max(1, ceil(bmin - 1e-10)), min(n - e, int(bmax + 1e-10) + 1)
                    ):
                        ratio, lower, upper, pval = odds(a, b, c, n - e - b)
                        if not (fits(ratio, v) and (not hi or fits(upper, hi))):
                            continue
                        if j not in (4, 5) and not fits(lower, lo):
                            continue
                        candidates[j].setdefault((n, e), []).append(
                            (a, a + b, round(lower, 5), round(pval, 7), fits(pval, p))
                        )
    both = set.intersection(*(set(x) for x in candidates))
    assert both == {(95, 41), (95, 54)}
    assert set.intersection(*(set(candidates[i]) for i in (0, 1, 2, 3, 6, 7))) == both
    print("Common sizes and totals", sorted(both))
    for j, group in enumerate(candidates):
        k = [
            (21, 46),
            (7, 13),
            (15, 41),
            (15, 24),
            (25, 45),
            (36, 81),
            (18, 40),
            (8, 16),
        ][j]
        x, y = k
        assert k in [r[:2] for r in group[95, 41]]
        assert (54 - y + x, 95 - y) in [r[:2] for r in group[95, 54]]
        assert (95, 39) not in group or all(r[1] != y for r in group[95, 39])
        check = odds(x, y - x, 41 - x, 54 - y + x)
        assert fits(check[-1], targets[j][-1]) == (j != 0)
        if j == 4:
            assert round(check[1], 2) == 1.15
        if j == 5:
            assert targets[j][2] == "0.444.68" and [
                round(t, 2) for t in check[1:3]
            ] == [0.44, 4.68]
        print(targets[j][0], k, "conditional OR, CI, p", *(round(t, 5) for t in check))


def exposure():
    # Fix Figure 3 margins. Allow any event count and test all printed digits in Table 2.
    fits_d15 = [
        (a, c)
        for a in range(1, 40)
        for c in range(1, 52)
        if all(
            fits(v, s)
            for v, s in zip(
                odds(a, 40 - a, c, 52 - c),
                ("3.09", "1.31", "7.28", "0.01"),
                strict=True,
            )
        )
    ]
    assert fits_d15 == [(24, 17)]
    configs = []
    for i, j, k, l in product(range(4), repeat=4):
        if i + j + k + l != 3:
            continue
        ratio, lower, upper, p = odds(24 + i, 16 + j, 17 + k, 35 + l)
        diff = (24 + i) / (40 + i + j) - (17 + k) / (52 + k + l)
        configs.append([ratio, lower, upper, p, diff])
    assert len(configs) == 20 and min(r[1] for r in configs) > 1
    # Largest plausible t under either conventional standard error and any split.
    bound = 3.1 / (12.35 * sqrt(4 / 95))
    assert erfc(bound / sqrt(2)) > 0.22
    from scipy.stats import ttest_ind_from_stats

    for pooled in (True, False):
        t, p = ttest_ind_from_stats(31.5, 15.1, 54, 28.5, 12.4, 41, pooled)
        assert round(p, 3) == (0.304 if pooled else 0.291)
        print("Figure 2, conditional on means and SD", pooled, t, p)
    print(
        "Three extra observations, minima and maxima",
        [(min(v), max(v)) for v in zip(*configs, strict=True)],
    )


def raw(folder, rows):
    for name, ref in json.loads((HERE / "sources.json").read_text()).items():
        assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == ref["sha256"]
    p = folder / "PMC9231369"
    assert list(extract(p)) == rows
    body = text(ET.parse(p).find("body"))
    for s in (
        "54 DLT events were observed in 39 (41%) patients",
        "31.5 ± 15.1 vs. 28.5 ± 12.4",
        "Ninety-five patients",
        "800 mg/day in 54 patients",
    ):
        assert s in body, s


if __name__ == "__main__":
    rows = list(csv.reader((HERE / "coefficients.csv").open()))[1:]
    if len(sys.argv) > 1:
        raw(Path(sys.argv[1]), rows)
    precision(rows)
    safety(rows)
    exposure()
