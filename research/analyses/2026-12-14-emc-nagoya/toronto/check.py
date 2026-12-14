"""Run offline with Python 3.10+. Optional argument: directory of cached sources."""

import hashlib
import json
import re
import sys
from itertools import product
from math import comb, erfc, exp, log, prod, sqrt
from pathlib import Path
from xml.etree import ElementTree

# Derived event groups from Table 2, in months from surgery.
# Column order: preop nodes, preop lung, postop lung month, other postop month.
rows = (
    [(1, 0, 0, 0)] * 2
    + [(1, 0, 14, 0), (1, 0, 23, 117)]
    + [(0, 1, 0, 0)] * 3
    + [(0, 0, 128, 128), (0, 0, 14, 0), (0, 0, 61, 0)]
)
base = Path(__file__).resolve().parent
sources = json.loads((base / "sources.json").read_text())


def exact(groups, k):
    """Probability-ordered two-sided exact test, conditional on both margins."""
    possibilities = product(*(range(min(k, m) + 1) for m in groups))
    weights = {
        x: prod(comb(m, v) for m, v in zip(groups, x))
        for x in possibilities
        if sum(x) == k
    }
    den = comb(sum(groups), k)
    assert sum(weights.values()) == den
    return {
        x: sum(z for z in weights.values() if z <= w) / den for x, w in weights.items()
    }


def likelihood(groups, counts):
    """Asymptotic likelihood ratio test for 2, 3 or 5 groups."""
    n = sum(groups)
    k = sum(counts)
    z = sum(
        v * log(v * n / (h * m))
        for m, a in zip(groups, counts)
        for v, h in [(a, k), (m - a, n - k)]
        if v
    )
    # Upper tails for chi-square with 1, 2 and 4 degrees of freedom at 2*z.
    return {2: erfc(sqrt(max(z, 0))), 3: exp(-z), 5: exp(-z) * (1 + z)}[len(groups)]


def sensitivity():
    for groups, target, matches in [
        ((6, 28), 0.035, [((4, 6), 0.03470585)]),
        ((6, 18, 10), 0.035, []),
        ((39, 3, 2), 0.558, []),
        ((3, 41), 0.558, []),
        ((9, 35), 0.413, []),
        ((39, 4, 1), 1.0, []),
        ((27, 15, 2), 0.415, []),
        ((8, 36), 0.656, []),
        ((16, 28), 1.0, []),
        ((25, 5, 1, 2, 2), 0.084, [((10, 0, 0, 0, 0), 0.08356472)]),
    ]:
        outcomes = range(1, 11) if sum(groups) < 44 else [10]
        fits = [
            (x, round(p, 8))
            for k in outcomes
            for x in exact(groups, k)
            if round((p := likelihood(groups, x)), 3) == target
        ]
        assert fits == matches, (groups, fits)
    print(
        "Likelihood ratio test: one binary match, no matches on seven complete MRI margins."
    )


def audit():
    assert 61 - (3 + 6 + 1) - (4 + 3) == 44
    assert len(rows) == 10 and all(any(x) for x in rows)
    assert tuple(sum(bool(v) for v in col) for col in zip(*rows)) == (4, 3, 5, 2)
    assert not any(b and (a or c) for a, b, c, d in rows)
    assert sorted(c for a, b, c, d in rows if a and c) == [14, 23]
    assert sorted(c for a, b, c, d in rows if not (a or b) and c) == [14, 61, 128]
    assert sorted((c, d) for a, b, c, d in rows if d) == [(23, 117), (128, 128)]
    assert [
        m
        for m in range(29)
        if [round(100 * z / 34) for z in (6, m, 28 - m)] == [18, 53, 29]
    ] == [18]
    tests = []
    three = []
    for k in range(1, 11):
        for (x, y), p in exact((6, 28), k).items():
            ps = [p]
            for penalty in (0, 17):
                chi2 = (
                    34
                    * max(0, abs(x * 34 - k * 6) - penalty) ** 2
                    / (6 * 28 * k * (34 - k))
                )
                ps.append(erfc(sqrt(chi2 / 2)))
            assert all(round(z, 3) != 0.035 for z in ps)
            tests.append((x, y, p))
        three.extend(
            (x, round(p, 8))
            for x, p in exact((6, 18, 10), k).items()
            if round(p, 3) == 0.035
        )
    assert len(tests) == 55 and three == [((3, 6, 0), 0.03475501)]
    for m, target, expected in [
        (3, 0.558, [(43, 3, 1)]),
        (5, 0.558, [(43, 4, 0)]),
        (2, 0.415, [(43, 2, 1)]),
        (9, 0.413, [(43, 9, 3)]),
        (8, 0.656, [(43, 7, 2), (43, 8, 1)]),
    ]:
        fits = []
        for n in [42, 43, 44]:
            for size in range(m - (44 - n), m + 1):
                for (v, w), p in exact((size, n - size), 10).items():
                    if round(p, 3) == target:
                        fits.append((n, size, v))
        assert fits == expected
    print(
        "10 patients with spread, 8 lung, 5 postoperative (2 with prior nodes). 55 binary tables, 0 Fisher or Pearson matches. Three categories:",
        three,
    )


