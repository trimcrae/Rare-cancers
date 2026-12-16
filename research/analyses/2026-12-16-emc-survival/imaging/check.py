"""Partial arithmetic reconstruction. Synthetic times test identifiability only."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from statistics import mean, median

from scipy.stats import mannwhitneyu, spearmanr

here = Path(__file__).resolve().parent


def read(k):
    with (here / k).open() as f:
        return list(csv.DictReader(f))


meta = json.loads((here / "sources.json").read_text())
r = read("series.csv")
assert [int(x["row"]) for x in r] == list(range(1, 14))


def column(k):
    return [float(x[k]) for x in r if x[k]]


age = column("age")
size = column("size_cm")
m = column("distant_month")
a = column("recurrence_month")
s = column("survival_month")
assert len(age) == len(size) == 13 and sum(age) == 716 and round(sum(size), 1) == 124.9
assert round(mean(age), 1) == 55.1 and round(mean(size), 2) == 9.61
assert (min(age), max(age), min(size), max(size)) == (29, 73, 3.3, 18)


def without(x, i):
    return x[:i] + x[i + 1 :]


assert [
    i + 1
    for i in range(13)
    if 53.5 <= mean(without(age, i)) < 54.5 and 9.25 <= mean(without(size, i)) < 9.35
] == [6]
assert (
    round(sum([v - 0.49 if v.is_integer() else v - 0.04 for v in size]) / 13, 1) == 9.3
)
assert round(mean(a), 1) == 52.3 and sorted(a) == [4, 72, 81]
assert sum(m) == 272 and median(m) == 7 and m.count(0) == 5 and max(m) == 93
assert (
    93 > 12 * 7.5 and round(mean(m), 2) == 22.67 and median([x for x in m if x]) == 40
)
assert len(m) == 12 and s == [18, 81, 143]
assert [n for n, x in enumerate(r, 1) if x["recurrence_month"]] == [9, 12, 13]
assert [
    (v - int(x["distant_month"]))
    for v, x in zip(s, [x for x in r if x["survival_month"]], strict=True)
] == [8, 81, 50]
assert sum(1 for x in r if x["region"] == "extremity") == 9
assert all(x["region"] == "extremity" for x in r[:9])


def rank_stats(positive):
    pairs = [
        (float(x["size_cm"]), int(x["distant_month"]), x["region"])
        for x in r
        if x["distant_month"] and (not positive or int(x["distant_month"]))
    ]
    z, y, g = zip(*pairs, strict=True)
    rho, p = spearmanr(z, y)

    # Two-sided exact random allocation, retaining the zero ties.
    def distance(j):
        u = sum(
            (y[i] > y[l]) + 0.5 * (y[i] == y[l])
            for i in j
            for l in range(len(y))
            if l not in j
        )
        return abs(u - len(j) * (len(y) - len(j)) / 2)

    idx = [i for i, v in enumerate(g) if v == "torso"]
    obs = distance(idx)
    tests = [distance(z) >= obs for z in combinations(range(len(y)), len(idx))]
    return round(rho, 3), round(p, 3), sum(tests), len(tests)


assert rank_stats(False) == (-0.134, 0.677, 220, 220)
assert rank_stats(True) == (0.288, 0.531, 14, 21)
assert round(mannwhitneyu(size[:9], size[9:], method="exact").pvalue, 3) == 0.330
assert (
    round(
        mannwhitneyu(
            [size[i] for i, x in enumerate(r) if x["recurrence_month"]],
            [size[i] for i, x in enumerate(r) if not x["recurrence_month"]],
            method="exact",
        ).pvalue,
        3,
    )
    == 0.371
)
assert len(m) < 13 and len(m) / len(r) > 13 / 42
assert round(11 / 16 * 100, 1) == 68.8 and 14 + 6 + 8 == 28


def least(use43, lost=None):
    # Common diagnosis origin, death rows exact, lost person cannot be one of them.
    lo = {
        i: max(
            7,
            int(x["distant_month"] or 0),
            int(x["recurrence_month"] or 0),
            int(x["survival_month"] or 0),
            43 if i == 12 and use43 else 0,
        )
        for i, x in enumerate(r, 1)
        if i != lost
    }
    return min(
        sum(lo.values()) + 194 - v
        for i, v in lo.items()
        if not r[i - 1]["survival_month"]
    )


assert least(False) == 593 and least(True) == 629
# A secondary test allowing the 143-month entry to be censored.
assert least(True) - (143 - 72) == 558
# Sum of lower bounds before imposing the maximum.
assert sum([25, 40, 50, 7, 18, 7, 81, 7, 143, 7, 7, 43, 72]) == 507
assert (
    min(least(False, i) for i, x in enumerate(r, 1) if not x["survival_month"]) == 543
)
assert (593 - 14 * 0.5) / 13 > 40.55 and (543 - 13 * 0.5) / 12 > 40.55
# Counterexamples to a blanket rejection. Months are invented here.
hyp = [40, 41, 50, 7, 18, 7, 81, 7, 143, 7, 7, 43, 194]
assert median(without(hyp, 9)) == 40.5 and median([40.5] + hyp[1:]) == 40.5
assert all(
    t
    >= max(
        int(x[k] or 0) for k in ("distant_month", "recurrence_month", "survival_month")
    )
    for t, x in zip(hyp, r, strict=True)
)


# Illustrate the competing-risk choice on the invented times, all 13, through 72.
def incidence(death):
    exits = [
        min(t, int(x["recurrence_month"] or t)) for t, x in zip(hyp, r, strict=True)
    ]
    S = F(1)
    cum = F(0)
    for t in sorted(set(exits)):
        if t > 72:
            break
        risk = sum(k >= t for k in exits)
        rec = sum(x["recurrence_month"] == str(t) for x in r)
        deaths = (
            sum(
                x["survival_month"] == str(t) and u == t
                for u, x in zip(exits, r, strict=True)
            )
            if death
            else 0
        )
        cum += S * rec / risk
        S *= 1 - F(rec + deaths, risk)
    return cum


assert incidence(False) == F(5, 13) and incidence(True) == F(31, 91)
assert incidence(False) - incidence(True) == F(4, 91)
assert 3 + 9 + 1 == 13 and 11 + 2 == 13 and 5 + 2 == 7 and 5 + 1 == 6
citing = read("citing.csv")
assert Counter(x["access"] for x in citing) == {
    "article": 11,
    "preview": 2,
    "unavailable": 8,
}
claims = read("checks.csv")
assert [x["id"] for x in claims] == [
    f"imaging-{n:02}" for n in range(1, len(claims) + 1)
]
assert all(x["report"] in {v["doi"] for v in meta["articles"].values()} for x in claims)


def text(x):
    return " ".join(" ".join(x.itertext()).split())


def verify(d):
    def doc(k):
        return ET.parse(d / k)

    def js(k):
        return json.loads((d / k).read_bytes())

    for k, v in meta["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((d / k).read_bytes()).hexdigest() == v["sha256"], k

    def pdf(k):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(d / k), "-"]
        ).decode()

    a1 = pdf("pdf")
    assert a1.split() == pdf("journalpdf").split()
    assert all(
        t in a1
        for t in ["40.5 months", "9.3 cm", "54 years", "7 months", "41.0", "37.3"]
    )
    root = doc("source.xml")
    t1, t2, t3, t4 = [
        [[(u.text or "") for u in tr] for tr in w.iter("tr")][1:]
        for w in root.iter("table-wrap")
    ]
    for row, rec in zip(t1, r, strict=True):
        n, v, _sex, site, b, loc, dist, end = row
        assert [
            n,
            v,
            b,
            "extremity" if site in ["Thigh", "Calf", "Foot"] else "torso",
            loc,
            dist,
            end,
        ] == list(rec.values())
        pattern = r"(?m)^\s*" + r"\s+".join(re.escape(x) for x in row if x) + r"\s*$"
        assert re.search(pattern, a1), row
    assert [x[2] for x in t1].count("M") == 10 and [x[3] for x in t1].count(
        "Thigh"
    ) == 7
    assert [x[1] for x in t2] == ["12", "3", "2", "2", "1", "1", "0"]
    assert [x[0] for x in t3 if x[3]] == ["5", "7", "11"] and len(t3) == 11
    assert len([x for x in t3 if x[6]]) == 11
    cells = [[float(q) for z in t3 for q in z[i:] if q] for i in (3, 2, 1)]
    assert [(len(z), round(median(z), 1)) for z in cells] == [
        (21, 29.4),
        (24, 32.3),
        (26, 31.2),
    ]
    assert all(min(z) == 8.2 and max(z) == 82.9 for z in cells)
    assert t4 == [
        ["Case 7", "81", "0", "33.6"],
        ["Case 12", "", "2.8", "41.0"],
        ["Case 5", "18", "7.4", "82.9"],
    ]
    for key, _, _, hu in t4:
        row = next(x for x in t3 if x[0] == key.split()[-1])
        assert max(float(v) for v in row[1:] if v) == float(hu)
    assert next(x for x in t3 if x[0] == "12")[2:7] == ["41.0", "", "", "", "37.3"]
    body = text(root.find("body"))
    for t in [
        "41.0 HU",
        "approximately 43 months",
        "we did not perform that analysis",
        "13 out of 42",
        "194 months",
        "40.5 months",
        "pulmonary metastases at the time of presentation",
    ]:
        assert t in body, t
    assert "pulmonary and pleural metastases" in text(root.getroot())
    assert (
        js("update")["message"]["total-results"]
        == js("correction")["message"]["total-results"]
        == 0
    )
    assert not next(
        x
        for x in doc("pm2").iter("PubmedArticle")
        if x.findtext(".//PMID") == "25177237"
    ).findall(".//CommentsCorrections")
    assert {x["id"] for x in citing} == {
        x["id"] for x in js("ep2")["citationList"]["citation"]
    }
    assert {x["id"] for x in citing if x["indexed_by"] == "both"} == {
        x.text for x in doc("elink").findall(".//Link/Id")
    }
    for x in citing:
        if x["access"] == "article":
            assert any(
                "kapoor" in text(w).lower() and "extraskeletal" in text(w).lower()
                for w in doc(x["id"]).iter("ref")
            ), x
    bal = [
        " ".join(text(x).split())
        for x in doc("27591381").iter("tr")
        if "Kapoor" in text(x)
    ]
    assert len(bal) == 3
    bpdf = " ".join(pdf("balpdf").split())
    for a in bal:
        assert a in bpdf, a
    assert "54 29–73" in bal[0] and "13 9.3" in bal[1] and "13 12 40.5" in bal[2]
    assert "11 out of 16 (68.9%)" in (d / "39256245").read_text()
    assert "11 out of 16 (68.9%)" in text(doc("cohort2").getroot())
    assert "100% at 5 years and 88% at 10 years" in text(doc("pm2").getroot())


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print(
    len(claims),
    "comparisons, 13 case rows, two follow-up sensitivity checks and 21 citation records",
)
