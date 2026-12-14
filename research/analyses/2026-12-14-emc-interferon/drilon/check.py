"""Reproduce the two-cohort test without assuming either cohort is correct."""

import base64
import gzip
import hashlib
import json
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path


def fits(k, n, p, eps):
    # Doubling tolerance admits either direction at the rounding boundary.
    return abs(200 * k - 2 * n * p) <= eps * n


def site_counts(n, eps):
    for a, b, c in product(
        *[[x for x in range(n + 1) if fits(x, n, p, eps)] for p in [63, 17, 20]]
    ):
        if a + b + c == n and fits(a + b, n, 80, eps):
            yield a, b, c


def possible(eps):
    for size in [86, 87]:
        present = size - 76
        if not (fits(76, size, 87, eps) and fits(present, size, 13, eps)):
            continue
        for other in range(4):
            spread = present + 19 + other
            if fits(spread, size, 34, eps):
                for places in site_counts(spread, eps):
                    yield size, present, other, spread, places


assert [n for n in range(1, 34) if list(site_counts(n, 1))] == [30]
assert list(possible(1)) == [(87, 11, 0, 30, (19, 5, 6))]
assert [n for n in range(28, 34) if list(site_counts(n, 2))] == [29, 30]
assert list(possible(2)) == list(possible(1))
assert (86, 10, 0, 29, (18, 5, 6)) in possible(3)
assert (86, 10, 1, 30, (19, 5, 6)) in possible(3)
assert [n for n in range(1, 87) if fits(n, 86, 34, 1)] == [29]
print("Nearest rounding joint fits:", list(possible(1)))
# Rounding to 0.1 years and 0.1 months cannot by itself reconcile the medians.
assert 1.65 * 12 > 17.85
# Invented all-cause outcomes with one withdrawal after the 13th death.
# Add one or two later withdrawals to show how a median can shift.
for n in [28, 29, 30]:
    s13 = Fraction(n - 13, n)
    risk = n - 14
    s14 = s13 * Fraction(risk - 1, risk)
    s15 = s14 * Fraction(risk - 2, risk)
    assert s13 > Fraction(1, 2) > s15
    assert (s14 < Fraction(1, 2)) == (n == 28)
    print("Synthetic group", n, "survival after deaths 14, 15:", s14, s15)

if len(sys.argv) > 1:
    from lxml import etree, html

    root = Path(sys.argv[1])

    def raw(k):
        return (root / k).read_bytes()

    def body(d):
        return " ".join(" ".join(d.itertext()).split())

    for k, item in json.loads(
        Path(__file__).with_name("sources.json").read_text()
    ).items():
        if "sha256" in item:
            assert hashlib.sha256(raw(k)).hexdigest() == item["sha256"], k
    for i, r in enumerate(json.loads(raw("drcdx"))[1:]):
        assert base64.b32encode(hashlib.sha1(raw(f"dr{i}")).digest()).decode() == r[5]
    for key in ["drfull", "dr0", "dr1", "PMC2779719"]:
        b = raw(key)
        if b[:2] == b"\x1f\x8b":
            b = gzip.decompress(b)
        d = (
            etree.fromstring(b)
            if key.startswith("PMC")
            else html.fromstring(b.decode("utf8"))
        )
        t = body(d).replace("‐", "-")
        for phrase in [
            "87 patients with EMC",
            "1975 and 2008",
            "86 patients of EMC",
            "1975 and 2006",
            "57 were men and 29 were women",
            "(76 of 86 patients)",
            "34% of patients",
            "80% of cases",
            "63% with metastasis",
            "17% with metastasis",
            "20% of patients",
            "1.7 years",
            "73 of whom",
            "28 patients with follow-up data was 17.8 months",
            "<18 months",
            "up to 6 years without evidence of PD",
        ]:
            assert phrase in t, (key, phrase)
    t = body(etree.fromstring(raw("PMC3177793")))
    assert "1.7 years" in t and "5.5 years" in t
    d = etree.fromstring(raw("driloncorr"))
    assert not d.xpath("//CommentsCorrections")
    t = body(html.fromstring(raw("arclww")))
    assert (
        "with eventual relapse and death" in t and "no evidence of disease 6 years" in t
    )
    print("Publisher captures, author manuscript and citation trail verified.")
