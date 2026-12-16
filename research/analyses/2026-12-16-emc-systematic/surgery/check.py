"""Recheck the 2013 Italian series. Diagnostic alternatives are hypothetical."""

import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from statistics import median

if not __debug__:
    raise RuntimeError("Use python without -O")
here = Path(__file__).resolve().parent
source = json.loads((here / "sources.json").read_text())


def rows(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


people = rows("data.csv")
claims = rows("checks.csv")
assert all(q["report"] == source["doi"] for q in claims)
assert [int(p["row"]) for p in people] == list(range(1, 12))
ages = [int(p["age"]) for p in people]
assert (sum(ages), median(ages)) == (582, 52)
assert sum(p["sex"] == "M" for p in people) == 9
assert sum(p["primary"] in ("thigh", "leg") for p in people) == 8
assert sum(p["localized"] == "1" for p in people) == 7
assert Counter(p["best"] for p in people) == {"PR": 4, "PD": 3, "SD": 3, "NV": 1}
assert Counter(p["best"] for p in people if p["lung"] == "1") == {
    "PR": 3,
    "PD": 3,
    "SD": 3,
    "NV": 1,
}
assert Counter(p["best"] for p in people if p["lung_only"] == "1") == {"PD": 2, "SD": 2}
assert {p["row"]: p["best"] for p in people if p["surgery"] == "1"} == {
    "1": "PR",
    "7": "PR",
    "10": "SD",
}
assert [k for k in range(12) if round(100 * k / 11) == 60] == []
assert [k for k in range(12) if round(10 * k / 11) == 6] == [7]
print("Mean age", sum(ages) / 11, "RECIST evaluable 10, PR 4, PR + SD 7")
# Months 2-9 at intervals of one month, midpoint of the original submitted blue stroke.
heights = [56, 92, 128, 211, 211, 211, 348, 348]
p6 = F(417 - heights[4], 417 - 20)
print("Submitted figure, estimated PFS at month six", float(p6))
times = {int(p["row"]): int(p["months"]) for p in people}
cens = {1, 7, 10}
assert [sum(t > m for t in times.values()) for m in range(2, 11, 2)] == [10, 7, 5, 1, 0]


def km(omit=(), withdraw=cens):
    t = {i: v for i, v in times.items() if i not in omit}
    s = F(1)
    curve = {}
    for m in sorted(set(t.values()) | {6}):
        n = sum(v >= m for v in t.values())
        d = sum(v == m and i not in withdraw for i, v in t.items())
        if n:
            s *= F(n - d, n)
        curve[m] = s
    return curve[6], next((m for m, v in curve.items() if v <= F(1, 2)), None)


cases = [(), (4,), (7, 10), (1, 7, 10), (1, 4, 7, 10)]
print(
    "Sensitivity (omit, PFS at six months, first median crossing)",
    [(o, *km(o)) for o in cases],
)
assert [km(x) for x in cases] == [
    (F(7, 11), 8),
    (F(7, 10), 8),
    (F(5, 9), 7),
    (F(1, 2), 4),
    (F(4, 7), 7),
]
# Let any unstarred exit be another censor. Retain the three surgeries as withdrawals.
other = set(times) - cens
assert min(
    km(withdraw=cens | set(z))[0] for k in range(9) for z in combinations(other, k)
) == F(7, 11)
# The closest possible time for a pre-surgery event rounded to month 4
# and earliest surgery rounded to 5 do not reverse order under a common monotone rule.
# Stress test: each recorded month can be off by a full month. Order the
# early withdrawals before any tied events to stress the lower bound.
opts = [range(t - 1, t + 2) for t in times.values()]


def stress(censors_first):
    for pattern in product(*opts):
        six = [(t, i not in cens) for i, t in enumerate(pattern, 1) if t <= 6]
        if len(six) != 6:
            continue
        s = F(1)
        for n, (_, event) in enumerate(
            sorted(
                six,
                key=lambda item: (item[0], item[1] if censors_first else not item[1]),
            )
        ):
            if event:
                s *= F(10 - n, 11 - n)
        yield s


print("One-month adverse-order lower bound", bound := min(stress(False)))
assert bound == F(45, 77)
assert min(stress(True)) == F(25, 44)
if len(sys.argv) == 2:
    import pymupdf

    raw = Path(sys.argv[1])
    for f in source["sources"]:
        if f["status"] == 200:
            assert (
                hashlib.sha256((raw / f["file"]).read_bytes()).hexdigest()
                == f["sha256"]
            )

    def pdftext(name):
        return subprocess.check_output(["pdftotext", "-layout", raw / name, "-"])

    assert pdftext("pub.pdf") == pdftext("full.pdf")
    assert b"6 cycles" in pdftext("fig1.pdf")
    doc = pymupdf.open(raw / "fig2.pdf")
    [(xref, *_)] = doc[0].get_images()
    pix = pymupdf.Pixmap(doc, xref)
    pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    assert (pix.width, pix.height) == (800, 559)
    for y in (20, 417):
        assert pix.pixel(108, y) == (128, 0, 0)
    for x in range(117, 758, 160):
        assert pix.pixel(x, 421) == (128, 0, 0)
    for m, y in enumerate(heights, 2):
        assert [
            k
            for k in range(559)
            if pix.pixel(117 + 80 * (m - 2) + 20, k) == (51, 51, 153)
        ] == [y - 1, y, y + 1]
    a = ET.parse(raw / "full.xml")
    assert a.find(".//article-id[@pub-id-type='doi']").text == source["doi"]

    def table(i):
        return [
            [" ".join("".join(c.itertext()).split()) for c in tr.findall("td")]
            for tr in a.find(f".//table-wrap[@id='T{i}']").iter("tr")
            if tr.findall("td")
        ]

    for row, p, r in zip(table(2), people, table(3), strict=True):
        n, s, y, d, g, x, l, u, b, t = row
        assert d == "EMC" and g == "yes" and len(r) == 5 and r[0] == n
        assert list(p.values()) == list(
            map(
                str,
                (
                    n,
                    s,
                    y,
                    x,
                    int(l == "localized disease"),
                    int("lung" in u),
                    int(u == "lung"),
                    b,
                    t.strip("*"),
                    int("*" in t),
                ),
            )
        )
    print(
        "Archive hashes, primary tables, identical PDF text, figure labels and original curve validated"
    )
