"""Table 3 and Figures 3 and 4. Python 3.10+. Use --fetch for original XML and graph pixels."""

import hashlib
import io
import json
import sys
from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import ceil, erfc, sqrt
from pathlib import Path
from statistics import mean, median, stdev
from urllib.request import urlopen
from xml.etree import ElementTree as ET

# Sorted printed Table 1 values, in months, within event type.
printed = [14, 27, 32, 42, 46, 51, 74, 19, 37, 39, 42, 47, 86]
deaths = 7
# x coordinates of ticks at 0,100 followed by deaths then censoring marks.
graphs = {
    "f3": (117, 660, [247, 318, 345, 399, 421, 448, 573, 274, 373, 383, 399, 426, 639]),
    "f4": (116, 644, [243, 311, 337, 390, 412, 438, 559, 269, 365, 374, 390, 416, 623]),
}


def estimated(x, o, h):
    return 100 * (x - o) / (h - o)


timeline = []
for name, (o, h, coords) in graphs.items():
    estimates = [estimated(x, o, h) for x in coords]
    ts = [round(y) for y in estimates]
    assert timeline in ([], ts)
    timeline = ts
    assert {y - x for y, x in zip(ts, printed)} == {10}
    shifts = [
        estimated(x + i, o + j, h + k) - t
        for x, t in zip(coords, printed)
        for i, j, k in product((-1, 1), repeat=3)
    ]
    print(name, "shift ranges allowing independent ±1px", min(shifts), max(shifts))
    assert min(shifts) > 9.4 and max(shifts) < 10.6
    print(
        name,
        "largest absolute rounding offset",
        max(abs(x - v) for x, v in zip(ts, estimates)),
    )
print("Figure-derived times, events then censors", timeline)
print(
    "mean, SD, median, range",
    mean(timeline),
    stdev(timeline),
    median(timeline),
    min(timeline),
    max(timeline),
)
assert [
    round(x, 1)
    for x in (
        mean(timeline),
        stdev(timeline),
        median(timeline),
        min(timeline),
        max(timeline),
    )
] == [52.8, 19.9, 52, 24, 96]

# One record per mark. The only time shared by two records is 52 months.
# Group membership below refers to the anonymous sorted events and censors.
all_marks = frozenset(range(13))
subsets = {
    "large": {0, 1, 2, 4, 5, 7},
    "chemo": {0, 2, 3, 4, 5},
    "rt": {1, 3, 10, 11, 12, 7},
    "no_lung": {1, 7, 8, 9, 10, 11, 12},
    "no_recurrence": {0, 4, 5, 6, 7, 9, 10, 12},
}


def km(marks, times=timeline):
    n = len(marks)
    ss = {0: F(1)}
    tail = {}
    for t in sorted({times[i] for i in marks}):
        exits = [i for i in marks if times[i] == t]
        d = sum(i < deaths for i in exits)
        ss[t] = ss[max(ss)] * F(n - d, n)
        if n > d and d:
            tail[t] = F(d, n * (n - d))
        n -= len(exits)

    def area(start=0):
        return sum(ss[a] * (b - a) for a, b in pairwise(ss) if a >= start)

    m = area()
    se = sqrt(sum(area(t) ** 2 * wt for t, wt in tail.items()))

    def surv(x):
        return ss[max(t for t in ss if t <= x)]

    return (
        next((t for t, v in ss.items() if v <= F(1, 2)), None),
        surv(36),
        surv(60),
        surv(61),
        float(m),
        float(m) - 1.96 * se,
        float(m) + 1.96 * se,
    )


def logrank(marks):
    diff = var = 0
    for t in timeline[:deaths]:
        y = sum(v >= t for v in timeline)
        p = sum(timeline[i] >= t for i in marks) / y
        diff += sum(timeline[i] == t and i < deaths for i in marks) - p
        var += p * (1 - p)
    return erfc(abs(diff) / sqrt(2 * var))


assert km(all_marks)[:3] == (61, F(12, 13), F(2592, 5005))
print("all", km(all_marks))
# Sensitivity only. Allow unobserved ordering of the two coincident marks.
early_censor = timeline.copy()
assert early_censor[10] == 52
early_censor[10] = F(519, 10)
print(
    "Month 52 censor first, all and smaller tumors",
    float(km(all_marks, early_censor)[2]),
    float(km(all_marks - subsets["large"], early_censor)[2]),
)
assert km(all_marks - subsets["large"], early_censor)[2] == F(3, 4)
for group, marks in subsets.items():
    print(group, km(marks), "logrank", logrank(marks))
