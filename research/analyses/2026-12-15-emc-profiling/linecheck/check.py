"""Check marginal allocations, model precision and a synthetic alternative risk set."""

import csv
import hashlib
import json
import math as m
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path
from statistics import NormalDist
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
z = NormalDist().inv_cdf(0.975)


def text(e):
    return " ".join(" ".join(e.itertext()).split())


def raw(folder):
    receipts = json.loads((here / "sources.json").read_text())
    for k, v in receipts.items():
        if v.get("status") == 200:
            assert hashlib.sha256((folder / k).read_bytes()).hexdigest() == v["sha256"]
    assert receipts["pad3341725doc"]["sha256"] == receipts["PMC7308468pdf"]["sha256"]
    x = ET.parse(folder / "PMC7308468")
    body = text(x.find("body"))
    for phrase in (
        "Lung 23 (88%)",
        "lung (22 patients)",
        "Molecular analysis was performed in 23 patients",
        "4 patients received doxorubicin alone and 7 patients received a combination regimen",
        "For 10 evaluable patients treated in first-line setting, best response was partial response in one case and stable disease in five cases",
        "Twenty patients received chemotherapy for metastatic disease",
        "20 patients have died",
        "Metastatic Sites (n. 26)",
        "Mixed 6.665 (1.779–24.970) 0.005",
        "Palliative chemotherapy No Reference Yes 3.856 (1.349–11.020) 0.012",
        "72 vs. 81 months",
    ):
        assert phrase in body, phrase
    review = text(ET.parse(folder / "PMC12504171").find("body"))
    assert (
        "In a 2020 multi-institution trial" in review
        and "overall first-line disease control rate was 50%" in review
    )
    assert len(ET.parse(folder / "pmcfiles").findall("{*}Contents")) == 8
    assert len(ET.parse(folder / "puba").findall("PubmedArticle")) == 2
    n = len(
        [
            r
            for r in ET.parse(folder / "PMC7175964").findall(".//tr")
            if "extraskeletal myxoid chondrosarcoma" in text(r).lower()
        ]
    )
    assert n == 14
    print("Source hashes, primary counts, review and repository PDF match.")


def first_line():
    # Partition 11 treated into recorded partial, stable, other evaluable and unevaluated.
    classes = [1, 5, 4, 1]
    for label, size in [("lung22", 22), ("lung23", 23), ("combination", 7)]:
        feasible = []
        for x in product(*(range(n + 1) for n in classes)):
            if label == "combination":
                if sum(x) != size:
                    continue
            elif not 0 <= size - sum(x) <= 26 - 11:
                continue
            a, b, c, _d = x
            feasible.append((a, b, a + b, a + b + c, Fraction(a + b, a + b + c)))
        bounds = [(min(q), max(q)) for q in zip(*feasible, strict=True)]
        assert bounds[:4] == [
            (0, 1),
            (2 if size == 23 else 1, 5),
            (3 if size == 23 else 2, 6),
            (7 if size == 23 else 6, 7 if size == 7 else 10),
        ]
        assert bounds[4] == (
            Fraction(3, 7) if size == 23 else Fraction(1, 3),
            Fraction(6, 7) if size == 23 else 1,
        )
        print(label, "PR, SD, control, assessable and fraction", bounds)


def model():
    v = (m.log(24.9705 / 1.7785) / (2 * z)) ** 2
    assert m.ceil(1 / v) == 3
    max_deaths = 20 - m.ceil(1 / v)
    information = (2 * z / m.log(11.0205 / 1.3485)) ** 2

    def bound(d, controls):
        total = 0.0
        for remaining in range(1, d + 1):
            k = max(0, remaining - controls)
            p = max(0.5, 3.8555 * k / (3.8555 * k + controls))
            total += p * (1 - p)
        return total

    limits = [bound(i, 6) for i in range(1, max_deaths + 1)]
    assert max(limits) < information < bound(max_deaths + 1, 6)
    assert max(limits) < information < bound(max_deaths, 7)
    print(
        "Variance ceiling, metastatic death ceiling, information available and required",
        v,
        max_deaths,
        max(limits),
        information,
    )
    print("Sensitivity, 18 deaths or 7 untreated:", bound(18, 6), bound(17, 7))


def example():
    # Hypothetical 59-person risk sets, 20 ordered deaths without ties. No individual records.
    data = [
        list(map(int, r)) for r in list(csv.reader((here / "synthetic.csv").open()))[1:]
    ]
    assert len(data) == 20 and data[0][1:3] == [20, 39]
    prev = (20, 39)
    for i, (j, a, b, f) in enumerate(data, 1):
        assert j == i and f in (0, 1) and f <= a <= prev[0] and 1 - f <= b <= prev[1]
        prev = a - f, b - (1 - f)

    def score(hr):
        ps = [hr * a / (hr * a + b) for _, a, b, f in data]
        return sum(r[3] for r in data) - sum(ps), sum(p * (1 - p) for p in ps)

    lo, hi = 1, 10
    for _ in range(80):
        hr = (lo + hi) / 2
        if score(hr)[0] > 0:
            lo = hr
        else:
            hi = hr
    width = z / m.sqrt(score(hr)[1])
    p = m.erfc(m.log(hr) * z / width / m.sqrt(2))
    rounded = [round(v, 3) for v in (hr, hr * m.exp(-width), hr * m.exp(width), p)]
    assert rounded == [3.856, 1.349, 11.020, 0.012]
    u, i = score(1)
    print(
        "Synthetic example only, HR, limits, p",
        rounded,
        "separate log-rank p",
        m.erfc(abs(u) / m.sqrt(2 * i)),
    )


if __name__ == "__main__":
    first_line()
    model()
    example()
    if len(sys.argv) > 1:
        raw(Path(sys.argv[1]))
