"""Zampa mixed diagnostic data. Recompute from compact inputs or verify against local archives."""

import csv
import hashlib
import itertools
import json
import math
import statistics
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
m = json.loads((here / "sources.json").read_text())
A = [12, 10, 10, 4, 5, 4, 4, 3, 2, 2, 1, 1, 1, 1, 1, 1, 1]
B = [8, 3, 2, 3, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1]


def kappa(n):
    # Rows and columns represent each reader's final positive or negative interpretation.
    for a in range(n + 1):
        for b in range(n - a + 1):
            for c in range(n - a - b + 1):
                x, y = a + b, a + c
                den = x * (n - y) + y * (n - x)
                if den and round(1 - n * (b + c) / den, 3) == 0.944:
                    yield x, y, b + c


def pairs(A, B):
    # Iterate all possible integer joint tables for the three-level paired ratings.
    for a, b, c, d in itertools.product(
        *(range(1 + min(x, y)) for x in A[:2] for y in B[:2])
    ):
        e = A[0] - a - b
        f = A[1] - c - d
        g = B[0] - a - c
        h = B[1] - b - d
        i = A[2] - g - h
        if min(e, f, g, h, i) < 0:
            continue
        assert i == B[2] - e - f
        n = b + c + f + h
        m = e + g
        # Ties at absolute score changes one and two. Drop zero differences.
        r = (n + 1) / 2
        s = n + (m + 1) / 2
        z = abs((b + f - c - h) * r + (e - g) * s) / (n * r * r + m * s * s) ** 0.5
        yield math.erfc(z / 2**0.5)


def stats(tp, fp, tn, fn):
    return [
        100 * x / y
        for x, y in [
            (tp, tp + fn),
            (tn, tn + fp),
            (tp + tn, tp + fp + tn + fn),
            (tp, tp + fp),
            (tn, tn + fn),
        ]
    ]


def compute():
    assert sum(A) == 63 and sum(B) == 29 and (A[3], B[2]) == (4, 2)
    assert 52 + 12 == 35 + 29 == 64
    assert 30 - 5 + 2 * 2 + 3 * 3 == 38 == 37 + 1
    assert 29 == 9 + 20 and 37 == 9 + 28 == 16 + 21
    assert 19 / 37 != 0.5 and 19 / 38 == 0.5
    assert [(k, 2 - k) for k in range(3) if k <= 20 and 2 - k <= 9] == [
        (0, 2),
        (1, 1),
        (2, 0),
    ]
    for cm, expected in [
        ((38, 7, 28, 0), [100, 80, 90.4, 84, 100]),
        ((21, 7, 28, 17), [55, 80, 67, 75, 62]),
        ((29, 1, 34, 0), [100, 97, 98.4, 97, 100]),
    ]:
        assert [
            round(x, int(i == 2 and t % 1 != 0))
            for i, (x, t) in enumerate(zip(stats(*cm), expected, strict=True))
        ] == expected
    assert [round(stats(n, 1, 34, 0)[2], 1) for n in (29, 37, 38)] == [98.4, 98.6, 98.6]
    assert not list(kappa(64))
    assert (38, 38, 2) in set(kappa(72))
    for x, mode, median in [
        ([28, 18, 18], 1, 2),
        ([9, 5, 13], 3, 2),
        ([5, 4, 55], 3, 3),
    ]:
        v = [k for k, num in enumerate(x, 1) for _ in range(num)]
        assert statistics.mode(v) == mode and statistics.median(v) == median
    a = list(pairs((5, 3, 29), (8, 11, 18)))
    b = list(pairs((5, 4, 55), (28, 18, 18)))
    assert len(a) == 210 and sum(round(p, 3) == 0.069 for p in a) == 4
    assert min(a) < 0.001 and max(a) > 0.14
    assert len(b) == 315 and max(b) < 0.000006
    assert 38 + 14 + 9 + 3 == 32 + 12 + 20 == 64 and round(100 * 52 / 64) == 81
    assert all(round(i * 100 / 21) != 80 for i in range(22))
    assert [
        round(100 * j / n) for j, n in [(33, 33), (32, 33), (31, 33), (8, 12), (5, 12)]
    ] == [100, 97, 94, 67, 42]
    print("Ratings", len(a), min(a), max(a), len(b), max(b))


