"""Screen all possible early event counts. Challenge with synthetic label assignments."""

import csv
import hashlib
import json
import sys
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import erfc, sqrt
from pathlib import Path

here = Path(__file__).resolve().parent
with (here / "ranks.csv").open() as f:
    rows = list(csv.DictReader(f))
assert [int(r["rank"]) for r in rows] == list(range(1, 50))
groups = {i: r["subtype"] for i, r in enumerate(rows, 1)}
lost = {i for i, r in enumerate(rows, 1) if int(r["arrow"])}
emc = {i for i, g in groups.items() if g == "EMC"}
allr = set(groups)
assert emc == {4, 8, 9, 14}
assert len(lost) == 12


@cache
def seq(e, c):
    return [
        tuple(i not in idxs for i in range(e + c))
        for idxs in combinations(range(e + c), c)
    ]


@cache
def km(n, w):
    s = F(1)
    for i, e in enumerate(w):
        if e:
            s *= F(n - i - 1, n - i)
    return s


def pct(x):
    return int(x * 100 + F(1, 2))


def counts():
    # All permitted early censor orderings. No requirement to match each position.
    for r in rows:
        x = int(r["x"])
        t = [
            25 * (x + i - 36 - j) / (961 + k - j)
            for i, j, k in product((-3, 3), repeat=3)
        ]
        rank = int(r["rank"])
        assert (
            max(t) < 6
            if rank > 22
            else min(t) > 6
            if rank < 22
            else min(t) < 6 < max(t)
        )
    assert len(set(range(23, 50)) & lost) == 2 and 22 not in lost
    possible = {e for e in range(48) if any(pct(km(49, w)) == 48 for w in seq(e, 2))}
    assert possible == {25}
    cases = []
    for n in range(8, 12):
        for j in range(4):  # even four events without censoring leave <=7/11
            for c in range(3):
                a = [w for w in seq(j, c) if pct(km(n, w)) == 73]
                b = [w for w in seq(25 - j, 2 - c) if pct(km(49 - n, w)) == 41]
                for u, v in product(a, b):
                    cases.append((n, j, c, u, v))
    assert {(n, j, c, u) for n, j, c, u, v in cases} == {
        (11, 3, 0, (1, 1, 1)),
        (11, 3, 1, (1, 1, 1, 0)),
    }
    offsets = []
    for h in range(5):
        p = {km(11 - h, u) for n, j, c, u, v in cases}
        q = {km(38 - (4 - h), v) for n, j, c, u, v in cases}
        assert p == {F(8 - h, 11 - h)}
        offsets.append(min(p) - max(q))
    assert min(offsets) > F(15, 100)
    print(
        "Minimum gap excluding all four EMC cases in relaxed enumeration:",
        round(100 * float(min(offsets)), 2),
        "points",
    )


def pfs(g):
    a = sorted(g, reverse=True)
    m = next(
        i
        for k, i in enumerate(a)
        if km(len(g), tuple(j not in lost for j in a[: k + 1])) <= F(1, 2)
    )
    return pct(km(len(g), tuple(i not in lost for i in a if i > 22))), round(
        float(rows[m - 1]["month_with_shift"]), 1
    )


def score(exposed, pop):
    u = v = F(0)
    for i in sorted(pop - lost):
        risk = {j for j in pop if j <= i}
        p = F(len(risk & exposed), len(risk))
        u += int(i in exposed) - p
        v += p * (1 - p)
    return float(u), float(v)


def witness(exposed):
    assert len(exposed) == 11 and 9 in exposed
    assert pfs(exposed) == (73, 15.5) and pfs(allr - exposed) == (41, 4.4)
    u, v = score(exposed, allr)
    p = erfc(abs(u) / sqrt(2 * v))
    assert round(p, 2) == 0.27
    strata = [
        {i for i, g in groups.items() if g == k} for k in sorted(set(groups.values()))
    ]
    assert len(strata) == 8 and all(pop & exposed and pop - exposed for pop in strata)
    within = sum(score(exposed, pop)[0] for pop in strata)
    print(
        "Synthetic illustration. Log-rank p, observed minus expected overall and within diagnoses",
        round(p, 5),
        round(u, 4),
        round(within, 4),
    )
    assert u < 0
    return within


def evidence(raw):
    import numpy as np
    import pymupdf
    from lxml import etree

    for k, s in json.loads((here / "sources.json").read_text()).items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == s["sha256"]
    body = " ".join(
        " ".join(etree.parse(raw / "trial.xml").find("body").itertext()).split()
    )
    for s in [
        "15.5 (4.3 to 26.7) 73 (59 to 86)",
        "4.4 (2.6 to 6.2) 41 (33 to 49)",
        "Previous antiangiogenic 0.27",
        "10 (19) 2 0 1 (2)",
        "48% (95% CI 41 to 55)",
        "per-protocol population consisted of 49 patients",
    ]:
        assert s in body, s
    with pymupdf.open(raw / "trial.pdf") as d:
        p = pymupdf.Pixmap(d, d[5].get_images()[1][0])
        a = np.frombuffer(p.samples, dtype=np.uint8).reshape(649, 1033, 3).astype(int)
    colors = a[436:570:19, 779].copy()
    colors[7] = [255, 0, 0]
    keys = ["UPS", "EMC", "ASPS", "SFT", "ES", "CCS", "SS", "ANG"]
    with (raw / "bars.csv").open() as f:
        old = list(csv.DictReader(f))
    assert len(old) == len(rows)
    for b, r in zip(old, rows):
        y, x = int(r["y"]), int(r["x"])
        assert (
            abs(y - int(b["center_y"])) <= 1
            and abs(x - int(b["last_x"])) <= 1
            and r["arrow"] == b["arrow"]
        )
        for k in [42, 44]:
            assert np.max(abs(a[y, k] - colors[keys.index(r["subtype"])])) <= 20
        assert round((x - 35) * 25 / 961, 3) == float(r["month_with_shift"])


if __name__ == "__main__":
    counts()
    assert witness({3, 5, 6, 7, 9, 11, 14, 20, 28, 37, 44}) < 0
    assert witness({3, 4, 7, 8, 9, 17, 18, 20, 42, 44, 46}) > 0
    if len(sys.argv) > 1:
        evidence(Path(sys.argv[1]))
