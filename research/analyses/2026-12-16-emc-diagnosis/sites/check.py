"""Infer compatible integer reporting denominators under independent 2x2 log-Wald intervals."""

import csv
import hashlib
import json
import sys
import zipfile
from collections import defaultdict
from itertools import product
from math import log
from pathlib import Path
from statistics import NormalDist
from xml.etree import ElementTree as E

import numpy as np

here = Path(__file__).resolve().parent
with (here / "node.csv").open() as f:
    base = list(csv.DictReader(f))
cols = [(int(r["negative"]), int(r["positive"])) for r in base]
assert len(base) == 14 and tuple(map(sum, zip(*cols, strict=True))) == (16037, 979)
assert all(
    abs(float(r["rate_percent"]) - 100 * y / (n + y)) < 0.005001
    for r, (n, y) in zip(base, cols, strict=True)
)
data = [
    (6.238, 4.112, 9.462),
    (0.757, 0.290, 1.974),
    (3.131, 1.627, 6.025),
    (3.589, 2.292, 5.619),
    (19.470, 11.484, 33.007),
    (7.367, 4.411, 12.304),
    (3.125, 1.934, 5.051),
    (4.854, 2.693, 8.747),
    (12.963, 7.259, 23.149),
    (2.688, 1.208, 5.978),
    (8.353, 5.152, 13.545),
]
rows = [2, 12, 9, 6, 0, 3, 7, 5, 1, 8]
other = [
    sum(x[i] for x in cols[4:5] + cols[10:11]) + v for i, v in enumerate([819, 102])
]
caps = [cols[j] for j in rows] + [tuple(other)]


def expand(lo, hi, *args):
    count = np.maximum(0, hi - lo + 1)
    ind = np.repeat(np.arange(len(count)), count)
    return tuple(x[ind] for x in args) + (
        lo[ind] + np.arange(len(ind)) - (np.cumsum(count) - count)[ind],
    )


CRITICAL = NormalDist().inv_cdf(0.975)


def pair(o, l, h, z=CRITICAL, maximum=(10463, 469, 10463, 469)):
    na, ka, xa, ya = maximum
    k, y = np.indices((ka, ya)).reshape(2, -1) + 1
    a = o - 0.0005
    b = o + 0.0005
    vmax = (log((h + 0.0005) / (l - 0.0005)) / (2 * z)) ** 2
    vmin = (log((h - 0.0005) / (l + 0.0005)) / (2 * z)) ** 2
    c = 1 / k + 1 / y
    use = c < vmax
    k = k[use]
    y = y[use]
    c = c[use]
    ns = (1 + a * k / y) / (vmax - c)
    mx = np.where(c >= vmin, na, (1 + b * k / y) / (vmin - c))
    k, y, n = expand(
        np.ceil(ns).astype(int), np.floor(np.minimum(mx, na)).astype(int), k, y
    )
    k, y, n, x = expand(
        np.ceil(n * y / (k * b)).astype(int),
        np.floor(np.minimum(n * y / (k * a), xa)).astype(int),
        k,
        y,
        n,
    )
    t = n * y / (k * x)
    sl = z * np.sqrt(1 / x + 1 / n + 1 / y + 1 / k)
    mask = (
        (abs(np.exp(-sl) * t - l) < 0.0005)
        & (abs(np.exp(sl) * t - h) < 0.0005)
        & (abs(t - o) < 0.0005)
    )
    v = defaultdict(list)
    for i in zip(n[mask], k[mask], x[mask], y[mask]):
        v[tuple(map(int, i[:2]))].append(tuple(map(int, i[2:])))
    return v


def supp(f):
    with zipfile.ZipFile(f) as z:
        r = E.fromstring(z.read("word/document.xml"))
    return [
        [
            "".join("".join(c.itertext()).strip().splitlines())
            for c in tr.findall("{*}tc")
        ]
        for tr in r.findall(".//{*}tr")
    ]


