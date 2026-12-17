"""Replay public aggregate checks. The optional raw directory remains outside Git."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from math import sqrt
from pathlib import Path
from statistics import variance

base = Path(__file__).resolve().parent


def rows(name):
    with (base / (name + ".csv")).open(encoding="utf-8") as f:
        data = list(csv.DictReader(f))
    assert data and all(
        None not in r and all(v.strip() for v in r.values()) for r in data
    )
    return data


receipts = json.loads((base / "sources.json").read_text())
hist = (
    [16, 6, 3, 3, 10, 10, 2, 1, 1, 7, 1, 6, 1],
    [20, 9, 5, 4, 11, 13, 4, 1, 3, 11, 2, 3, 1],
)
assert [sum(h) for h in hist] == [67, 87] and [h[10] for h in hist] == [1, 2]
n = [47, 35, 23, 17, 17, 15]
assert (sum(n[:4]), sum(n[4:])) == (122, 32)
assert tuple(sum(n[i::2]) for i in (1, 0)) == (67, 87)
means = [50.28, 51.45, 50.62, 51.94, 51.14, 54.13]
assert [
    round(sum(m * j for m, j in zip(means[a:b], n[a:b])) / sum(n[a:b]), 2)
    for a, b in [(0, 4), (4, 6)]
] == [50.91, 52.54]
# Coordinates of successive rightward runs in both preprints, Fig 4 A to C.
# Each pair gives the cumulative false and true positives at the left end.
paths = [
    [
        (0, 19),
        (1, 21),
        (2, 24),
        (3, 25),
        (5, 27),
        (9, 28),
        (13, 30),
        (17, 31),
        (22, 32),
        (25, 34),
        (30, 35),
    ],
    [
        (0, 14),
        (1, 23),
        (3, 27),
        (5, 28),
        (10, 30),
        (15, 31),
        (17, 32),
        (18, 34),
        (21, 35),
    ],
    [(0, 6), (2, 7), (3, 11), (4, 12), (5, 13), (7, 14), (10, 16), (12, 17)],
    [(0, 6), (1, 7), (2, 10), (3, 11), (4, 12), (5, 13), (6, 14), (8, 16), (12, 17)],
    [(0, 1), (1, 2), (2, 11), (3, 13), (13, 15)],
    [(0, 1), (1, 10), (2, 12), (8, 14), (11, 15)],
]


def stats(a, n):
    m = len(a)
    b = [sum(i > j for i in a) for j in range(n)]
    se = sqrt(variance(a) / m / n**2 + variance(b) / n / m**2)
    u = sum(a) / (n * m)
    return tuple(round(v, 3) for v in [u, u - 1.96 * se, u + 1.96 * se])


def steps(i):
    n = [47, 23, 17][i // 2]
    return [max(y for x, y in paths[i] if x <= j) for j in range(n)]


intervals = [
    (0.894, 0.824, 0.963),
    (0.918, 0.861, 0.975),
    (0.841, 0.721, 0.962),
    (0.864, 0.755, 0.974),
    (0.800, 0.625, 0.975),
    (0.843, 0.696, 0.990),
]
assert [stats(steps(i), n[i // 2 * 2 + 1]) for i in range(6)] == intervals
# Separate two-sequence report, Table 3 M3, Fig 4B.
red = [8, 9, 9, 11, 12, 13, 13, 15, 15, 15, 16, 16] + [17] * 11
assert sum(red) == 339 and stats(red, 17) == (0.867, 0.759, 0.975)
assert round(349.5 / 391, 3) == 0.894
for j, (fp, tp, u, acc) in enumerate(
    [(30, 30, 0.609, 0.573), (14, 16, 0.666, 0.625), (11, 14, 0.643, 0.625)]
):
    neg, pos = n[2 * j : 2 * j + 2]
    assert (
        round((tp / pos + 1 - fp / neg) / 2, 3) == u
        and round((tp + neg - fp) / (pos + neg), 3) == acc
    )
    # Binary margin with ties. Its AUC weights both group rates equally.
    spec, sens = 1 - fp / neg, tp / pos
    center = (spec + sens) / 2
    se = 0.5 * sqrt(spec * (1 - spec) / (neg - 1) + sens * (1 - sens) / (pos - 1))
    assert (round(center - 1.96 * se, 3), round(center + 1.96 * se, 3)) == [
        (0.518, 0.700),
        (0.549, 0.783),
        (0.509, 0.777),
    ][j]
# Assume first rate is specificity even in duplicated Sen columns for M2 and M3.
rates = [
    (0.894, 0.771, 0.817),
    (0.936, 0.771, 0.841),
    (0.783, 0.765, 0.750),
    (0.652, 0.941, 0.750),
    (0.824, 0.867, 0.531),
    (0.882, 0.800, 0.625),
]
for i, (s, t, a) in enumerate(rates):
    neg, pos = n[(i // 2) * 2 : (i // 2) * 2 + 2]
    tn, tp = round(s * neg), round(t * pos)
    assert (round(tn / neg, 3), round(tp / pos, 3)) == (s, t)
    assert tn + tp == [69, 71, 31, 31, 27, 27][i]
    assert round((tn + tp) / (pos + neg), 3) != a
assert [round(j / d, 3) for j, d in [(40, 51), (44, 47), (24, 26), (19, 24)]] == [
    0.784,
    0.936,
    0.923,
    0.792,
]
assert [round(100 * j / d, 1) for j, d in [(6, 225), (4, 110), (6, 200), (0, 25)]] == [
    2.7,
    3.6,
    3.0,
    0.0,
]
cs = rows("checks")
assert [x["id"] for x in cs] == [f"huvalidation-{i + 1:02}" for i in range(len(cs))]
cv = rows("coverage")
assert {v["outcome"] for v in cv} <= {"Checked", "Unresolved", "Not applicable"}
for d in ["1515519", "1544374"]:
    assert {v["area"] for v in cv if d in v["record"]} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
rows("passages")
print(
    "Aggregate reconstruction passed, including six preprint AUC intervals and the 2024 validation interval."
)
if len(sys.argv) < 2:
    sys.exit(0)
import itertools
import tempfile

import numpy as np
from docx import Document
from lxml import etree as et
from PIL import Image
from scipy.stats import chi2_contingency, fisher_exact

raw = Path(sys.argv[1])
for key, meta in receipts["items"].items():
    if meta.get("sha256"):
        assert hashlib.sha256((raw / key).read_bytes()).hexdigest() == meta["sha256"], (
            key
        )


def norm(x):
    return " ".join("".join(x.itertext()).split())


def xml(x):
    return et.parse(str(raw / x))


def gettxt(k):
    return subprocess.check_output(["pdftotext", "-layout", str(raw / k), "-"]).decode()


def doc(k, i):
    return Document(raw / k).tables[i]


tab1 = xml("hu").findall('.//table-wrap[@id="Tab1"]//tr')
c24 = [[norm(r[i]) for i in [1, 2, 4, 5]] for r in tab1[3:] if norm(r[1])]
assert len(c24) == 25
s2 = doc("40644_2024_766_MOESM1_ESM.docx", 1)
for j in (0, 1):
    assert [
        int(a) for r in s2.rows[1:] for a in r.cells[2 * j + 1].text.split()
    ] == hist[j]
    assert "myxoid chondrosarcoma" in s2.rows[-1].cells[2 * j].text.splitlines()[2]
s = doc("PMC11077743_40644_2024_705_MOESM1_ESM.docx", 1)
assert s.rows[5].cells[0].text == "Extraskeletal myxoid chondrosacamo"
assert [int(c.text) for c in s.rows[5].cells[1:4]] == [3, 3, 0]
print(
    "Yu S2 totals", [sum(int(r.cells[i].text) for r in s.rows[2:-1]) for i in (1, 2, 3)]
)
assert "6/225 (2.7)4/110 (3.6)6/200 (3)0/25 (0)" in norm(
    xml("PMC11161510").find(".//table-wrap")
)
assert any(
    "0.800 in the external" in norm(w) and "10.1002/mp.16136" in norm(w)
    for w in xml("PMC10914656").iter("tr")
)
assert "0.894" in norm(xml("PMC12650643").findall(".//body//p")[15])
assert "equal contribution note" in " ".join(gettxt("l36042117-0").split())
assert "Rad-T1CE" == doc("l35799035-0", 5).rows[2].cells[0].text
assert "Rad-T1W" in " ".join(
    p.text
    for p in Document(raw / "l35799035-0").paragraphs
    if p.text.startswith("Table S6")
)
assert json.loads((raw / "oc2").read_text()) == json.loads((raw / "oc3").read_text())
pub = norm(
    next(
        w
        for w in xml("overlap").iter("PubmedArticle")
        if w.findtext(".//PMID") == "36433749"
    ).find(".//Abstract")
)
assert re.findall(r"0\.\d{3}", pub) == [
    "0.918",
    "0.894",
    "0.609",
    "0.864",
    "0.841",
    "0.666",
    "0.843",
    "0.800",
    "0.643",
]
allcats = []
for key in ["preb", "pre"]:
    assert '"isWithdrawnOrRetracted":false' in (raw / key).read_text()
    t = gettxt(key + "pdf")
    assert t.count("\f") == 12
    assert "0.918 vs. 0.864 vs. 0.609" in " ".join(t.split())
    for j in (0, 1):
        q = [
            re.findall(r"\b\d+\b", a)
            for a in t.split("Summary of histologic types")[1]
            .split("LM: lung metastasis")[0]
            .splitlines()
        ]
        assert [int(a[j]) for a in q if len(a) == 2][1:] == hist[j]
    assert (
        "Extraskeletal myxoid chondrosarcoma 1 Extraskeletal myxoid chondrosarcoma 2"
        in " ".join(t.split())
    )
    age = next(l for l in t.splitlines() if "Age (Mean" in l)
    assert [float(x) for x in re.findall(r"5[0-9]\.\d+", age)] == means
    assert all(
        f"{v:.2f}" in norm(tab1[2]) for v in means[:4] + [14.91, 16.11, 13.30, 16.57]
    )
    cats = []
    for line in t.splitlines():
        v = re.findall(r"\d+ \(\d+\.\d\)", line)
        if len(v) in (4, 6):
            cats.append(v)
    assert len(cats) == 27
    assert [v[:4] for v in cats[:19] + cats[21:]] == c24
    allcats.append(cats)
    bad = []
    for i, v in enumerate(cats):
        for j, a in enumerate(v):
            z, p = re.findall(r"[\d.]+", a)
            if abs(100 * int(z) / n[j] - float(p)) > 0.05:
                bad.append((i, j))
    assert bad == [(10, 1), (11, 0), (11, 1), (12, 1)]
    cuts = [0, 2, 4, 6, 8, 10, 12, 15, 17, 19, 21, 24, 27]
    for i, (start, end) in enumerate(itertools.pairwise(cuts)):
        counts = np.array([[int(c.split()[0]) for c in row] for row in cats[start:end]])
        assert counts.sum(0).tolist() == n[: counts.shape[1]]
        if i < 9:
            table = counts[:, 4:]
            table = table[table.sum(1) > 0]
            if i != 1:
                assert [0.266, None, 0.092, 0.513, 0.291, 0.265, 0.529, 0.229, 0.088][
                    i
                ] in (
                    round(fisher_exact(table).pvalue, 3),
                    round(chi2_contingency(table, correction=False).pvalue, 3),
                )
    features = np.array(
        [
            list(map(float, re.findall(r"-?\d+\.\d+", l)))
            for l in t.splitlines()
            if l.count("±") == 2
        ]
    )
    assert features.shape == (15, 6)
    for i, (_, _, _, _, auc, p) in enumerate(features):
        pairs = n[i % 3 * 2] * n[i % 3 * 2 + 1]
        assert abs(round(2 * pairs * auc) / (2 * pairs) - auc) < 0.000501
    for i in range(3):
        z = (
            np.array([0.939, -0.627, -1.252, -1.462, 1.309]) @ features[i::3, [0, 2]]
            - 0.341
        )
        assert z[0] < -50
    assert features[:, 5].tolist() == [
        0.001,
        0.002,
        0.001,
        0.001,
        0.725,
        0.014,
        0.001,
        0.003,
        0.004,
        0.016,
        0.290,
        0.058,
        0.015,
        0.191,
        0.097,
    ]
    assert features[11, 2] > features[11, 0] and features[14, 2] < features[14, 0]
    print(key, "feature P and rank checks", features[:, 4].tolist())
    modelrows = 0
    for l in t.splitlines():
        if re.match(r"^ *M[23] +0\.", l) and len(re.findall(r"0\.\d+", l)) == 12:
            modelrows += 1
            start = int(l.strip()[1]) - 2
            for i in range(start, 6, 2):
                s1, t1, a = rates[i]
                assert f"{intervals[i][0]:.3f} {a:.3f} {s1:.3f} {t1:.3f}" in " ".join(
                    l.split()
                )
    assert modelrows == 2
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(
            ["pdfimages", "-png", str(raw / (key + "pdf")), d + "/img"], check=True
        )
        img = np.asarray(Image.open(d + "/img-002.png").convert("RGB"), dtype=int)
        for i, (x0, x1, y) in enumerate(
            [(37, 398, 136), (446, 810, 136), (855, 1189, 158)]
        ):
            m = sum(n[2 * i : 2 * i + 2])
            pos = []
            for j in range(m):
                v = img[y - 38 : y + 38, int(x0 + (x1 - x0) * (j + 0.5) / m)]
                b = v[:, 0] - v[:, 2]
                assert abs(b).max() > 35
                if -b.min() > b.max():
                    pos.append(j)
            assert len(pos) == n[2 * i + 1]
            assert sum(j - rank for rank, j in enumerate(pos)) == [1470, 329, 208][i]
assert allcats[0] == allcats[1]
image = np.array(
    Image.open(raw / "40644_2024_766_Fig4_HTML.jpg").convert("RGB"), dtype=int
)
for i, h in enumerate(red):
    v = image[:296, 410 + 14 * i : 414 + 14 * i]
    yy = np.where((v[:, :, 0] - v[:, :, 1] > 60) & (v[:, :, 0] - v[:, :, 2] > 60))[
        0
    ].min()
    assert abs(294 - 268 * h / 17 - yy) < 3
print("Source replay passed.")
