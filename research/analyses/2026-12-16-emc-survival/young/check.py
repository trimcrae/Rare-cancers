"""Audit published comparisons for Younger et al., with optional source checks."""

import csv
import hashlib
import json
import math
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


meta = json.loads((here / "sources.json").read_text())
rows = read("groups.csv")
cites = read("citations.csv")
claims = read("checks.csv")
assert [v["id"] for v in claims] == [f"young-{i:02}" for i in range(1, 35)]
assert all(v["report"] in {x["doi"] for x in meta["papers"].values()} for v in claims)
groups = {r["group"]: r for r in rows}
assert len(groups) == len(rows) == 23 and sum(int(r["n"]) for r in rows) == 455
assert sum(int(r["n"]) for r in rows if not r["results_median"]) == 147
wrong = []
pairs = []
for g, r in groups.items():
    order = list(
        map(float, [r[k] for k in ("low", "p25", "appendix_median", "p75", "high")])
    )
    if sorted(order) != order:
        wrong.append(g)
    if r["results_median"]:
        pairs.append((g, float(r["results_median"]) - order[2]))
assert wrong == ["Phyllodes tumor"]
assert (39 + 197) / 20 == 11.8 and len(pairs) == 8
assert sum(v > 0 for g, v in pairs) == 7 and [g for g, v in pairs if v < 0] == ["MPNST"]
assert 12.9 + 0.05 < 13.7 - 0.05 and 1 - Fraction(16, 33) > Fraction(1, 2)
assert [g for g, v in pairs if abs(v) >= 2] == [
    "Leiomyosarcoma",
    "Synovial sarcoma",
    "Nonmyxoid liposarcoma",
]


# Five distinct times under a sample-quantile convention with p25 and p75 at ranks two and four.
def med(flags):
    s = Fraction(1)
    for i, flag in enumerate(flags):
        s *= 1 - Fraction(flag, 5 - i)
        if s <= Fraction(1, 2):
            return i + 1
    return None


assert int(groups["EMC"]["n"]) == 5
assert Counter(med(a) for a in product((0, 1), repeat=5)) == {
    3: 8,
    4: 12,
    5: 6,
    None: 6,
}
assert Counter(med((1, 1) + a) for a in product((0, 1), repeat=3)) == {
    3: 4,
    4: 2,
    5: 1,
    None: 1,
}


def possible(k, pct, n=455):
    return [m for m in range(k, n + 1) if abs(100 * k / m - pct) < 0.5]


assert 147 + 308 == 306 + 112 + 37 == 125 + 160 + 170 == 233 + 222 == 455
assert 58 + 103 + 184 + 110 == 455
assert [round(100 * 184 / d) for d in [455, 345]] == [40, 53]
assert [round(100 * 13 / d) for d in [33, 20]] == [39, 65]
assert round(26800 / 455) == 59 and round(19100 / 455) == 42
assert round(9300 / 455, 1) == 20.4 and round(9300 / 395, 1) == 23.5
regimens = [
    0,
    82,
    30,
    86,
    6,
    10,
    7,
    8,
    11,
    10,
    3,
    9,
    6,
    9,
    2,
    9,
    16,
    8,
    6,
    10,
    20,
    13,
    5,
    0,
]
assert sum(regimens[i] for i in (1, 3, 6, 7, 9, 17, 19)) == 211
assert sum(regimens[i] for i in (3, 5, 7, 8, 9, 10, 11, 12, 17, 18, 19, 20)) == 187
assert sum(regimens) == 366 and round(18700 / 366) == 51 and 395 - 366 == 29
assert round(21100 / 455) == 46 and round(21100 / 366) == 58
assert sum([39, 35, 20, 10, 4, 1]) == 109 and 109 - 93 >= 14
assert [round(100 * 95 / d, 1) for d in (325, 366, 395)] == [29.2, 26.0, 24.1]
assert (min(possible(95, 27)), max(possible(95, 27))) == (346, 358)
assert (min(possible(100, 31)), max(possible(100, 31))) == (318, 327)
assert 220 in set(possible(28, 13)) & set(possible(68, 31))
assert 108 in possible(39, 36)
bins = [32, 49, 38, 28, 18, 158]
assert [sum(bins[: i + 1]) for i in range(6)] == [32, 81, 119, 147, 165, 323]
assert [round(100 * i / 455) for i in [32, 81, 119, 147, 165, 323]] == [
    7,
    18,
    26,
    32,
    36,
    71,
]
assert [round(100 * i / 299) for i in [62, 66]] == [21, 22]
assert sum(bins[:4]) < (sum(bins) + 1) // 2 <= sum(bins[:5]) and sum(bins) <= 395
assert 20 + 48 == 68 and round(22 - 20.1, 1) == 1.9 and 22 - 15 == 7
# Check whether a rounded HR, CI and p can coexist under a two-sided Wald model.
cox = [
    (1.41, 1.12, 1.77, 0.003),
    (1.88, 1.41, 2.50, 0),
    (1.60, 1.18, 2.17, 0.002),
    (1.48, 1.04, 2.11, 0.031),
    (1.42, 1.12, 1.81, 0.004),
    (1.39, 1.01, 1.92, 0.043),
    (2.35, 1.81, 3.05, 0),
]