def intersect(lookups):
    for ref in set.intersection(*(set(c) for c in lookups)):
        for comparisons in product(*(c[ref] for c in lookups)):
            yield [ref, *comparisons]


def recover(z):
    options = [
        pair(*t, z, maximum=(*cols[11], *c)) for t, c in zip(data, caps, strict=True)
    ]
    first = [
        len(set.intersection(*(set(v) for v in options[:m]))) for m in range(1, 12)
    ]
    fits = list(intersect(options))
    print("Reference intersections", first)
    assert len(fits) == 1
    ns, ys = map(sum, zip(*fits[0], strict=True))
    assert (ns, ys) == (9906, 469)
    # A zero-event category can contribute only negatives. A common total is a hypothesis.
    nmax = ns + cols[-1][0]
    g = [(3.350, 2.013, 5.576), (8.584, 5.371, 13.721), (8.200, 5.178, 12.986)]
    grade = [
        row
        for row in intersect([pair(*r, z, maximum=(nmax, ys, nmax, ys)) for r in g])
        if sum(y for n, y in row) == ys and ns <= sum(n for n, y in row) <= nmax
    ]
    assert grade == [[(2373, 20), (2125, 60), (2170, 157), (3357, 232)]]
    total = sum(a + b for a, b in grade[0])
    assert total == 10494
    print("Histology", fits[0], "Grade", grade[0], "Total", total)
    # Hold out the other univariate groups with the inferred margins fixed.
    for counts, comparisons in [
        ([(5333, 236), (4692, 233)], [(1.122, 0.932, 1.350)]),
        ([(6742, 291), (3283, 178)], [(1.256, 1.038, 1.521)]),
        (
            [(2935, 70), (3067, 155), (4023, 244)],
            [(2.119, 1.591, 2.823), (2.543, 1.941, 3.331)],
        ),
        (
            [(1099, 42), (429, 50), (3655, 222), (4065, 128), (777, 27)],
            [
                (3.050, 1.994, 4.665),
                (1.589, 1.135, 2.225),
                (0.824, 0.578, 1.175),
                (0.909, 0.556, 1.487),
            ],
        ),
        ([(9026, 249), (999, 220)], [(7.983, 6.583, 9.680)]),
        (
            [(7678, 359), (1303, 70), (965, 36), (79, 4)],
            [(1.149, 0.883, 1.494), (0.798, 0.563, 1.131), (1.083, 0.394, 2.973)],
        ),
    ]:
        a, b = counts[0]
        assert (
            sum(y for n, y in counts) == ys and sum(n + y for n, y in counts) == total
        )
        for (n, y), target in zip(counts[1:], comparisons, strict=True):
            pred = (
                a
                * y
                / (n * b)
                * np.exp(np.array([0, -z, z]) * np.sqrt(1 / a + 1 / b + 1 / n + 1 / y))
            )
            assert max(abs(pred - target)) < 0.000501, (pred, target)
    return fits[0]


