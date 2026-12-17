"""Replay aggregate consistency checks. Optional raw directory enables source checks."""

import csv
import json
import re
import sys
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

here = Path(__file__).resolve().parent
g = ["36343656", "39192597", "38495036"]
pmcs = ["PMC9817485", "PMC11695168", "PMC10943519"]


def norm(elt):
    return " ".join("".join(elt.itertext()).split())


def read(f):
    with (here / (f + ".csv")).open(encoding="utf8") as fp:
        return list(csv.DictReader(fp))


def tables(article):
    return [
        [[norm(z) for z in row] for row in block.iter("tr")]
        for block in article.iter("table-wrap")
    ]


def eq(dose, n, a):
    return dose * (dose / n + a) / (2 + a)


def counts(t, lo, hi):
    return [int(x[1].split()[0]) for x in t[lo : hi + 1]]


groups = {
    "age": [(61, 38), (59, 35)],
    "sex": [(50, 26), (70, 35)],
    "BMI": [(64, 30), (56, 32)],
    "diabetes": [(105, 28), (15, 57)],
    "smoking": [(79, 31), (41, 32)],
    "ECOG": [(113, 31), (7, 31)],
    "site": [(20, 5), (78, 35), (22, 41)],
    "excision": [(69, 31), (51, 32)],
    "size": [(80, 28), (40, 38)],
    "presentation": [(108, 32), (12, 25)],
    "modality": [(57, 30), (55, 31), (5, 20), (3, 67)],
    "interval": [(113, 32), (7, 14)],
    "margin": [(12, 43), (108, 30)],
    "closure": [(95, 32), (25, 29)],
    "chemotherapy": [(81, 30), (39, 34)],
}


def gap(a, b, c):
    return a, b - a, c - b, 37 - c


def eligible(n, p, es, cs):
    at = n
    survival = 1.0
    for j, d in enumerate(es):
        if d > at:
            return False
        if d:
            survival *= 1 - d / at
        at -= d + (j in cs)
        if at < 0:
            return False
    return abs((1 - survival) * 100 - p) < 0.50000001


def find(rows, bins, cs):
    n, p = rows[0]
    if len(rows) == 1:
        if eligible(n, p, bins, cs):
            return [(n, bins, cs)]
        return
    for which in product((0, 1), repeat=len(cs)):
        used = tuple(i for i, a in zip(cs, which) if a)
        left = tuple(i for i in cs if i not in used)
        for d in range(
            max(0, int((n - len(used)) * (p - 0.5) / 100)),
            min(sum(bins), n - len(used), int(n * (p + 0.5) / 100)) + 1,
        ):
            if d < (n - len(used)) * (p - 0.5) / 100:
                continue
            for a, b, c in product(*(range(min(x, d) + 1) for x in bins[:3])):
                rem = d - a - b - c
                if 0 <= rem <= bins[3] and eligible(n, p, (a, b, c, rem), used):
                    other = find(
                        rows[1:],
                        tuple(y - x for x, y in zip((a, b, c, rem), bins)),
                        left,
                    )
                    if other:
                        return [(n, (a, b, c, rem), used)] + other


def test(totals):
    result = {}
    for key, rows in groups.items():
        result[key] = find(sorted(rows), gap(*totals), (0, 1, 2))
    return result


def original():
    assert 157 - sum([2, 4, 18, 5, 4, 2, 1, 1]) == 120
    assert [round(eq(42.75, 15, a), 2) for a in (5, 3)] == [47.94, 50.02]
    assert (94 + 412, 31 + 113) == (506, 144)
    assert round(171 / 531, 3) == 0.322
    assert round(171 * 360 / (531**2 * 532), 8) == 0.00041039
    assert 37 / 120 < 1 - 101 / 120 * 80 / 98 < 0.313
    # A possible order statistic construction including median and quartiles.
    days = [25] * 10 + [37] * 9 + [45] * 4 + [59] * 9 + [90] * 5
    assert [sum(d < death for d in days) for death in (39, 49, 76)] == [19, 23, 32]
    results = test((19, 23, 32))
    assert [k for k, v in results.items() if not v] == ["age"]
    assert {n: sum(v) for n, v, c in results["site"]} == {20: 1, 22: 9, 78: 27}
    assert 28 / 78 > 0.355
    # Even assigning all censors before all events cannot lower the combined
    # event count enough for the age strata to fit 37 (generous lower bounds).
    assert all((61 - c) * 0.375 + (59 - (3 - c)) * 0.345 > 37 for c in range(4))
    assert (
        round(12 / 37 * 100) == 32 and 12 / 120 == 0.1 and round(100 * 45 / 120) == 38
    )


