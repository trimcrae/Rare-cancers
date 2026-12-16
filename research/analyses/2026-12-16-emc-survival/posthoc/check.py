"""Reconstruct aggregate PFS constraints. Bars are approximate durations, not patient records."""

import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from itertools import combinations, groupby
from math import exp, log, sqrt
from pathlib import Path
from statistics import NormalDist

import numpy as np
from scipy.stats import binomtest, chi2, chi2_contingency, fisher_exact

here = Path(__file__).resolve().parent


def read(f):
    with (here / f).open() as fp:
        return list(csv.DictReader(fp))


bars = read("bars.csv")
right = {int(r["order"]): int(r["right"]) for r in bars}
order = sorted(right, key=right.get)


def duration(i):
    return (right[i] - 658.5) / 59.09


def group(tag):
    return [int(r["order"]) for r in bars if r["type"] == tag]


def pct(v):
    return [round(100 * x, 1) for x in v]


# Columns and dark-row centers in the upper 1101x611 Kaplan-Meier panel.
samples = [
    (143, 10.5),
    (169, 107.5),
    (197, 163.5),
    (203, 178.5),
    (211, 207),
    (237, 222),
    (254, 237),
    (268, 250.5),
    (284, 280.5),
    (343, 294.5),
    (367, 309.5),
    (389, 324.5),
    (404, 338),
    (438, 353),
    (481, 372),
    (610, 391.5),
    (719, 409),
    (738, 428),
]
z = NormalDist().inv_cdf(0.975)


def ci(s, v):
    return [s] + [exp(-exp(log(-log(s)) + d * z * sqrt(v) / log(s))) for d in (-1, 1)]


def stats(n, leave, cens):
    s = 1
    v = 0
    for k in range(n, n - leave, -1):
        if k not in cens:
            s *= 1 - 1 / k
            v += 1 / k / (k - 1)
    return ci(s, v)


def logrank(groups, cens):
    # Compare three histology groups at event times. Tied failures use hypergeometric covariance.
    o = {i: g for g, ids in enumerate(groups) for i in ids}
    n = len(groups)
    p = np.zeros(n)
    cov = np.zeros((n, n))
    r = np.array([len(g) for g in groups])
    for _, grp in groupby([i for i in order if i in o], key=right.get):
        f = list(grp)
        c = np.bincount([o[i] for i in f if i not in cens], minlength=n)
        a = sum(c)
        if r.sum() > 1:
            pr = r / sum(r)
            p += c - a * pr
            cov += (np.diag(pr) - np.outer(pr, pr)) * a * (sum(r) - a) / (sum(r) - 1)
        r -= np.bincount([o[i] for i in f], minlength=n)
    return chi2.sf(p[:-1] @ np.linalg.inv(cov[:-1, :-1]) @ p[:-1], n - 1)


def candidates():
    # Work at interior plateau samples. Avoid selecting between nearby endpoints.
    options = [(1.0, frozenset())]
    start = 0
    for x, y in samples:
        ts = (x - 134) / 39
        end = sum(duration(i) < ts for i in order)
        ids = order[start:end]
        new = []
        for s, cs in options:
            for j in range(min(len(ids), 5 - len(cs)) + 1):
                for subset in combinations(ids, j):
                    a = s
                    for t, i in enumerate(ids):
                        if i not in subset:
                            a *= 1 - 1 / (34 - start - t)
                    if abs((484 - 473.5 * a) - y) <= 2.5:
                        new.append((a, cs.union(subset)))
        options = new
        start = end
    return {cs for s, cs in options}