def archive(raw):
    for key, entry in json.loads((here / "sources.json").read_text())["items"].items():
        if "sha256" in entry:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == entry["sha256"]
            )
    assert (raw / "publisher").read_bytes() == (raw / "pdf").read_bytes()
    assert json.loads((raw / "notice").read_bytes())["message"]["total-results"] == 0
    doc = E.parse(raw / "PMC9303001")
    text = " ".join("".join(doc.find(".//body").itertext()).split())
    assert "2698 patients" in text and "remaining 15248" in text
    tables = [
        [["".join(c.itertext()).strip() for c in tr] for tr in tb.findall(".//tr")[1:]]
        for tb in doc.findall(".//table-wrap")
    ]
    assert len(tables) == 2
    assert [(name, int(n), int(y)) for name, n, y, _, _ in tables[1]] == [
        (r["histology"], x, y) for r, (x, y) in zip(base, cols, strict=True)
    ]
    sub = [supp(raw / f"s{i}")[1:] for i in range(1, 8)]
    assert [r[2:] for r in sub[0] if "chondrosarcoma" in str(r)] == [
        ["9231", "459", ".4"]
    ]
    assert [r[1:] for r in sub[1] if "chondrosarcoma" in str(r)] == [
        ["86", "78", "69", "63", "54", "45"]
    ]
    for r in sub[1]:
        p = [int(x) for x in r[1:] if x != "-"]
        assert p == sorted(p, reverse=True)
    for t, observed, expected in zip(
        [tables[0], *sub[2:]],
        [25, 6, 1, 1, 23, 7],
        [4299, 1160, 205, 1571, 2744, 102],
        strict=True,
    ):
        emc = [r for r in t if "extraskeletal myxoid chondrosarcoma" in r[0].lower()]
        assert len(emc) == 1 and list(map(int, emc[0][2:4])) == [
            observed,
            99 if observed == 7 else 164,
        ]
        rows = [r for r in t if not r[0].startswith("(")]
        assert sum(int(r[2]) for r in rows) == expected
        assert sum(int(r[3]) for r in rows) == (921 if observed == 7 else 35987)
        for _, n, y, m, pct in rows:
            assert (
                int(n) + int(y) == int(m)
                and abs(int(y) / int(m) * 100 - float(pct.strip("%"))) < 0.00501
            )
    assert sum(int(r[1]) for r in sub[-1]) == 819
    print("Confirmed seven supplementary tables and node counts")


if __name__ == "__main__":
    assert 115800 - 417 - 1668 == 113715 and 113715 - 30445 - 7166 - 3452 == 72652
    assert 72652 - 36665 == 35987 and 72652 - 54715 == 17937
    assert 14726 + 522 == 15248 and 2130 + 559 == 2689 == 17937 - 15248
    assert 522 + 559 == 1081 == 979 + 102 and 17016 + 921 == 17937
    assert abs(559 * 14726 / (522 * 2130) - 7.404) < 0.0005
    assert round(100 * 7 / 99, 2) == 7.07 and round(100 * 25 / 164, 2) == 15.24
    assert 23 + 6 - 25 == 4 and 25 - 6 == 19 and 23 - 6 - 1 - 1 == 15
    assert 31688 + 4299 == 35987 and 3190 + 854 + 238 + 17 == 4299
    assert 3190 + 2 * 854 + 3 * 238 + 4 * 17 == 1160 + 205 + 1571 + 2744 == 5680
    by_site = [
        [453, 243, 129, 77, 52, 26, 21, 14, 5, 1, 1],
        [61, 22, 11, 8, 7, 5, 4, 2, 1, 0, 0],
        [908, 603, 425, 298, 213, 145, 108, 67, 45, 24, 7],
        [1768, 879, 500, 299, 197, 139, 94, 76, 47, 31, 13],
    ]
    assert list(map(sum, zip(*by_site, strict=True))) == [
        3190,
        1747,
        1065,
        682,
        469,
        315,
        227,
        159,
        98,
        56,
        21,
    ]
    # Fix lung on records 0..22. By symmetry choose the number with overlapping bone,
    # then exhaust placements of the single brain and liver records.
    observed = set()
    lung = set(range(23))
    for overlap in range(4, 7):
        bone = set(range(overlap)) | set(range(23, 29 - overlap))
        for brain, liver in product(range(25), repeat=2):
            other = bone | {brain, liver}
            if len(lung | other) == 25:
                observed.add(len(lung - other))
    assert observed == {17, 18, 19}

    def chi(a, b, c, d):
        return (
            (a + b + c + d)
            * (a * d - b * c) ** 2
            / ((a + b) * (c + d) * (a + c) * (b + d))
        )

    assert abs(chi(1081, 16856, 522, 14726) - 121.496) < 0.0006
    assert abs(chi(559, 2130, 522, 14726) - 1217.090) < 0.0006
    recover(NormalDist().inv_cdf(0.975))
    assert not list(
        intersect(
            [
                pair(*t, 1.96, maximum=(*cols[11], *c))
                for t, c in zip(data[:4], caps[:4], strict=True)
            ]
        )
    )
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]))