base = [
    [50, 69],
    [19, 22, 78],
    [9, 28, 68, 14],
    [12, 107],
    [38, 81],
    [106, 13],
    [78, 41],
    [36, 3, 80],
]
# Row groups in Table 2. Columns in increasing time order.
late = [
    [[22, 33, 43, 51], [68, 54, 37, 23], [13, 9, 7, 4], [1, 3, 0, 1], [1, 1, 1, 1]],
    [[50, 62, 71, 68], [53, 35, 15, 8], [1, 2, 1, 1], [0] * 4, [1, 1, 0, 0]],
    [[51, 61, 56, 57], [51, 33, 30, 19], [3, 6, 2, 1], [0] * 4, [0] * 4],
    [[61, 65, 72, 66], [37, 30, 13, 9], [6, 5, 3, 2], [1, 0, 0, 0], [0] * 4],
    [[72, 75, 74, 69], [29, 20, 13, 8], [3, 2, 1, 0], [0] * 4, [0] * 4],
]


def update():
    assert all(sum(x) == 119 for x in base)
    assert [round(x * 100 / 119) for x in base[1]] == [16, 18, 66]
    assert 57 + 54 + 3 + 5 == 119 and round(100 * 107 / 119) == 90
    assert [round(1400 / d, 1) for d in (23, 22)] == [60.9, 63.6]
    assert (round(1100 / 119, 1), round(1100 / 15, 1)) == (9.2, 73.3)
    assert (5 + 1 + 1, round(2300 / 119)) == (7, 19)
    totals = [[sum(v) for v in zip(*rows)] for rows in late]
    assert totals == [
        [105, 100, 88, 80],
        [105, 100, 87, 77],
        [105, 100, 88, 77],
        [105, 100, 88, 77],
        [104, 97, 88, 77],
    ]
    assert [sum(v) for v in zip(*late[0][2:])] == [15, 13, 8, 6]
    assert [sum(v[2] for v in rows[2:]) for rows in late] == [8, 1, 2, 3, 1]
    assert [
        round(100 * x / n)
        for x, n in (
            (83, 105),
            (45, 88),
            (15, 105),
            (13, 100),
            (8, 88),
            (1, 88),
            (2, 88),
            (3, 88),
        )
    ] == [79, 51, 14, 13, 9, 1, 2, 3]
    assert (8 * 26.5 + 80 * 29.35) / 88 < 29.15
    assert [
        round(x * 100 / n, 1)
        for x, n in [(27, 73), (6, 57), (3, 57), (11, 73), (23, 73), (13, 73)]
    ] == [37.0, 10.5, 5.3, 15.1, 31.5, 17.8]


hard1 = [
    [21, 32],
    [47, 6],
    [9, 6, 5, 4, 3, 3, 3, 3, 3, 2] + [1] * 8 + [4],
    [7, 11, 22, 8, 5],
    [6, 2, 1],
    [3, 19, 24, 2, 5],
    [4, 13, 31, 5],
]
hard2 = [
    [18, 35],
    [2, 2, 1, 1, 1, 46],
    [2, 2, 1, 1, 48],
    [2, 2, 49],
    [13, 19, 21],
    [7, 15, 31],
    [7, 15, 31],
]


def hard():
    assert list(map(sum, hard1)) == [53, 53, 53, 53, 9, 53, 53]
    assert list(map(sum, hard2)) == [53, 53, 54, 53, 53, 53, 53]
    assert [round(100 * n / 53, 1) for n in (1, 33, 45, 31, 15, 7, 4)] == [
        1.9,
        62.3,
        84.9,
        58.5,
        28.3,
        13.2,
        7.5,
    ]
    assert 21 - 1 - 2 > 15 and 7 + 6 - (53 - 44) == 4
    assert [[round(eq(x, 28, a), 2) for a in [10, 4]] for x in [63, 64.4, 70]] == [
        [64.31, 65.62],
        [66.01, 67.62],
        [72.92, 75.83],
    ]
    assert 1302 - 1084 == 218
    assert 2 / 2**5 == 0.0625 and all(abs(k / 64 - 0.689) > 0.0005 for k in range(65))
    savings = [x - 17515 for x in (20166, 20810, 21850)]
    assert (
        min(savings),
        max(savings),
        round(sum(x * y for x, y in zip(savings, [31, 15, 7])) / 53),
    ) == (2651, 4335, 3056)
    # Fixed-entry OS has three visibly separate declines before the 12-month tick.
    assert 53 - 3 < 51
    assert [
        round(100 * (1 - (y - top) / 200), 1)
        for y, top in [(55, 26), (38, 23), (389, 325)]
    ] == [85.5, 92.5, 68.0]


