"""Validate the cutoff interpretation using all thirteen Table 1 observations."""

import hashlib
import json
import sys
from fractions import Fraction
from itertools import combinations, product
from math import erfc, sqrt
from pathlib import Path
from statistics import mean, median, stdev
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
# Table 1, printed row order. No assignments made for missing strata.
sizes = [5, 12, 11, 8, 11, 14, 9, 17, 7, 9, 13, 10, 9]
months = [86, 27, 19, 42, 14, 32, 37, 46, 42, 47, 51, 39, 74]
death = [0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1]
n = len(sizes)
idx = range(n)
assert n == len(months) == len(death) == 13
assert sum(death) == 7


def describe(v):
    return round(mean(v), 1), round(stdev(v), 1), median(v), min(v), max(v)


assert describe(months) == (42.8, 19.9, 42, 14, 86)
assert describe(sizes) == (10.4, 3.2, 10, 5, 17)


def logrank(group, times):
    """One degree of freedom. Count people censored at t among those at risk at t."""
    score = var = 0
    for t in sorted(set(times)):
        risk = [i for i in idx if times[i] >= t]
        events = [i for i in risk if times[i] == t and death[i]]
        r = len(risk)
        d = len(events)
        a = sum(group[i] for i in risk)
        score += sum(group[i] for i in events) - d * a / r
        if r > 1:
            var += a * (r - a) * d * (r - d) / (r * r * (r - 1))
    return erfc(abs(score) / sqrt(2 * var))


def diagnostic(group):
    tp = sum(group[i] for i in idx if death[i])
    tn = sum(not group[i] for i in idx if not death[i])
    return (tp, 6 - tn, 7 - tp, tn)


def km(group, shift):
    surv = Fraction(1)
    s60 = None
    med = None
    for t in sorted(set(months)):
        d = sum(group[i] and death[i] and months[i] == t for i in idx)
        r = sum(group[i] and months[i] >= t for i in idx)
        if d:
            surv *= Fraction(r - d, r)
            if surv <= Fraction(1, 2) and med is None:
                med = t + shift
        if t + shift <= 60 and r:
            s60 = surv
    return med, round(100 * float(s60), 1)


assert km([True] * n, 0) == (51, 34.5)
assert km([True] * n, 10) == (61, 51.8)
# Exactly one fatal and one other observation at the printed boundary.
assert sorted(death[i] for i in idx if sizes[i] == 11) == [0, 1]
# Vary classification of just those two, to allow for unreported precision.
for include_death, include_other in product([0, 1], repeat=2):
    g = [
        x > 11 or (x == 11 and (include_death if y else include_other))
        for x, y in zip(sizes, death, strict=True)
    ]
    table = diagnostic(g)
    p = logrank(g, months)
    assert p == logrank(g, [x + 10 for x in months])
    # Shift the single tied censor slightly earlier to test time resolution.
    alt = logrank(
        g,
        [
            x - 0.1 if x == 42 and not d else x
            for x, d in zip(months, death, strict=True)
        ],
    )
    tp, fp, fn, tn = table
    rates = (
        round(100 * tp / 7, 1),
        round(100 * tn / 6, 1),
        round(100 * tp / (tp + fp)),
        round(100 * tn / (tn + fn)),
    )
    if include_death and include_other:
        assert table == (5, 1, 2, 5) and rates == (71.4, 83.3, 83, 71)
        assert round(p, 6) == 0.014198 and km(g, 10) == (42, 20.8)
    elif not include_death and not include_other:
        assert table == (4, 0, 3, 6) and round(p, 6) == 0.080348
    else:
        assert rates != (71.4, 83.3, 83, 71)
    print(
        "Include death, other:",
        include_death,
        include_other,
        "TP FP FN TN",
        table,
        "log-rank",
        round(p, 6),
        "censor first",
        round(alt, 6),
    )


# Binary recorded status, not a time-dependent ROC. A tie counts half a pair.
def twice_u(events):
    return sum(
        (sizes[i] > sizes[j]) * 2 + (sizes[i] == sizes[j])
        for i in events
        for j in idx
        if j not in events
    )


observed = twice_u([i for i in idx if death[i]])
assert observed == 69 and round(observed / 84, 3) == 0.821
null = [twice_u(subset) for subset in combinations(idx, 7)]
extreme = sum(abs(u - 42) >= abs(observed - 42) for u in null)
assert (extreme, len(null)) == (95, 1716)
print(
    "AUC",
    observed / 84,
    "two-sided absolute-deviation permutation tail",
    extreme / len(null),
)


def norm(node):
    return " ".join("".join(node.itertext()).split())


def verify(cache):
    for k, v in json.loads((HERE / "sources.json").read_text()).items():
        if "sha256" in v:
            assert (
                hashlib.sha256((cache / k).read_bytes()).hexdigest() == v["sha256"]
            ), k

    def j(k):
        return json.loads((cache / k).read_text())

    doc = ET.parse(cache / "xml")
    abstract = norm(doc.find(".//abstract"))
    body = norm(doc.find(".//body"))
    paper = ET.parse(cache / "vxml")
    assert "11 cm and above" in norm(paper.find(".//abstract"))
    assert "28–73" in abstract and "28 to 73" in body
    assert "above 11 cm" in body and "of ≥11" in body and "p = 0.014" in body
    assert "24–96" in abstract and "24 to 96" in body
    assert not doc.findall(".//supplementary-material")
    t1, t2, t3 = [
        [[norm(c) for c in r] for r in t.findall(".//tr")]
        for t in doc.findall(".//table-wrap")
    ]
    rows = t1[1:]
    assert [int(r[3]) for r in rows] == sizes
    assert [int(r[8]) for r in rows] == months
    assert [r[9] for r in rows] == ["Ex" if d else "" for d in death]
    assert describe([int(r[1]) for r in rows]) == (53.6, 15.0, 53, 28, 75)
    assert sum(r[2] in ("Thigh", "Cruris") for r in rows) == 8
    assert sum(r[2] == "Thigh" for r in rows) == 6
    assert sum(r[4] == "+" for r in rows) == 1
    assert [sum(r[k] == "+" for r in rows) for k in (6, 7)] == [5, 6]
    assert [sum(m in r[5] for r in rows) for m in ("RT", "CT")] == [6, 5]
    assert all(r[7] == "+" for r in rows if "CT" in r[5])
    assert ["Median(min–max)", "53 (28–75)"] in t2 and [
        "Median(min–max)",
        "52 (24–96)",
    ] in t2
    assert ["≥11 cm", "0.014", "42 (31.6–52.4)", "83.3", "20.8"] in t3
    for row, med, rate in [(4, 56, 56.3), (25, 61, 43.8)]:
        assert int(t3[row][2].split()[0]) == med and float(t3[row][4]) == rate
        assert (med < 60 and rate > 50) or (med > 60 and rate < 50)
    assert (
        j("notice")["hitCount"] == 0
        and j("cr-meeting")["message"]["total-results"] == 0
    )
    assert not j("cr2")["message"]["items"] and not j("cr")["message"].get("update-to")
    assert not ET.parse(cache / "pm").findall(".//CommentsCorrections")
    assert j("epc")["hitCount"] == 6
    print(
        "Verified public files and extracted article data. Figure 2 labels require visual review."
    )


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
