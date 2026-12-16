"""Verify routing and mixed-population results in Chen et al. (2024)."""

import csv
import hashlib
import itertools
import json
import math
import statistics
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from scipy.stats import chi2_contingency, fisher_exact, ttest_ind_from_stats

here = Path(__file__).resolve().parent


def read(n):
    with (here / n).open() as f:
        return list(csv.DictReader(f))


s = json.loads((here / "sources.json").read_text())
screen = read("screening.csv")
checks = read("checks.csv")
assert [r["rank"] for r in screen] == ["213", "235", "260"]
assert all(s["identifiers"][r["pmcid"]]["doi"] == r["report"] for r in screen)
assert len(checks) == 14 and all(r["report"] == screen[1]["report"] for r in checks)
# Table 2 subtypes in print order, excluding liposarcoma parent. R0, R1 triple I, II, III
counts = [
    (0, 0, 0, 2, 0, 0),
    (1, 1, 0, 6, 1, 0),
    (0, 0, 1, 0, 1, 0),
    (0, 1, 0, 0, 1, 4),
    (0, 1, 1, 0, 0, 1),
    (0, 1, 0, 2, 2, 2),
    (0, 2, 0, 2, 1, 0),
    (0, 1, 0, 0, 2, 2),
    (1, 0, 0, 0, 1, 0),
    (0, 0, 1, 0, 0, 0),
    (0, 1, 0, 0, 0, 1),
    (0, 0, 0, 0, 1, 0),
    (0, 0, 0, 0, 1, 0),
    (0, 1, 1, 0, 0, 0),
    (0, 1, 0, 0, 0, 0),
    (0, 0, 1, 0, 0, 1),
    (0, 0, 0, 1, 0, 0),
]
assert [sum(t) for t in counts] == [2, 9, 2, 6, 3, 7, 5, 5, 2, 1, 2, 1, 1, 2, 1, 2, 1]
grades = list(map(sum, zip(*counts)))
assert grades == [2, 10, 5, 13, 11, 11]
assert round((grades[0] + grades[3]) * 100 / 52, 1) == 28.8
assert round(chi2_contingency([grades[:3], grades[3:]])[1], 3) == 0.096


def fits(n, local, distant):
    return all(
        any(round(100 * x / n, digits) == goal for x in range(n + 1))
        for goal, digits in ((local, 1), (distant, 2))
    )


assert fits(35, 11.4, 40) and fits(17, 35.3, 41.18)
assert not fits(17, 11.4, 40) and not fits(35, 35.3, 41.18)
for a, b, p in (
    (4, 6, 0.062),
    (18, 10, 0.769),
    (2, 2, 0.589),
    (3, 2, 1),
    (2, 5, 0.031),
):
    assert round(fisher_exact([[a, 35 - a], [b, 17 - b]])[1], 3) == p
assert round(chi2_contingency([[14, 21], [7, 10]], correction=False)[1], 3) == 0.935
assert round(ttest_ind_from_stats(62.6, 41.6, 35, 78.8, 50.6, 17)[1], 3) == 0.226


# Age p with one-decimal summaries can straddle reported value.
def age(offset):
    return ttest_ind_from_stats(51.9 - offset, 17.3, 35, 49.2 + offset, 21.9, 17)[1]


assert age(0) < 0.641 < age(0.049)
# Figure 1, JPEG (pixel x, R1 y, R0 y) from top left. Disjoint plateaus.
a = [
    (62, 27, 31),
    (85, 47, 64),
    (104, 55, 77),
    (116, 63, 91),
    (135, 72, 105),
    (200, 83, 122),
    (284, 106, 158),
]
b = [(470, 50, 34), (497, 100, 60), (508, 109, 65), (548, 161, 95), (602, 183, 108)]
# Both colors show seven distinct levels below baseline. Unadjusted KM cannot
# descend more often than the group's total number of observed first events.
for col, events in ((1, 4), (2, 6)):
    heights = [22] + [pt[col] for pt in a]
    assert (
        len(heights) - 1 > events
        and min(t - r for r, t in itertools.pairwise(heights)) > 2
    )
for curve, zero, scale, hr in [(a[1:], 22, 530, 0.59), (b, 19, 430, 2.07)]:
    ratios = [
        math.log1p(-(r - zero) / scale) / math.log1p(-(u - zero) / scale)
        for x, r, u in curve
    ]
    print("Apparent ratios", *(round(v, 3) for v in ratios))
    assert max(abs(v - hr) for v in ratios) < 0.05
if len(sys.argv) > 1:
    from PIL import Image

    d = Path(sys.argv[1])
    for k, v in s["items"].items():
        assert hashlib.sha256((d / k).read_bytes()).hexdigest() == v["sha256"]
    for r in screen:
        root = ET.parse(d / r["pmcid"])
        assert r["report"] in [z.text for z in root.iter("article-id")]
        assert "myxoid chondrosarcoma" in " ".join(root.getroot().itertext()).lower()
    root = ET.parse(d / "PMC11046795")

    def rows(n):
        return [
            [" ".join("".join(cell.itertext()).split()) for cell in tr]
            for tr in root.findall(f'.//table-wrap[@id="Tab{n}"]//tr')
        ]

    assert rows(2)[0][-2:] == ["R0 resection", "R1 resection"]
    assert rows(2)[-1] == ["Extraskeletal myxoid chondrosarcoma", "1", "", "", "I", "1"]
    assert rows(1)[-5][1] == "15 (20.6)"
    assert rows(1)[-2][2:4] == ["4 (11.4)", "6 (35.3)"]
    assert rows(1)[-1][2:4] == ["14 (40.0)", "7 (41.2)"]
    assert rows(3)[2][-3:] == ["0.59", "0.15—2.30", "0.444"]
    assert rows(4)[2][-3:] == ["2.07", "0.75—5.74", "0.161"]
    assert "After adjusting for location and FNCLCC Grade" in " ".join(
        root.getroot().itertext()
    )
    assert json.loads((d / "updates").read_text())["message"]["total-results"] == 0
    assert not ET.parse(d / "pm").findall(".//CommentsCorrections")

    def plausible(h, limits, p):
        lo, hi = map(float, limits.split("—"))
        h, p = float(h), float(p)

        def bounds(v):
            return [math.log(v - 0.005), math.log(v + 0.005)]

        for j in range(1, 1000):
            z = math.copysign(
                statistics.NormalDist().inv_cdf(1 - (p - 0.0005 + j * 0.000001) / 2),
                h - 1,
            )
            if all(t != 0 for t in (z, z - 1.959964, z + 1.959964)):
                ranges = [
                    sorted(t / c for t in bounds(v))
                    for v, c in ((h, z), (lo, z - 1.959964), (hi, z + 1.959964))
                ]
                if max(x[0] for x in ranges) < min(x[1] for x in ranges):
                    return True
        return False

    for n in [3, 4]:
        for row in rows(n)[2:]:
            for j in (1, 4):
                if len(row) > j and row[j] not in ("", "NA"):
                    assert plausible(*row[j : j + 3])
    im = Image.open(d / "fig.jpg").convert("RGB")
    for x, r, u in a + b:
        assert im.getpixel((x, r))[0] - im.getpixel((x, r))[2] > 35
        assert im.getpixel((x, u))[2] - im.getpixel((x, u))[0] > 35
print("Verified 3 routes and Chen aggregate tests")