def source(raw, book):
    def j(k):
        return json.loads((raw / k).read_text(encoding="utf8"))

    for key, entry in book["items"].items():
        if entry.get("sha256"):
            assert sha256((raw / key).read_bytes()).hexdigest() == entry["sha256"], key
    assert all(
        j(k)["message"]["total-results"] == 0
        for k in ["hyupdates", "updates2", "updates3"]
    )
    ct = j("ctg")["protocolSection"]
    assert ct["designModule"]["enrollmentInfo"]["count"] == 122
    assert (
        "120 days after surgery"
        in ct["outcomesModule"]["primaryOutcomes"][0]["timeFrame"]
    )
    assert "EQ5D" in str(ct["outcomesModule"])
    assert b".docx" not in (raw / "hylisting").read_bytes() and not (
        raw / "hysupp"
    ).read_bytes().startswith(b"PK")
    for key in ("refs", "refs3"):
        for r in ET.parse(raw / key).iter("PubmedArticle"):
            pid = r.findtext("./MedlineCitation/PMID")
            if pid == "12103287":
                assert "31 (35%) of 88" in norm(r)
            if pid == "17036354":
                assert "412 patients" in norm(r) and "113 (27%)" in norm(r)
            if pid == "34246048":
                assert "3.29" in norm(r)
    a, b, h = articles = [ET.parse(raw / q) for q in pmcs]
    assert [len(list(v.iter("ref"))) for v in articles] == [30, 24, 37]
    assert [len(list(v.iter("fig"))) for v in articles] == [1, 0, 2]
    assert [len(list(v.iter("supplementary-material"))) for v in articles] == [1, 0, 1]
    for paper, pid in zip(articles, g):
        assert pid in [norm(x) for x in paper.iter("article-id")]
    for paper, phrases in [
        (
            a,
            [
                "171 of 531",
                "0·000388",
                "37 days",
                "49 and 76 days",
                "39 days after",
                "V35 Gy < 65%",
            ],
        ),
        (
            b,
            [
                "n=14, 64%",
                "23 (19%)",
                "all patients exceeds 36 months",
                "65% of the volume",
                "FACT-G",
            ],
        ),
        (
            h,
            [
                "Thirty-one patients (45%)",
                "15 patients (19%)",
                "7 patients (36%)",
                "86% stage II-IV",
                "3.29 Gy",
            ],
        ),
    ]:
        body = norm(paper.getroot())
        for p in phrases:
            assert p in body, p
    rates = [
        tuple(map(int, x[1:3])) for x in tables(a)[2] if len(x) > 2 and x[1].isdigit()
    ]
    assert rates == [z for v in groups.values() for z in v]
    t1, t2, t3, t4 = tables(b)
    assert [
        counts(t1, l, r)
        for l, r in [
            (8, 9),
            (11, 13),
            (15, 18),
            (23, 24),
            (26, 27),
            (29, 30),
            (32, 33),
            (35, 37),
        ]
    ] == base
    assert [
        [[int(z) for z in r[1:]] for r in t2[i : i + 5]] for i in [3, 10, 16, 22, 28]
    ] == late
    for k, (lo, hi) in enumerate([(1, 100), (7, 30), (13, 108)]):
        ns = list(map(int, t3[lo + 1][1:]))
        assert ns == [[91, 11, 27, 33], [119, 104, 94, 88], [97, 15, 26, 41]][k]
        for med, avg, iq in zip(*(row[1:] for row in t3[lo + 2 : lo + 5])):
            left, right = map(float, iq.split("–"))
            assert 0 <= left <= float(med) <= right <= hi and 0 <= float(avg) <= hi
        assert [float(y.lstrip("<")) < 0.05 for y in t3[lo + 5][2:]] == [
            False,
            k > 0,
            k > 0,
        ]
        row = t4[2 + k * 3]
        for m in (1, 3, 5):
            assert 0 <= float(row[m]) < float(t4[3 + k * 3][m]) <= hi
            assert (float(row[m + 1].lstrip("<")) < 0.05) == (
                k == 1 or (k == 0 and m == 3)
            )
    assert [t3[10][-1], t4[5][5], t4[6][5]] == ["29.2", "26", "29.3"]
    t1, t2, t3 = tables(h)
    assert [
        counts(t1, l, r)
        for l, r in [(3, 4), (6, 7), (9, 27), (29, 33), (35, 37), (39, 43), (46, 49)]
    ] == hard1
    assert [
        counts(t2, l, r)
        for l, r in [(2, 3), (5, 10), (12, 16), (18, 20), (22, 24), (26, 28), (30, 32)]
    ] == hard2
    assert t1[21][0] == "Extraskeletal myxoid chondrosarcoma"
    assert [int(y[1]) for y in t3[1:]] == [10, 7, 7, 7, 7, 7, 7, 8, 5, 10, 10]
    for idx, row in enumerate(t3[1:], 1):

        def nums(s):
            return [
                float(x)
                for x in re.findall(
                    r"-?\d+(?:\.\d+)?",
                    re.sub(r"(?<=[%0-9])-", " ", s.replace("–", "-")),
                )
            ]

        val = nums(row[2])[0]
        l, r = nums(row[3])[:2]
        assert (l <= val <= r) == (idx != 7)
        if idx == 7:
            assert (l, r, val) == (4.74, 4.10, 2.29)
    with ZipFile(raw / "doc3") as z:
        sup = ET.fromstring(z.read("word/document.xml"))
        allhrs = []
        for tr in sup.iterfind(".//{*}tr"):
            row = [norm(x) for x in tr.findall("./{*}tc")]
            if len(row) != 5:
                continue
            for jx in (1, 3):
                hit = re.fullmatch(r"([\d.]+) \(([\d.]+)-([\d.]+)\)", row[jx])
                if not hit:
                    continue
                hr, l, r = map(float, hit.groups())
                assert l <= hr <= r and (r < 1 or l > 1) == (float(row[jx + 1]) < 0.05)
                allhrs.append((jx, hr))
        assert [hr for i, hr in allhrs if i == 3] == [3.49, 7.13, 0.34]
        assert len(allhrs) == 17, len(allhrs)
    from PIL import Image

    with Image.open(raw / "fig31") as im:
        assert im.size == (754, 593)
        bw = im.convert("L")
        for x, y in [(88, 30), (113, 34), (150, 37), (250, 55), (639, 38), (455, 389)]:
            assert min(bw.getpixel((x, b)) for b in range(y - 1, y + 2)) < 175, (x, y)
    with Image.open(raw / "fig32") as im:
        assert im.size == (750, 1301)
        ink = [
            y
            for y in range(1100, 1200)
            if (p := im.getpixel((502, y)))[1] - max(p[0], p[2]) > 55
        ]
        assert min(ink) == 1127 and max(ink) == 1174
    for row in read("passages"):
        pmc, ref, _, pid, num, *_ = row["locator"].split()
        doc = ET.parse(raw / pmc)
        assert row["record"][5:] in [norm(x) for x in doc.iter("article-id")]
        assert len(doc.findall(f'.//body//xref[@rid="{ref}"]')) == int(num[1:])
        assert (
            pid[5:] in norm(doc.find(f'.//ref[@id="{ref}"]'))
            or book["identifiers"][pid[5:]]["doi"].lower()
            in norm(doc.find(f'.//ref[@id="{ref}"]')).lower()
        )
    for key, s in [
        ("PMC10997691", "37% major wound complications"),
        ("PMC11417144", "FU time of 16 months"),
        ("PMC13426042", "grade 4) in 2%"),
        ("PMC13455471", "strictly excluded"),
        ("PMC11219937", "wound complications in 38%"),
    ]:
        assert s in norm(ET.parse(raw / key).getroot())
    print(
        "Verified source receipts, clinical tables, model, figure anchors and passage links"
    )


if __name__ == "__main__":
    book = json.loads((here / "sources.json").read_text(encoding="utf8"))
    cs = read("checks")
    assert [r["id"] for r in cs] == [f"hyport-{i + 1:02}" for i in range(len(cs))]
    assert all(all(r.values()) and r["report"][5:] in g for r in cs)
    for pid in g:
        assert {
            r["area"] for r in read("coverage") if r["record"] == "PMID:" + pid
        } == {"text", "tables", "figures", "supplements", "linked sources", "results"}
    assert len(read("references")) == 91
    assert len(read("passages")) == 56
    assert Counter(r["receipt"] for r in read("discovery")) == {
        "works1": 102,
        "works2": 23,
        "sem1": 78,
        "sem2": 23,
        "sem3": 10,
        "cite1": 68,
        "cite2": 10,
        "cite3": 2,
        "cited1": 81,
        "cited2": 20,
        "cited3": 4,
    }
    original()
    update()
    hard()
    print(
        f"{len(cs)} clinical checks. Arithmetic, table structure and timing scenario pass."
    )
    if len(sys.argv) > 1:
        source(Path(sys.argv[1]), book)