for title, expected in [
    ("large", 0.014),
    ("chemo", 0.024),
    ("no_recurrence", 0.222),
    ("rt", 0.389),
    ("no_lung", 0.085),
]:
    assert round(logrank(subsets[title]), 3) == expected
for grp, med, rate3, rate5 in [
    ("large", 42, F(5, 6), F(5, 24)),
    ("chemo", 52, F(4, 5), F(1, 5)),
]:
    assert km(subsets[grp])[:3] == (med, rate3, rate5)
assert km(all_marks - subsets["large"])[:3] == (84, F(1), F(4, 5))
assert km(all_marks - subsets["chemo"])[:3] == (84, F(1), F(6, 7))
for key, targets in [("rt", (75.4, 52.9, 97.9)), ("no_lung", (86.167, 68.5, 103.7))]:
    q = km(subsets[key])
    assert q[0] is None
    assert max(abs(a - b) for a, b in zip(q[4:], targets)) < 0.1
assert km(subsets["no_recurrence"])[2:4] == (F(21, 32), F(7, 16))

# Max deaths compatible with displayed sex percentages even allowing
# half a percentage point of rounding on female and 0.05 on male.
assert 13 - ceil(5 * 0.745) - ceil(8 * 0.5625) == 4
assert sum(t <= 60 for t in timeline[:7]) == 5


def compat(g):
    return (
        abs(float(km(g)[2]) - 0.75) <= 0.005
        and abs(float(km(all_marks - set(g))[2]) - 0.563) <= 0.000500001
    )


assert sum(compat(g) for g in combinations(all_marks, 5)) == 0
print("No 5/8 partition can match both five-year sex percentages")

if "--fetch" in sys.argv:
    from PIL import Image

    sources = json.loads(Path(__file__).with_name("sources.json").read_text())

    def get(k):
        b = urlopen(sources[k]["url"], timeout=40).read()
        assert hashlib.sha256(b).hexdigest() == sources[k]["sha256"]
        return b

    tables = ET.fromstring(get("xml")).findall(".//table-wrap")
    rows = [
        [" ".join("".join(c.itertext()).split()) for c in row]
        for row in tables[0].findall(".//tbody/tr")
    ]
    rows.sort(key=lambda a: (a[-1] != "Ex", int(a[-2])))
    assert [int(r[-2]) for r in rows] == printed
    for grp, criterion in [
        ("large", lambda r: int(r[3]) >= 11),
        ("chemo", lambda r: "CT" in r[5]),
        ("rt", lambda r: "RT" in r[5]),
        ("no_lung", lambda r: r[7] == "−"),
        ("no_recurrence", lambda r: r[6] == "−"),
    ]:
        assert {i for i, r in enumerate(rows) if criterion(r)} == subsets[grp], grp
    t3 = [
        [" ".join("".join(c.itertext()).split()) for c in row]
        for row in tables[2].findall(".//tbody/tr")
    ]
    for i, name, time, s3, s5 in [
        (0, "All patients", 61, "92.3", "51.8"),
        (2, "Female", 61, "100", "75"),
        (3, "Male", 56, "87.5", "56.3"),
        (17, "Yes", 75, "100", "60"),
        (24, "No", 61, "87.5", "43.8"),
        (27, "No", 86, "100", "83.3"),
    ]:
        assert (
            t3[i][0] == name
            and t3[i][2].startswith(str(time) + " ")
            and t3[i][3:] == [s3, s5]
        )
    for name, (o, h, xs) in graphs.items():
        im = Image.open(io.BytesIO(get(name))).convert("L")
        assert list(im.size) == sources[name]["size"]
        # Inspect at the hand-read x coordinates, excluding labels and legend.
        ymarks = (
            [169, 78, 78, 186, 186, 404]
            if name == "f3"
            else [80, 155, 155, 155, 155, 382]
        )
        # Manually read vertical extent of each event step in chronological order.
        spans = (
            [
                (78, 169),
                (169, 282),
                (282, 395),
                (78, 187),
                (395, 508),
                (508, 620),
                (187, 404),
            ]
            if name == "f3"
            else [
                (80, 186),
                (80, 155),
                (186, 291),
                (291, 396),
                (396, 501),
                (501, 606),
                (155, 382),
            ]
        )
        for i, x in enumerate(xs):
            if i < 7:
                lo, hi = spans[i]
                assert sum(
                    im.getpixel((x, y)) < 225 for y in range(lo + 3, hi - 3)
                ) >= 0.92 * (hi - lo - 6)
            else:
                y = ymarks[i - 7]
                assert sum(im.getpixel((x, k)) < 230 for k in range(y - 4, y + 5)) >= 6
    print("Original Table 1 and plotted marks checked.")
