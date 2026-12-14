"""Logical constraints and deliberately synthetic counterexamples from Saleh et al."""

import base64
import gzip
import hashlib
import json
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

deaths = [4, 5, 8, 10, 15, 16, 17]
alive = [13, 14, 16]
lung = 9
# One without metastasis cannot be among the three living with disease.
assert len(deaths) + len(alive) == 10 and lung - len(alive) == 6
# McGrory reports 9 localized, 8 later metastatic, 6 of 8 died.
assert lung - 8 == 1 and 6 - 6 == 0 and len(alive) - 2 == 1
# Assign one non-metastatic death and a nonlocalized survivor to each possible time.
possible = set()
for i, j in product(range(7), range(3)):
    if alive[j] > 14:
        continue
    for k, t in enumerate(deaths + alive):
        # When a later metastasis occurs strictly after time zero, a 14-year
        # duration needs more than 14 total years. Times assumed exact here.
        if k == i:
            continue
        if (k == 7 + j and t == 14) or (k != 7 + j and t > 14):
            possible.add((t, "D" if k < 7 else "A"))
assert possible == {(14, "A"), (16, "A"), (15, "D"), (16, "D"), (17, "D")}


def median(death, censor):
    data = sorted([(x, 0) for x in death] + [(x, 1) for x in censor])
    s = Fraction(1)
    for j, (t, c) in enumerate(data):
        if not c:
            n = len(data) - j
            s *= Fraction(n - 1, n)
            if 2 * s <= 1:
                return t


# Invented durations since metastasis in months. Assume the 4-year death
# lacked spread. All first metastases include lung. Exact printed times.
examples = [
    ([12, 24, 36, 48, 144, 156], [21, 168, 21]),
    ([44, 50, 60, 78, 90, 98], [21, 168, 21]),
    ([24, 30, 36, 54, 108, 168], [156, 27, 27]),
]
for d, a in examples:
    onset = [12 * y - t for y, t in zip(deaths[1:] + alive, d + a, strict=True)]
    assert min(onset[:6]) > 0 and min(onset) == 0 and onset.count(0) == 1
    assert max(d + a) == 168 and sum(d) == 70 * 6 and sum(d + a) == 70 * 9
medians = [median(*x) for x in examples]
assert medians == [48, 78, 54]
print(
    "Synthetic post-metastasis medians (months) with identical means and maxima:",
    medians,
)

if len(sys.argv) > 1:
    from lxml import etree, html

    root = Path(sys.argv[1])

    def raw(k):
        return (root / k).read_bytes()

    def norm(x):
        return "".join(x.itertext()).split()

    for k, item in json.loads(
        Path(__file__).with_name("sources.json").read_text()
    ).items():
        if "sha256" in item:
            assert hashlib.sha256(raw(k)).hexdigest() == item["sha256"], k
    b = raw("aacs")
    assert (
        base64.b32encode(hashlib.sha1(b).digest()).decode()
        == json.loads(raw("acdx"))[1][5]
    )
    title = etree.fromstring(raw("pub")).findtext(".//MedlineCitation/PMID")
    assert title == "1451062"
    for x in [
        etree.fromstring(raw("pub")).find(".//Abstract"),
        html.fromstring(gzip.decompress(b)).find(".//body"),
    ]:
        t = "".join(norm(x))
        for key in [
            "Lungmetastasesdevelopedinallpatientsbutone",
            "theonlypatientwithoutknownmetastases",
            "diedoftumorat4,5,8,10,15,16,and17years",
            "alivewithmetastaticdiseaseatlatestfollow-upof13,14,and16years",
        ]:
            assert key in t, key
    h = " ".join(norm(html.fromstring(raw("arclww"))))
    for phrase in [
        "Nine presented with primary, localized disease",
        "six of these eight patients eventually died",
        "mean survival after metastasis was approximately 70 months",
    ]:
        assert phrase in h
    d = etree.fromstring(raw("PMC3177793"))
    assert "14 years after spread of EMC to the lung [8]" in " ".join(norm(d))
    assert any(
        "1451062" in "".join(norm(r)) and "".join(norm(r)).startswith("8Saleh")
        for r in d.xpath("//ref")
    )
    print("Source hashes, archive digest, two abstracts and two citations checked.")