def cached(d):
    from lxml import html

    for key, m in sources.items():
        if "sha256" in m:
            assert hashlib.sha256((d / key).read_bytes()).hexdigest() == m["sha256"], (
                key
            )

    def page(key):
        return html.parse(str(d / key), html.HTMLParser(encoding="utf-8"))

    def text(node):
        return " ".join("".join(node.itertext()).split())

    def table(key):
        return [[text(cell) for cell in row] for row in page(key).xpath("//tr")]

    assert table("t1")[0] == ["Patients", "N = 44"]
    r = table("t2")
    assert r[0][1:] == ["Pre-operative", "Post-operative (*)"]
    assert r[1] == ["Nodal", "Lung", "Lung", "Other soft tissue"]

    def months(s):
        return int(re.search(r"(\d+) m", s)[1]) if s else 0

    assert [
        (int(a == "+"), int(b == "+"), months(c), months(e)) for _, a, b, c, e in r[2:]
    ] == rows
    a = table("t3")
    assert a[7][-2:] == ["82% (28/34)", "P = 0.035"] and a[8][-1] == "18% (6/34)"
    assert a[5][-1] == "P = 0.558" and a[6][-1] == "7% (3/44)"
    assert a[10][-2:] == ["20% (9/44)", "P = 0.413"]
    assert a[15][-1] == "P = 0.656" and a[16][-1] == "18% (8/44)"
    # Every remaining discrete margin used by the likelihood checks.
    for i, v in [
        (2, 39),
        (3, 3),
        (4, 2),
        (11, 4),
        (12, 1),
        (13, 15),
        (14, 2),
        (17, 28),
        (18, 16),
        (19, 25),
        (20, 5),
        (21, 1),
        (22, 2),
        (23, 2),
    ]:
        assert f"({v}/{44 if i < 19 else 35})" in " ".join(a[i])
    assert [a[i][-1] for i in [2, 11, 13, 17, 19]] == [
        "P = " + p for p in ["0.558", "1.000", "0.415", "1.000", "0.084"]
    ]
    for key in ["crossbook", "crossconf"]:
        items = json.loads((d / key).read_bytes())["message"]["items"]
        assert len(items) == 100
        hits = [
            v.get("DOI")
            for v in items
            if "ashburner" in str(v.get("author")).lower()
            and "chondrosarcoma" in str(v.get("title")).lower()
        ]
        assert hits == (["10.1007/s00256-025-05050-w"] if key == "crossbook" else [])
    for n, need in [
        ("f2", ["42 patients", "surgical resection"]),
        ("f6", ["sparse", "nodal metastatic disease"]),
        ("f8", ["mixed", "nodal metastasis", "initial clinical presentation"]),
    ]:
        assert all(s in text(page(n).find(".//main")) for s in need)
    assert len(ElementTree.parse(d / "articles").findall("PubmedArticle")) == 23
    print("Cached hashes and published event cells, MRI margins and captions verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O.")
    assert all(
        m["checked"].startswith("2026-12-14")
        and ("error" in m or len(m["sha256"]) == 64)
        for m in sources.values()
    )
    audit()
    sensitivity()
    if len(sys.argv) > 1:
        cached(Path(sys.argv[1]))