def feasible(hr, lo, hi, p):
    for i, j in product(range(-49, 50), repeat=2):
        a, b = lo + i / 10000, hi + j / 10000
        h = math.sqrt(a * b)
        if abs(h - hr) >= 0.005:
            continue
        se = math.log(b / a) / (2 * 1.95996398454)
        probability = math.erfc(abs(math.log(h) / se) / math.sqrt(2))
        if (p == 0 and probability < 0.001) or abs(probability - p) < 0.0005:
            return True
    return False


assert all(feasible(*v) for v in cox)
assert len(cites) == len({v["pmcid"] for v in cites}) == 15


def plots(raw):
    import numpy as np
    from PIL import Image

    gray = np.asarray(Image.open(raw / "fig1"))
    assert gray.shape == (1096, 784)
    # Figure 1b. Horizontal ticks 209 and 761 correspond to 0 and 300 months.
    for y, expected in [
        (976, [4.1, 33.9, 59.2, 73.4, 81.7]),
        (721, [3.9, 11.8, 19.7]),
        (739, [0.2, 5.8, 12.9, 26.1]),
    ]:
        for h in (2, 3):
            v = (
                np.where(np.median(gray[y - h : y + h + 1, 200:], axis=0) < 130)[0]
                + 200
            )
            centers = [
                float(np.mean(k)) for k in np.split(v, np.where(np.diff(v) > 1)[0] + 1)
            ]
            for x, month in zip(centers, expected):
                assert abs(x - (209 + month * 552 / 300)) < 1.6, (x, month)
            assert len(centers) >= len(expected)
            if y == 721:
                assert max(centers) < 250
            if y == 739:
                assert abs(centers[2] - (209 + 13.7 * 552 / 300)) > 1.6
                assert abs(centers[2] - 232) < 0.51
    bars = np.asarray(Image.open(raw / "fig2"))
    assert bars.shape == (504, 750, 3)
    # Check colors at +/- 6 columns, staying away from bar boundaries.
    for x, top, stable in [
        (130, 39, 199),
        (242, 168, 321),
        (355, 306, 382),
        (468, 368, 412),
        (578, 416, 435),
        (693, 423, 438),
    ]:
        for dx in (-6, 0, 6):
            r, g, b = bars[:439, x + dx, :].astype(int).T
            blue = np.where((b - r > 70) & (b > g))[0]
            assert (
                abs(int(blue.min()) - top) <= 1
                and abs(int(blue.max()) + 1 - stable) <= 1
            )
    for dy in (-1, 0, 1):
        for dz in (-1, 0, 1):
            scale = 350 / (439 + dy - 7 - dz)
            assert 322 < (439 + dy - 39) * scale < 328
            assert 27 < 100 * 95 / ((439 + dy - 39) * scale) < 30
            assert 0.34 < (439 + dy - 412) / (439 + dy - 368) < 0.41
            assert 0.39 < (439 + dy - 382) / (439 + dy - 306) < 0.46


