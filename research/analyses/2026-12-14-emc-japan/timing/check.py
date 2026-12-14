"""Reconcile published summaries using aggregate statistics from public Table 1."""

import argparse
import csv
import hashlib
import io
import json
from fractions import Fraction as F
from math import erfc, sqrt
from pathlib import Path
from statistics import mean, median, stdev
from urllib.request import urlopen
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
meta = json.loads((HERE / "source.json").read_text())


def write_or_verify(name, items, write):
    f = io.StringIO()
    csv.writer(f, lineterminator="\n").writerows(items)
    if write:
        (HERE / name).write_text(f.getvalue())
    else:
        assert (HERE / name).read_text() == f.getvalue(), name


def extract(raw, write):
    assert hashlib.sha256(raw).hexdigest() == meta["sha256"]
    tree = ET.fromstring(raw)
    assert (
        tree.find(".//article-meta/article-id[@pub-id-type='pmid']").text == "36326382"
    )

    def rows(table):
        return [
            [" ".join("".join(c.itertext()).split()) for c in r]
            for r in table.iter("tr")
        ]

    first, second, third = map(rows, tree.findall(".//table-wrap"))
    data = [
        [
            "row",
            "age_group_ge53",
            "upper",
            "size_ge11",
            "rt",
            "chemo",
            "recurrence",
            "lung",
            "months",
            "death",
        ]
    ]
    for row in first[1:]:
        key, age, site, size, _margin, therapy, local, lung, time, ex = row
        assert ex in ("Ex", "") and lung in ("+", "−") and local in ("+", "−")
        assert site in ("Shoulder", "Elbow", "Wrist", "Thigh", "Cruris")
        flags = (
            int(age) >= 53,
            site in ("Shoulder", "Elbow", "Wrist"),
            int(size) >= 11,
            "RT" in therapy,
            "CT" in therapy,
            local == "+",
            lung == "+",
        )
        data.append([key, *map(int, flags), time, int(ex == "Ex")])
    write_or_verify("indicators.csv", data, write)
    write_or_verify("baseline.csv", second, write)
    third[0] = ["group", "logrank_p", "median_ci", "survival_36", "survival_60"]
    write_or_verify("published.csv", third, write)


def curve(d, shift):
    s = F(1)
    steps = []
    for t in sorted({r["months"] for r in d}):
        n = sum(r["months"] >= t for r in d)
        deaths = sum(r["months"] == t and r["death"] for r in d)
        s *= F(n - deaths, n)
        steps.append((t + shift, n, deaths, s))
    return steps


def calc(d, shift):
    steps = curve(d, shift)

    def get(t):
        if t > steps[-1][0] and steps[-1][3] > 0:
            return None
        return next((v for x, n, a, v in reversed(steps) if x <= t), F(1))

    med = next((t for t, n, a, v in steps if v <= F(1, 2)), None)
    # Integrate to last group observation. Greenwood covariance via tail areas.
    horizon = steps[-1][0]
    var = area = F(0)
    for t, n, a, s in reversed(steps):
        area += (horizon - t) * s
        if 0 < a < n:
            var += area**2 * F(a, n * (n - a))
        horizon = t
    area += steps[0][0]
    return med, get(36), get(60), float(area), sqrt(var)


def logrank(d, k):
    diff = var = F(0)
    for t, n, a, s in curve(d, 0):
        at = sum(row["months"] >= t and row[k] for row in d)
        obs = sum(row["months"] == t and row[k] and row["death"] for row in d)
        diff += obs - F(a * at, n)
        if n > 1:
            var += F(at * (n - at) * a * (n - a), n * n * (n - 1))
    return erfc(abs(float(diff)) / sqrt(2 * float(var)))


def load(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f))


def fmt(value):
    return "NA" if value is None else str(value)