def calc():
    assert len(bars) == len(right) == 34
    ledger = read("checks.csv")
    assert [r["id"] for r in ledger] == [f"posthoc-{i:02}" for i in range(1, 34)]
    assert [sum(duration(i) >= t for i in order) for t in range(0, 25, 3)] == [
        34,
        17,
        12,
        6,
        5,
        4,
        3,
        3,
        3,
    ]
    emc = group("EMC")
    for offset in (-3, 3):
        assert all(
            a < duration(i) + offset / 59.09 < b
            for a, b, i in zip([1.7, 6.3, 8.4], [1.95, 6.55, 8.6], emc, strict=True)
        )
    assert [r["type"] for r in bars if r["flag"]] == ["SFT", "DSRCT", "ASPS"]
    assert all(duration(int(r["order"])) > 14 for r in bars if r["flag"])
    cs = candidates()
    print("Admissible pre-tail censoring patterns by bar number", cs)
    assert len(cs) == 6
    cs = {
        s
        for s in cs
        if round(logrank([group(k) for k in ("SFT", "DSRCT", "ASPS")], s), 4) == 0.9358
    }
    assert cs == {frozenset([3, 8, 26])}
    # The last three bars reach the right edge. Two of these must be censored for five censorings in total.
    for subset in cs:
        assert [i for i in subset if duration(i) < 6] == [3]
        for pair in combinations(order[-3:], 2):
            c = set(subset) | set(pair)
            assert 34 - len(c) == 29
            assert (
                round(logrank([group(k) for k in ("SFT", "DSRCT", "ASPS")], c), 4)
                == 0.9358
            )
            med = next(
                duration(i)
                for j, i in enumerate(order)
                if j < 25
                and stats(
                    34, j + 1, [35 - k for k, x in enumerate(order, 1) if x in c]
                )[0]
                <= 0.5
            )
            assert round(med, 1) == 3.3
    assert order[11] == 3 and group("SFT")[2] == 3
    assert pct(stats(34, 22, [23])) == [36.9, 21, 52.9]
    assert pct(stats(10, 6, [8])) == [45.7, 14.3, 73]
    assert pct(stats(3, 2, [])) == [33.3, 0.9, 77.4]
    assert round(sum(duration(i) for i in group("ASPS")) / 2, 1) == 11.2
    # At the first of two observed ASPS failures a K-M step reaches 0.5, exactly.
    for k, best in [("DSRCT", 4.9), ("SFT", 5.7)]:
        ids = group(k)
        med = next(
            duration(i)
            for j, i in enumerate(ids)
            if stats(len(ids), j + 1, [8] if k == "SFT" else [])[0] <= 0.5
        )
        assert round(med, 1) == best
    assert sum(duration(i) >= 6 for i in emc) == 2
    # One feasible response grouping for six-month PFS only, no patient assignments.
    assert pct(stats(11, 4, [])) == [63.6, 29.7, 84.5]
    assert pct(stats(19, 17, [10])) == [11.7, 2, 30.9]
    assert 11 + 19 + 3 == 33 and 34 - 33 == 1
    print("EMC bar lengths", [round(duration(i), 2) for i in emc])
    print(
        "Full PFS and complementary log-log limits at six months", stats(34, 22, [23])
    )
    # Table 1 histologies in Table 2 order with DFSP appended. No changes in names assumed.
    n = [11, 5, 4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
    response = [1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0]
    stable = [4, 3, 1, 2, 0, 0, 0, 1, 0, 0, 1]
    pd = [6, 2, 3, 1, 2, 2, 2, 0, 1, 1, 0]
    assert (
        sum(n) == 36
        and sum(n[:-1]) == 35
        and sum(n[i] for i in [1, 3, 4, 5, 6, 7, 8, 9, 10]) == 20
    )
    assert [a + b + c for a, b, c in zip(response, stable, pd, strict=True)] == n[:-1]
    assert [sum(x) for x in (response, stable, pd)] == [3, 12, 20]
    assert pct([3 / 35, 15 / 35, 2 / 3, 1 / 3, 3 / 36, 3 / 35]) == [
        8.6,
        42.9,
        66.7,
        33.3,
        8.3,
        8.6,
    ]

    def logit(k, n):
        return pct(
            [
                1 / (1 + exp(log((n - k) / k) + side * z * sqrt(1 / k + 1 / (n - k))))
                for side in [1, -1]
            ]
        )

    assert logit(3, 35) == [2.8, 23.4] and logit(15, 35) == [27.7, 59.4]
    assert pct([9 / 36, 6 / 9, 2 / 9, 6 / 36, 2 / 36]) == [25, 66.7, 22.2, 16.7, 5.6]
    assert 11 + 4 + 1 == 16 and 18 + 12 == 30 and 23 + 5 + 8 == 36
    # Possible lung and bone allocations for 35 metastatic patients and mutually exclusive single-site counts.
    fits = []
    for triple in range(11):
        for lb in range(11):
            lo = 22 - 4 - triple - lb
            bo = 10 - 2 - triple - lb
            if (
                min(lo, bo) >= 0
                and 10 + lo + bo + triple == 26
                and 16 + lb + lo + bo + triple == 35
            ):
                fits.append((lb, lo, bo, triple))
    assert fits == [(3, 11, 1, 4)]
    # Parent overall response. Sensitivity for missing cases, binary unadjusted comparison only.
    assert sum([7, 63, 169, 253, 20]) == 512
    assert pct([70 / 512, 239 / 512, 70 / 492, 239 / 492]) == [13.7, 46.7, 14.2, 48.6]
    assert 67 + 406 + 36 + 3 == 512 and 406 + 36 == 442
    assert pct([442 / 512, 226 / 442, 304 / 512]) == [86.3, 51.1, 59.4]
    assert pct([290 / 465, 290 / 464]) == [62.4, 62.5]
    assert pct([x / 290 for x in (72, 56, 41, 37, 23, 18)]) == [
        24.8,
        19.3,
        14.1,
        12.8,
        7.9,
        6.2,
    ]
    for k in (70, 239):
        given = {70: [11.2, 17.2], 239: [43.2, 51.9]}[k]
        assert logit(k, 512) != given
        for method in ("exact", "wilson"):
            assert pct(binomtest(k, 512).proportion_ci(method=method)) != given
    feasible = []
    for missing in range(21):
        for i in range(missing + 1):
            a = 348 - i
            b = 164 - (missing - i)
            for h in range(71):
                if pct([h / a, (70 - h) / b]) == [16.6, 9.0]:
                    feasible.append((missing, h, a, 70 - h, b))
    print("Parent binary splits", feasible)
    assert [f for f in feasible if f[0] in (0, 20)] == [(20, 56, 337, 14, 155)]
    for _, h, a, l, b in feasible:
        t = [[h, a - h], [l, b - l]]
        assert (
            chi2_contingency(t, correction=False).pvalue > 0.01
            and fisher_exact(t).pvalue > 0.01
        )
    assert round(fisher_exact([[56, 281], [14, 141]]).pvalue, 4) == 0.0263
    assert round(100 * (1 - 0.87)) == 13 and round(100 * (1 - 0.93)) == 7


calc()


def archive(d):
    from PIL import Image

    book = json.loads((here / "sources.json").read_text())
    for name, m in book["files"].items():
        if "sha256" in m:
            assert hashlib.sha256((d / name).read_bytes()).hexdigest() == m["sha256"], (
                name
            )

    def xml(n):
        return ET.parse(d / n)

    def words(n):
        return " ".join(" ".join(n.itertext()).split())

    def load(n):
        return json.loads((d / n).read_text())

    def extract(n):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(d / n), "-"]
        ).decode()

    a = xml("PMC9780071")
    assert "10.3389/fonc.2022.1042479" in words(a.getroot())
    assert len(a.findall(".//table-wrap")) == 3
    table = list(a.iter("table-wrap"))
    assert "EMC – 2 (66.7%) 2 (66.7%) 1 (33.3%) 3 (8.6%)" in words(table[1])
    assert all(
        k in words(table[2])
        for k in [
            "patients with objective response",
            "45.7% (14.3-73)",
            "33.3% (9.0-77.4)",
            "0.9358",
        ]
    )
    assert all(
        k in words(table[0])
        for k in ["Lung metastases 22", "Bone metastases 10", "Other metastases 26"]
    )
    for n in ["PMC9780071", "parent"]:
        assert "NCT02793050" in words(xml(n).getroot())
    assert load("ct")["protocolSection"]["designModule"]["enrollmentInfo"] == {
        "count": 510,
        "type": "ACTUAL",
    }
    assert "59.4% of whom received prior anthracycline" in words(
        xml("parent").find("body")
    )
    assert "16.6%" in extract("ppdf") and "9.0%" in extract("ppdf")
    assert "36.9% (21-51.9)" in extract("pdf")
    assert all(
        t in extract("sup")
        for t in [
            "Extraskeletal myxoid chondrosarcoma",
            "Extra skeletal mesenchymal chondrosarcoma",
            "Myxoid chondrosarcoma",
        ]
    )
    assert "0.93" in words(xml("patel").find("body"))
    assert "0.87" in (d / "demetri").read_text()
    assert "0.93" in words(xml("PMC10699832").find("body"))
    assert (
        len(load("cit3")["citationList"]["citation"]) == 7
        and len(load("s2")["citations"]) == 7
    )
    for report in ["PMC10699832", "PMC11368780", "PMC13255668", "PMC11896019"]:
        assert "1042479" in words(xml(report).getroot())
    assert "1042479" in extract("polpdf")
    for idx in ["updates", "pup", "derr"]:
        assert load(idx)["message"]["total-results"] == 0
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder) / "fig"
        subprocess.run(
            ["pdfimages", "-f", "6", "-l", "6", "-png", str(d / "pdf"), str(out)],
            check=True,
        )
        w = np.asarray(Image.open(str(out) + "-000.png").convert("RGB")).min(axis=2)
        km = np.asarray(Image.open(str(out) + "-001.png").convert("L"))
        assert w.shape == (1425, 2572) and km.shape == (611, 1101)

        def runs(x):
            a = np.flatnonzero(x)
            return [(r[0], r[-1]) for r in np.split(a, np.where(np.diff(a) > 1)[0] + 1)]

        lines = runs(w[6:1330, 678] < 230)
        ticks = runs(w[1339, :] < 180)[1:]
        assert len(ticks) == 33 and all(
            abs((a + b) / 2 - 657.5 - 59.09 * i) <= 1.5
            for i, (a, b) in enumerate(ticks)
        )
        for r, (a, b) in zip(bars, lines, strict=True):
            y = (a + b) // 2 + 6
            assert int(r["row"]) == y
            assert int(r["right"]) == np.flatnonzero(w[y, 660:] < 150)[-1] + 660
        for x, y in samples:
            assert abs(float(np.flatnonzero(km[:479, x] < 127).mean()) - y) < 1
    print(
        "Source identity, table text, 34 plotted bars, axis ticks and 18 survival plateau samples verified"
    )


if len(sys.argv) > 1:
    archive(Path(sys.argv[1]))