def c(x):
    return " ".join(" ".join(x.itertext()).split())


def check_archive(raw):
    for k, v in meta["files"].items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k

    def xml(k):
        return ET.parse(raw / k)

    def js(k):
        return json.loads((raw / k).read_text())

    assert js("versions")["records"][0]["versions"][0]["pmcid"] == "PMC7757586.1"
    for k in [
        "notice",
        *[
            p
            for p in meta["files"]
            if p.endswith(".updates") and "sha256" in meta["files"][p]
        ],
    ]:
        assert js(k)["message"]["total-results"] == 0
    assert not xml("pm").findall(".//CommentsCorrections")
    assert js("oa")["cited_by_count"] == 23
    assert {a.text for a in xml("cite").findall(".//Link/Id")} == {
        meta["papers"][r["pmcid"]]["pubmed_url"].split("/")[-2] for r in cites
    }
    for r in cites:
        x = xml(r["pmcid"])
        assert (
            x.findtext('front/article-meta/article-id[@pub-id-type="doi"]') == r["doi"]
        )
        assert any(
            "32379517" in c(i) or "jayao.2020.0010" in c(i).lower()
            for i in x.iter("ref")
        )
    for p, terms in {
        "PMC10123678": ["study of 68", "15.0 months", "22 months"],
        "PMC11102500": ["chemoresistant in AYA patients"],
        "PMC12589223": ["15 and 39 years", "chemoresistant"],
        "PMC10598203": ["third (less than 50%)", "(<25%)"],
        "PMC5574947": ["42 ESMC", "72 EMC", "Royal Marsden"],
        "PMC2779719": ["Royal Marsden", "1975 and 2006"],
    }.items():
        s = c(xml(p).find("body"))
        for t in terms:
            assert t in s, (p, t)
    x = xml("PMC7757586")
    tb = [[[c(a) for a in r] for r in t.iter("tr")] for t in x.iter("table-wrap")]
    for i, r in zip(tb[5][1:], rows, strict=True):
        assert i == list(r.values())[:-1], i
    assert [int(row[1]) for row in tb[2][1:]] == regimens[1:]
    assert [sum(map(int, q)) for q in list(zip(*tb[2][1:], strict=True))[1:]] == [
        366,
        239,
        118,
        62,
        21,
    ]
    assert [int(r[1].split()[0]) for r in tb[3][1:]] == bins
    assert [(r[1], r[2]) for r in tb[4][1:] if len(r) == 3 and r[1]] == [
        (f"{p:.3f}" if p else "<0.001", f"{hr:.2f} ({lo:.2f}–{hi:.2f})")
        for hr, lo, hi, p in cox
    ]
    body = c(x.find("body"))
    assert all(
        s in body
        for s in [
            "15.8–22.0",
            "15.8–22.2",
            "overall response rate 27%",
            "100, 31%",
            "HR 1.7",
            "censored at last follow-up",
        ]
    )
    for r in rows:
        if r["results_median"]:
            assert r["results_median"] in body
    assert "Age (years)" in c(x.find('.//fig[@id="f1"]')).split("(b)")[1]

    def pdf(name):
        return (
            subprocess.check_output(["pdftotext", "-layout", str(raw / name), "-"])
            .decode()
            .split("\f")
        )

    article = pdf("pdf")
    assert len(article) >= 11 and "117.8" in article[10] and "59.2" in article[10]
    supp = " ".join(pdf("s")[0].split())
    for term in [
        "First 39 Second 35 Third 20 Fourth 10 Fifth 4 Sixth 1",
        "Ewing sarcoma 7 1 0 1 0 1",
        "Leiomyosarcoma 18 19",
    ]:
        assert term in supp, term
    assert "EMC" not in supp and "extraskeletal myxoid" not in supp
    plots(raw)


if len(sys.argv) > 1:
    check_archive(Path(sys.argv[1]))
print(
    "23 histology groups, 8 paired medians, 32 conditional event patterns, 7 Cox rows and 15 linked citations"
)