def txt(node):
    return " ".join(" ".join(node.itertext()).split())


def tables(t):
    return [
        [[txt(c) for c in row] for row in x.iter("tr")] for x in t.iter("table-wrap")
    ]


def rawcheck(folder):
    for key, item in m["items"].items():
        if "sha256" in item:
            assert (
                hashlib.sha256((folder / key).read_bytes()).hexdigest()
                == item["sha256"]
            ), key

    def xml(k):
        return ET.parse(folder / k)

    def blob(k):
        return json.loads((folder / k).read_text())

    t = xml("article.xml")
    _, a, b = tables(t)
    assert [int(row[1]) for row in a[1:]] == A and [int(row[1]) for row in b[1:]] == B
    assert (
        a[4][0] == b[3][0] == "Extraskeletal myxoid chondrosarcoma"
        and a[4][2] == "Thigh (2), knee, foot"
        and b[3][2] == "Thigh (2)"
    )
    assert [r for r in b[1:] if r[0] not in {j[0] for j in a[1:]}] == [
        ["Rhabdomyosarcoma", "1", "Forearm"]
    ]
    assert not list(t.iter("supplementary-material"))
    for needle in [
        "38 lesions in 30/64 patients",
        "37/38 lesions in 29 patients",
        "37 lesions in 30",
        "38, 7, 28, and 0",
        "21, 7, 28, and 17",
        "16 lesions (43%)",
        "21 greater (57%)",
        "0.944",
        "98.6%",
        "at least one year",
    ]:
        assert needle in txt(t.getroot()), needle
    for fil, other in [("pmc.pdf", "pub.pdf"), ("reviewpmc.pdf", "secondary.pdf")]:
        assert (folder / fil).read_bytes() == (folder / other).read_bytes()

    def pdf(k):
        return [
            " ".join(x.split())
            for x in subprocess.check_output(
                ["pdftotext", "-layout", str(folder / k), "-"]
            )
            .decode()
            .split("\f")
        ]

    primary = pdf("pub.pdf")
    assert (
        "Extraskeletal myxoid chondrosarcoma 2" in primary[3]
        and "37 lesions in 30" in primary[4]
    )
    assert "98.6%" in primary[5] and "38, 7, 28," in primary[5]
    second = pdf("secondary.pdf")
    assert "37 total (16 malignant, 21 benign)" in second[4]
    assert "37 total (16" in second[15] and "21" in second[15]
    t2 = xml("PMC13521960")
    for j in [0, 2]:
        rows = tables(t2)[j]
        z = next(r for r in rows if "Zampa" in r[0])
        assert "37 total (16 malignant, 21 benign)" in z and "Benign vs malignant" in z
        if j == 2:
            assert z[2:4] == ["100", "80"] and len(rows) == 13
            h = next(r for r in rows if "Hong" in r[0])
            assert "44" in h[0] and "100%" in h[2] and "67%" in h[3]
    for ref, item in [
        ("37", m["doi"]),
        ("32", "10.7150/jca.62131"),
        ("35", "10.1007/s00330-018-5817-0"),
        ("44", "10.1016/j.ejrad.2010.12.089"),
    ]:
        assert item in txt(t2.find(f'.//ref[@id="CR{ref}"]'))
    assert "September 2020" in txt(xml("wang.xml").getroot())
    hong = txt(xml("hong").find(".//Abstract"))
    for i in ["33 had infiltrative", "100%, 17%", "97%, 25%", "94%, 67%", "94%, 42%"]:
        assert i in hong
    assert "98% [15]" in " ".join(pdf("tnmu.pdf"))
    assert (
        blob("epmc")["hitCount"] == 8
        and blob("oa_forward")["meta"]["count"] == 10
        and blob("oa_forward2")["meta"]["count"] == 1
    )
    for key in ("updates", "updates2"):
        assert blob(key)["message"]["total-results"] == 0
    for key in ("pm.xml", "pm_related"):
        assert not xml(key).findall(".//CommentsCorrections")
    for row in csv.DictReader((here / "citations.csv").open()):
        if row["key"].startswith("PMC"):
            assert m["doi"] in txt(
                xml(row["key"]).find('.//ref[@id="' + row["ref"] + '"]')
            )


if __name__ == "__main__":
    compute()
    if len(sys.argv) > 1:
        rawcheck(Path(sys.argv[1]))
