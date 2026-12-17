"""Published aggregates only. Optional local archive mode never executes downloaded code."""

import ast
import base64
import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from itertools import product
from math import comb, log, prod, sqrt
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parent


def csvdata(name):
    with (root / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


checks = csvdata("checks")
assert len(checks) == len({c["id"] for c in checks}) == 39
assert all(
    all(r.values()) for f in ("checks", "coverage", "passages") for r in csvdata(f)
)
for pmid in ["39238054", "43079680"]:
    assert {
        c["area"] for c in csvdata("coverage") if c["record"] == "PMID:" + pmid
    } == {"text", "figures", "tables", "supplements", "results", "linked sources"}
assert len(csvdata("passages")) == 71


def count(v, n):
    return [i for i in range(n + 1) if abs(i / n - v) < 0.0005]


def weighted(data):
    return sum(a * b for a, b in zip(data, (47, 35, 23, 17), strict=True)) / 122


assert round(weighted([50.28, 51.45, 50.62, 51.94]), 2) == 50.91
lm = [16, 6, 3, 3, 10, 10, 2, 1, 1, 7, 1, 6, 1]
other = [20, 9, 5, 4, 11, 13, 4, 1, 3, 11, 2, 3, 1]
assert (sum(lm), sum(other)) == (67, 87)
assert (sum(lm) - 35 - 17, sum(other) - 47 - 23) == (15, 17)
assert [
    (i, j)
    for i in range(16)
    for j in range(18)
    if round((i / 15 + j / 17) / 2, 3) == 0.643
] == [(14, 6)]
assert {sum(k) for k in product(range(2), range(3))} == set(range(4))
assert 14 + 21 * (18 + 75) == 1967
assert sum([3, 4, 2, 4, 7, 10, 6, 16, 11, 9, 4, 5, 1]) == 82
assert sum([2, 1, 1, 4, 4, 2, 7, 6, 3, 5, 2, 2, 1]) == 40
assert round(log(0.130), 3) == -2.04
rates = [
    [
        [0.909, 0.817, 0.936, 0.771],
        [0.609, 0.573, 0.638, 0.857],
        [0.910, 0.841, 0.957, 0.771],
    ],
    [
        [0.841, 0.750, 0.739, 0.824],
        [0.666, 0.575, 0.609, 0.941],
        [0.894, 0.775, 0.696, 0.882],
    ],
]
for k, (n, m) in enumerate([(47, 35), (23, 17)]):
    for j, (auc, acc, s1, s2) in enumerate(rates[k]):
        [neg] = count(s1, n)
        [pos] = count(s2, m)
        assert not (count(s2, n) and count(s1, m))
        if j == 1:
            neg = n - neg
            assert round((neg / n + pos / m) / 2, 3) == auc
            assert (neg, pos) == [(17, 30), (9, 16)][k]
        assert neg + pos == [[71, 47, 72], [31, 25, 31]][k][j]
        assert count(acc, n + m) == [[[67], [47], [69]], [[30], [23], [31]]][k][j]
        assert count(auc, 2 * n * m)
assert count(0.894, 782) == [699] and not count(0.894, 391)
red = [8, 9, 9, 11, 12, 13, 13, 15, 15, 15, 16, 16] + [17] * 11
assert sum(red) == 339 and round(sum(red) / 391, 3) == 0.867


def common(scores, max_pairs=1000, step=1):
    def ok(n, v):
        rem = n * step * v % 1000
        return min(rem, 1000 - rem) * 2 <= n * step

    return [n for n in range(1, max_pairs + 1) if all(ok(n, v) for v in scores)]


overall = [824, 819, 767, 754, 843, 805, 809, 752, 743, 826, 864, 888]
cell = [803, 782, 780, 789, 769, 779]
othercell = [885, 865, 822, 846, 833, 795]
assert [common(x)[0] for x in (overall, cell)] == [529, 610]
assert common(othercell[:3], 136, 2) == [104]
assert common(othercell[3:], 136, 2) == [39, 78, 117]
assert common(othercell[:3])[0] == 208
assert common(othercell, step=2)[0] == 312
groups = [overall[1:4], overall[6:9], cell[:3], cell[3:], othercell[:3], othercell[3:]]
assert [s[0] - max(s[1:]) for s in groups] == [52, 57, 21, 10, 20, 13]
assert 19 + 27 == 46 and 39 + 31 == 70
print(
    "Verified audit tables, denominators, ROC, operating rates, width contrasts and pair bounds"
)
if len(sys.argv) == 1:
    sys.exit(0)
import numpy as np
from docx import Document
from PIL import Image
from scipy.stats import chi2_contingency, t, ttest_ind_from_stats

raw = Path(sys.argv[1])
sources = json.loads((root / "sources.json").read_text())
for name, meta in sources["items"].items():
    if meta.get("sha256"):
        assert (
            hashlib.sha256((raw / name).read_bytes()).hexdigest() == meta["sha256"]
        ), name


def xml(f):
    return ET.parse(raw / f)


def js(f):
    return json.loads((raw / f).read_bytes())


def clean(el):
    return " ".join("".join(el.itertext()).split())


def rows(w):
    return [[clean(y) for y in x] for x in w.findall(".//tbody/tr")]


for name in ("hcr", "updates", "wedge"):
    assert js(name)["message"]["total-results"] == 0
assert not js("ss")["data"] and not js("oc")
assert len(js("hs")["data"]) == 7
assert "0.894" in clean(xml("PMC12650643").find(".//body"))
assert len(xml("allpm").findall("PubmedArticle")) == 30
assert len(xml("hpm").findall("PubmedArticle")) == 33
assert js("hu24")["message"]["items"][0]["DOI"] == "10.1109/smc.2015.488"
pair = {clean(e.find(".//PMID")): e for e in xml("six").iter("PubmedArticle")}


def authors(i):
    return sorted(
        (clean(e.find("LastName")), clean(e.find("Initials")))
        for e in pair[i].iter("Author")
    )


assert authors("36433749") == authors("39238054") and len(authors("39238054")) == 7
earlier = clean(pair["36433749"].find(".//Abstract"))
assert all(s in earlier for s in ["122", "Thirty-two", ".609", ".666", ".643", ".841"])
hu = xml("hu")
assert [[clean(y) for y in r] for r in hu.findall(".//history/date")] == [
    ["23", "2", "2022"],
    ["26", "8", "2024"],
]
assert js("wcr")["message"]["published-online"]["date-parts"] == [[2022, 12, 7]]
assert "67 features" in clean(xml("href4").find(".//body"))
assert "0.799" in clean(xml("href27").find(".//body"))
z = xml("PMC13798919")
for report, num in [(hu, 34), (z, 30)]:
    assert len(report.findall(".//ref")) == num and len(report.findall(".//fig")) == 5
    assert len(report.findall(".//table-wrap")) == 3


def doc(year):
    return next(raw.glob("40644_" + year + "*.docx"))


s = Document(doc("2024"))
sz = Document(doc("2026"))
assert len(s.tables) == 3 and len(sz.tables) == 4
for j, wanted in ((1, lm), (3, other)):
    col = [e for r in s.tables[1].rows[1:] for e in r.cells[j - 1].text.splitlines()]
    assert col[10] == "Extraskeletal myxoid chondrosarcoma"
    assert [
        int(e) for r in s.tables[1].rows[1:] for e in r.cells[j].text.splitlines()
    ] == wanted
assert "First order features (17)" in s.tables[2].rows[17].cells[0].text
assert len({r.cells[1].text for r in s.tables[2].rows[16:34]}) == 18


def exact(rows):
    totals = [sum(k) for k in rows]
    n = sum(k[1] for k in rows)

    def wt(v):
        return prod(comb(k, j) for k, j in zip(totals, v, strict=True))

    p = wt([k[1] for k in rows])
    return sum(
        wt(v)
        for v in product(*(range(k + 1) for k in totals))
        if sum(v) == n and wt(v) <= p
    ) / comb(sum(totals), n)


one, two, three = map(rows, hu.findall(".//table-wrap"))
for i, (n, m) in enumerate([(47, 35), (23, 17)]):
    a, b = [list(map(float, s.split(" ± "))) for s in one[0][1 + 3 * i : 3 + 3 * i]]
    assert round(ttest_ind_from_stats(*a, n, *b, m).pvalue, 3) == [0.735, 0.781][i]
u = []
mismatch = []
for a in one[1:]:
    if not a[1]:
        u.append([a[0], [float(a[3].strip("*")), float(a[6].strip("*"))], []])
    else:
        values = [a[i] for i in (1, 2, 4, 5)]
        u[-1][2].append([int(v.split()[0]) for v in values])
        for v, n in zip(values, [47, 35, 23, 17], strict=True):
            if (
                abs(100 * float(v.split()[0]) / n - float(v.split()[1].strip("()")))
                > 0.05
            ):
                mismatch.append((a[0], n))
assert sorted(mismatch) == sorted(
    [("Soft", 35), ("Pain", 35), ("Non-pain", 35), ("Non-pain", 47)]
)
bad = []
for name, prs, vec in u:
    assert [sum(tot) for tot in zip(*vec)] == [47, 35, 23, 17]
    for k in (0, 1):
        tab = [v[k * 2 : k * 2 + 2] for v in vec if sum(v[k * 2 : k * 2 + 2])]
        if prs[k] not in (
            round(chi2_contingency(tab, correction=False).pvalue, 3),
            round(exact(tab), 3),
        ):
            bad.append((k, name))
assert bad == [(0, "Past history (%)")]
assert u[8][2] == [[30, 30, 14, 16], [17, 5, 9, 1]]


def bounds(v):
    score, lo, hi = map(float, re.findall(r"\d+\.\d+", v))
    assert lo <= score <= hi
    return score


for i, row in enumerate(two):
    assert count(float(row[-2]), 2 * [1645, 391][i % 2])
for i in (0, 1):
    for j in (-4, -3):
        rawmeans = [float(row[j].split()[0]) for row in two[i::2]]
        assert np.dot(rawmeans, [0.942, 1.183, -1.404, -0.841]) - 0.529 > 4
    for j, row in enumerate(three[:3]):
        k = 1 + 5 * i
        assert [bounds(row[k])] + list(map(float, row[k + 1 : k + 4])) == rates[i][j]
assert [(r[5], r[10]) for r in three[3:]] == [
    ("< 0.001", "0.044"),
    ("0.909", "0.229"),
    ("< 0.001", "0.006"),
]


def image(num):
    return np.array(
        Image.open(next(raw.glob("40644_2024*Fig" + str(num) + "*"))).convert("RGB"),
        dtype=int,
    )


# Figure 2B sensitivity test. Use three columns per evenly spaced bar.
def ranks(picture, offset, threshold):
    pos, neg = [], []
    for i in range(40):
        col = round(418.4 + (i + 0.5) * 366.9 / 40) + offset
        top = 60 if i < 20 else 8  # exclude upper-left legend
        v = picture[top:196, col - 1 : col + 2, :]
        b = v[:, :, 0] - v[:, :, 1]
        ys = np.where(abs(b) > threshold)[0] + top
        assert len(ys) > 0
        # Largest absolute displacement from the common zero line.
        height = int((79 - ys)[np.argmax(abs(79 - ys))])
        (pos if -b.min() > b.max() else neg).append((i, height))
    assert len(pos) == 17 and len(neg) == 23
    wins = sum(i > j for i, _ in pos for j, _ in neg)
    return wins, sum(u > v + 4 for _, u in pos for _, v in neg)


bars = image(2)
test = [ranks(bars, d, t) for d in (-1, 0, 1) for t in (20, 25, 30, 35, 40)]
print("Figure 2B sensitivity", sorted(set(test)))
assert all(a == 338 and b >= 331 for a, b in test) and count(0.841, 782) == [658]

roc = image(4)
assert roc.shape[:2] == (325, 734)
for i, h in enumerate(red):
    patch = roc[:296, 410 + 14 * i : 414 + 14 * i, :]
    yy = np.where(
        (patch[:, :, 0] - patch[:, :, 1] > 60) & (patch[:, :, 0] - patch[:, :, 2] > 60)
    )[0].min()
    assert abs(294 - 268 * h / 17 - yy) < 3
dca = image(5)
for col in [483, 628]:
    v = dca[:380, col, :]
    yr, yb = [
        np.where((v[:, i] - v[:, 2 - i] > 130) & (v[:, i] - v[:, 1] > 130))[0]
        for i in (0, 2)
    ]
    assert yb.max() < yr.min()
assert len(js("ghtree")["tree"]) == 10
assert js("ghtree")["sha"] == "3e49edbda36ca9f1a559d84c265398bc1a514f6f"


def code(i):
    return base64.b64decode(js("gh" + str(i))["content"])


assert b"train.mean" in code(4)
try:
    ast.parse(code(9))
except SyntaxError as e:
    assert e.lineno == 29
else:
    raise AssertionError("Recheck extraction file")
tab = rows(z.findall(".//table-wrap")[1])


def scores(pairs):
    for a, b in pairs:
        bounds(a)
        yield round(1000 * bounds(b))


assert list(scores([r[1:] for r in tab])) == overall
assert (
    list(scores([[r.cells[j].text for j in [2, 3]] for r in sz.tables[-1].rows[1:]]))
    == cell + othercell
)
rho = [
    float(v.text.strip("*")) for row in sz.tables[-2].rows[1:] for v in row.cells[1:]
]


def prob(n, r):
    return 2 * t.sf(r * sqrt((n - 2) / (1 - r * r)), n - 2)


assert (
    all(prob(n, r) < 0.001 for n in [244, 305] for r in rho)
    and prob(61, min(rho)) > 0.001
)
with ZipFile(doc("2026")) as arc:
    with arc.open("word/media/image1.png") as source:
        km = np.array(Image.open(source).convert("RGB"), dtype=int)
    # Fractional coordinates from the 1240 by 986 view. Count orange pixels in vertical slices.
    h, w, _ = km.shape
    for y1, y2, present in [(300, 425, False), (594, 662, True), (766, 904, False)]:
        v = km[
            round(y1 * h / 986) : round(y2 * h / 986),
            round(470 * w / 1240) : round(487 * w / 1240),
        ]
        peak = np.max(((v[:, :, 0] - v[:, :, 2]) > 45).sum(axis=0))
        assert bool(peak > 10) == present, (y1, peak)
print(
    "Verified source hashes, public comparisons, display samples and static code checks"
)
