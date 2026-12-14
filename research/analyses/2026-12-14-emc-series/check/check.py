"""Reconcile Fice et al. Table 2 and Figure 3. Provide a receipt-keyed source directory for raw source checks."""

import csv
import hashlib
import json
import sys
from fractions import Fraction as Q
from math import sqrt
from pathlib import Path
from statistics import mean
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent
src = json.loads((root / "sources.json").read_text())


def text(a):
    return " ".join("".join(a.itertext()).split())


def parse(b):
    d = ET.fromstring(b)
    t = d.findall(".//table-wrap")[1]
    assert text(t.find("label")) == "Table 2."
    out = []
    for row in t.findall(".//tr")[1:]:
        cols = ["".join(text(v).split()) for v in row]
        assert len(cols) == 18
        out.append([cols[k] for k in [0, 7, 8, 9, 10, 11, 12, 14, 16, 17]])
    return out


def summarize(r):
    s = Q(1)
    v = Q(0)
    ans = []
    for n in r:
        s *= Q(n - 1, n)
        v += Q(1, n * (n - 1))
        radius = 1.96 * sqrt(v) * s
        ans.append(
            (
                round(100 * float(s), 1),
                round(100 * max(s - radius, 0), 1),
                round(100 * min(1, s + radius), 1),
            )
        )
    return ans


def risks(times, events):
    return [
        sum(d >= times[i] for d in times.values())
        for i in sorted(events, key=times.get)
    ]


def verify(rows):
    assert [r[0] for r in rows] == list(map(str, range(1, 16)))
    times = {int(r[0]): Q(r[-2]) for r in rows}

    def labels(k, prefix):
        return {int(r[0]) for r in rows if r[k].startswith(prefix)}

    cancer = labels(-1, "DFD")
    other = labels(-1, "DWD")
    assert cancer == labels(7, "Yc") == {5, 8} and other == {1, 3}
    assert labels(7, "Y") == {5, 8, 10} and times[10] == 286
    assert labels(1, "N/A") == {1, 10} and labels(1, "Y") == {
        3,
        6,
        7,
        9,
        11,
        12,
        13,
        14,
        15,
    }
    assert labels(2, "N") == {3, 9}
    assert labels(3, "Y") | labels(4, "Y") == {2, 4, 5, 7, 8, 9, 11, 12, 13, 14}
    assert labels(5, "Y") == {4, 5} and labels(6, "Y") == {4, 5, 8}
    assert labels(4, "Yb") == cancer
    assert sum(times.values()) == Q("923.5")
    assert [times[k] for k in [8, 5]] == [Q("10.5"), 26]
    a = risks(times, cancer | other)
    b = risks(times, cancer)
    assert a == [15, 14, 13, 10] and b == [13, 10]
    assert summarize(a)[-2:] == [(80, 59.8, 100), (72, 48.5, 95.5)]
    assert summarize(b) == [(92.3, 77.8, 100), (83.1, 61.5, 100)]
    for badtime in [13, 17]:
        alt = times | {5: Q(badtime)}
        assert summarize(risks(alt, cancer | other))[-1][0] == 73.3
        assert summarize(risks(alt, cancer))[-1][0] == 84.6
    assert [
        n
        for n in range(2, 13)
        if round(80 * (1 - 1 / n)) == 72 and round(1200 / 13 * (1 - 1 / n), 1) == 83.1
    ] == [10]
    assert sorted(t for t in times.values() if 12 < t < 30) == [21, 24, 26, 28]
    print(
        "At risk and survival percentages, with 95% intervals:",
        a,
        summarize(a)[-2:],
        b,
        summarize(b),
    )
    print("Mean follow-up, months:", float(mean(times.values())))
    print("Last death by month 17 after year 1 would give 73.3% and 84.6%.")


def original(folder, rows):
    import pymupdf
    from PIL import Image

    for k, record in src.items():
        if "sha256" in record:
            assert (
                hashlib.sha256((folder / k).read_bytes()).hexdigest()
                == record["sha256"]
            ), k
    assert parse((folder / "xml").read_bytes()) == rows
    pdf = pymupdf.open(folder / "pdf", filetype="pdf")

    def page(i):
        return " ".join(pdf[i - 1].get_text().replace("ﬁ", "fi").split())

    assert "17 months" in page(6) and "26 DFD" in page(5) and "10.5 DFD" in page(5)
    assert "5 9 F UE 3.2 3 IVA N Y N Yb Y Y N Yc N 26 DFD" in page(5)
    assert "NR4A3 (%) 9 (69.2) EWSR1 (%) 4 (30.1)" in page(4)
    assert "specific to NR4A3 in four" in page(7)
    im = Image.open(folder / "fig3.jpg").convert("L")
    assert im.size == (712, 1010)
    for y in [334, 899]:
        assert all(im.getpixel((x, y)) < 110 for x in [118, 166, 692])
    for y, expected in zip(
        [33, 53, 72, 94, 599, 624], [5, 7, 10.5, 26, 10.5, 26], strict=True
    ):
        pixels = [x for x in range(110, 209) if im.getpixel((x, y)) < 100]
        m = 288 * (mean(pixels) - 118) / (692 - 118)
        assert abs(m - expected) < 0.55
        if expected == 26:
            assert 288 * (mean(pixels) - 2 - 120) / (694 - 116) > 17
    assert "Document is current" in (folder / "crossmark").read_text()
    records = ET.parse(folder / "cited").findall("./PubmedArticle")
    assert len(records) == 12
    assert (
        len(
            [
                a
                for a in records
                if a.findtext('./PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]')
            ]
        )
        == 8
    )
    assert set(
        json.loads((folder / "pmsearch").read_text())["esearchresult"]["idlist"]
    ) == {"35251555", "9149016", "8689636", "8689637"}
    assert set(
        json.loads((folder / "study2").read_text())["esearchresult"]["idlist"]
    ) == {"35962783", "35251555", "9149016"}
    print("Verified receipts, table, PDF and six graphical drops.")


if __name__ == "__main__":
    with (root / "timing.csv").open() as f:
        data = list(csv.reader(f))[1:]
    verify(data)
    if len(sys.argv) > 1:
        original(Path(sys.argv[1]), data)
