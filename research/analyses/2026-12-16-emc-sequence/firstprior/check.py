"""Conditional arithmetic and synthetic examples for prior systemic treatment."""

import csv
import hashlib
import json
import re
import sys
from fractions import Fraction as F
from itertools import product
from math import erfc, sqrt
from pathlib import Path
from zipfile import ZipFile

here = Path(__file__).parent
with (here / "bars.csv").open() as f:
    b = {
        int(i): (int(y), int(x), int(c), int(e))
        for i, y, x, c, e in list(csv.reader(f))[1:]
    }
assert set(b) == set(range(1, 50))
emc = {i for i in b if b[i][3]}
assert emc == {4, 8, 9, 14}


def pct(s):
    return int(100 * s + F(1, 2))


def time(i, d=0, l=0, r=0):
    return F(25 * (b[i][1] + d - 36 - l), 961 + r - l)


for i in b:
    early = {time(i, d, l, r) <= 6 for d, l, r in product((-3, 3), repeat=3)}
    assert early == ({True} if i >= 23 else ({True, False} if i == 22 else {False}))
assert {i for i in b if b[i][2] and time(i) <= 6} == {27, 29}


# Two censorings precede six months. Without one, a subgroup has
# an ordinary integer proportion, impossible for each printed rate.
def candidate(n, target):
    assert not any(pct(F(k, n)) == target for k in range(n + 1))
    # With one censoring and e events before it, the successive
    # multipliers are (n-e)/n then r/(n-e-1), r still being followed.
    return {
        r
        for e in range(n - 1)
        for r in range(1, n - e)
        if pct(F(n - e, n) * F(r, n - e - 1)) == target
    }


results = {
    (n, x, y)
    for n in range(21, 25)
    for x in candidate(n, 47)
    for y in candidate(49 - n, 49)
}
assert results == {(21, 9, 13), (23, 10, 12)}
# Of 24 with >1 line, 21 or 23 remain. Of 21 with exactly one, 0..2 excluded.
totals = {(n, n + 21 - z) for n, _, _ in results for z in range(4 - (24 - n))}
assert totals == {(21, 42), (23, 42), (23, 43), (23, 44)}
assert [(k, n) for n in range(42, 46) for k in range(n + 1) if pct(F(k, n)) == 31] == [
    (13, 42),
    (14, 45),
]


def assess(group):
    r = len(group)
    s = F(1)
    median = None
    exp = obs = var = 0
    for i in range(49, 0, -1):
        if not b[i][2]:
            exp += r / i
            obs += i in group
            var += r / i * (1 - r / i)
            if i in group:
                s *= F(r - 1, r)
                if s <= F(1, 2) and median is None:
                    median = i
        r -= i in group
        if i == 23:
            six = pct(s)
    return (
        six,
        round(float(time(median, 1)), 1),
        round(erfc(abs(obs - exp) / sqrt(2 * var)), 2),
    )


# Illustrative allocations chosen to fit printed summaries. No participant records.
examples = [
    [5, 11, 12, 15, 16, 18, 19, 21, 22, 28, 29, 30, 32, 33, 35, 39, 40, 43, 44, 45, 48],
    [4, 8, 9, 14, 15, 18, 20, 21, 22, 28, 29, 30, 32, 36, 39, 42, 43, 44, 45, 48, 49],
    [
        6,
        7,
        10,
        12,
        13,
        15,
        16,
        17,
        21,
        22,
        28,
        29,
        30,
        31,
        34,
        35,
        36,
        39,
        41,
        42,
        47,
        48,
        49,
    ],
    [
        4,
        6,
        7,
        8,
        9,
        10,
        14,
        18,
        20,
        22,
        28,
        29,
        30,
        33,
        36,
        37,
        39,
        42,
        43,
        45,
        46,
        47,
        49,
    ],
]
prior = {3, 5, 6, 9, 12, 16, 19, 22, 37, 40, 43}
assert assess(prior) == (73, 15.5, 0.27) and assess(set(b) - prior) == (41, 4.4, 0.27)
assert {(len(row), len(set(row) & emc)) for row in examples} == {
    (21, 0),
    (21, 4),
    (23, 0),
    (23, 4),
}
for row in examples:
    g = set(row)
    assert assess(g) == (47, 4.1, 0.28)
    assert assess(set(b) - g) == (49, 5.6, 0.28)
    for n, total in totals:
        if n == len(g):
            assert len(prior - g) <= total - n
print(
    "Prior lines ≥2 compatible counts",
    sorted(results),
    "prior systemic exposure counts",
    sorted(totals),
)


def verify(raw):
    import pymupdf
    from lxml import etree, html

    for k, m in json.loads((here / "sources.json").read_text()).items():
        if "sha256" in m:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"]

    def text(x):
        return " ".join(" ".join(x.itertext()).split())

    doc = etree.parse(raw / "trial.xml")
    body = text(doc.find("body"))
    for s in [
        "Previous lines 0.28 0.096",
        "0–1 5.6 (0.8 to 10.3) 49 (39 to 59)",
        ">1 4.1 (0.6 to 7.7) 47 (37 to 58)",
        "31% of patients exhibited GMI >1.33",
        "1.01 (0.04–26.82)",
        "0.7 (0.1–11.6)",
    ]:
        assert s in body, s
    with pymupdf.open(raw / "trial.pdf") as d:
        pic = pymupdf.Pixmap(d, d[5].get_images()[1][0])
        for y, x, c, em in b.values():
            color = pic.pixel(40, y)
            assert em == (color == pic.pixel(779, 455))
            assert x == next(
                z
                for z in range(739 if y > 425 else 994, 39, -1)
                if max(abs(v - w) for v, w in zip(pic.pixel(z, y), color, strict=True))
                < 12
            )
            assert bool(c) == all(
                pic.pixel(z, y)[0] < 110 for z in range(x + 4, x + 14)
            )
    for k, frags in [
        ("supplement.pdf", ["45 of 52", "24 of 52", "11 of 52"]),
        ("se0", ["31% of patients", "0.04–26.82"]),
    ]:
        with pymupdf.open(raw / k, filetype="pdf") as d:
            flat = " ".join(" ".join(p.get_text() for p in d).split())
            for w in frags:
                assert w in flat, w
    assert "81 (29%)" in text(html.parse(raw / "pmc4271084").getroot())
    assert "ratio of intrapatient successive TTPs" in text(
        etree.parse(raw / "pmc7917652").getroot()
    )
    for k in ["ep2", "o3"]:
        j = json.loads((raw / k).read_text())
        articles = j["resultList"]["result"] if k == "ep2" else j["results"]
        assert len(articles) == 1 and "10.1136/jitc-2020-001561" in articles[0]["doi"]
    parts = list(raw.glob("pmc12081581*.docx"))
    assert len(parts) == 8
    for f in parts:
        with ZipFile(f) as z:
            t = "".join(
                etree.fromstring(z.read("word/document.xml")).xpath(
                    "//*[local-name()='t']/text()"
                )
            )
        assert not re.search(
            r"IMMUNOSARC|jitc-2020-001561|nivolumab and sunitinib", t, re.IGNORECASE
        )


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