def check(write=False):
    d = [{k: int(v) for k, v in row.items()} for row in load("indicators.csv")]
    assert len(d) == 13 and sum(r["death"] for r in d) == 7
    pub = load("published.csv")
    tab2 = load("baseline.csv")
    assert [r["Total N = 13"] for r in tab2[19:21]] == ["52.8 ± 19.9", "52 (24–96)"]
    times = [r["months"] for r in d]

    def summary(x):
        return (round(mean(x), 1), round(stdev(x), 1), median(x), min(x), max(x))

    assert summary(times) == (42.8, 19.9, 42, 14, 86)
    shifted = [t + 10 for t in times]
    assert summary(shifted) == (52.8, 19.9, 52, 24, 96)
    assert sum(r["chemo"] and r["lung"] for r in d) == sum(r["chemo"] for r in d) == 5
    assert all(r["death"] for r in d if r["lung"]) and sum(r["lung"] for r in d) == 6
    assert sum(r["lung"] and not r["chemo"] for r in d) == 1
    # Table 3 starts with an overall row, then two rows under each group.
    groups = [
        (0, None, 0),
        (4, "age_group_ge53", 0),
        (10, "upper", 1),
        (13, "size_ge11", 0),
        (16, "rt", 1),
        (19, "chemo", 1),
        (22, "recurrence", 1),
        (25, "lung", 1),
    ]
    results = [
        [
            "group",
            "value",
            "n",
            "deaths",
            "printed_median_ci",
            "median_as_listed",
            "median_plus10",
            "reported_36",
            "pct36_as_listed",
            "pct36_plus10",
            "reported_60",
            "pct60_as_listed",
            "pct60_plus10",
            "reported_p",
            "logrank",
            "plus10_area",
            "area_95_low",
            "area_95_high",
        ]
    ]

    def pct(x):
        return "NA" if x is None else f"{100 * float(x):.4f}"

    def agrees(x, s):
        return x is not None and abs(100 * x - F(s)) <= F(1, 20)

    med_count = 0
    hits = [0, 0, 0, 0]
    for i, k, first in groups:
        prob = logrank(d, k) if k else None
        printed = (pub[i]["logrank_p"] or pub[i + 2]["logrank_p"]) if k else ""
        if k:
            assert round(prob, 3) == float(printed)
        for offset in range(2 if k else 1):
            target = pub[i + offset + 1 if k else 0]
            sub = [r for r in d if not k or r[k] == abs(first - offset)]
            m, a, b, _, _ = calc(sub, 0)
            m2, a2, b2, rm, se = calc(sub, 10)
            if m2 is None:
                assert (k, first - offset) in (("rt", 1), ("lung", 0))
            else:
                assert m2 == int(target["median_ci"].split()[0]) == m + 10
                med_count += 1
            p36 = target["survival_36"]
            p60 = target["survival_60"]
            for j, (est, p) in enumerate([(a, p36), (b, p60), (a2, p36), (b2, p60)]):
                hits[j] += int(agrees(est, p))
            results.append(
                [
                    k or "all",
                    target["group"],
                    len(sub),
                    sum(z["death"] for z in sub),
                    target["median_ci"],
                    fmt(m),
                    fmt(m2),
                    p36,
                    pct(a),
                    pct(a2),
                    p60,
                    pct(b),
                    pct(b2),
                    printed,
                    "" if prob is None else round(prob, 6),
                    round(rm, 3),
                    round(rm - 1.96 * se, 3),
                    round(rm + 1.96 * se, 3),
                ]
            )
    print(
        "3y and 5y matches before and after shift", hits, "shifted medians", med_count
    )
    assert hits == [2, 7, 15, 13] and med_count == 13
    assert calc(d, 0)[:3] == (51, F(108, 143), F(1728, 5005))
    assert calc(d, 10)[:3] == (61, F(12, 13), F(2592, 5005))
    assert pub[24]["median_ci"].startswith("61 ") and pub[24]["survival_60"] == "43.8"
    neg = [r for r in d if not r["recurrence"]]
    assert calc(neg, 10)[2] == F(21, 32) and calc(neg, 0)[2] == F(7, 16)
    # Male row cannot have both first crossing of 50% at 56 and survival >50% at 60.
    assert pub[3]["median_ci"].startswith("56 ") and pub[3]["survival_60"] == "56.3"
    write_or_verify("reconciliation.csv", results, write)
    risk = [["as_listed", "plus10", "at_risk", "deaths", "censored", "survival_exact"]]
    for t, n, a, s in curve(d, 0):
        risk.append([t, t + 10, n, a, sum(r["months"] == t for r in d) - a, str(s)])
    write_or_verify("risk.csv", risk, write)
    alternatives(d, summary)


def alternatives(d, summary):
    # Synthetic censoring perturbations preserving the order, a tied exit and
    # the overall summaries. Do not assign any of these times to real people.
    from itertools import product

    deaths = [r["months"] + 10 for r in d if r["death"]]
    options = []
    for a, b, c, e in product(
        range(25, 37), range(43, 51), range(44, 52), range(57, 61)
    ):
        if b >= c:
            continue
        if summary(deaths + [a, b, c, 52, e, 96]) == (52.8, 19.9, 52, 24, 96):
            options.append((a, b, c, e))
    assert len(options) == 38 and (29, 47, 49, 57) in options
    print("Censoring patterns under restricted alternatives:", len(options))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--fetch", action="store_true")
    group.add_argument("--xml", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.fetch or args.xml:
        extract(
            args.xml.read_bytes()
            if args.xml
            else urlopen(meta["url"], timeout=30).read(),
            args.write,
        )
    check(args.write)
