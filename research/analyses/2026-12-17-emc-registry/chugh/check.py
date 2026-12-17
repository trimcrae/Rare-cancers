import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import numpy as np
from scipy.stats import ttest_ind


def ratios(t):
    bad = []
    count = 0
    for k in (2, 3, 4, 7, 15, 34, 35):
        for i, row in enumerate(t[k][1:], 1):
            for col in row:
                for a, b, c in re.findall(r"(\d+)/([0-9]+)\s*\((\d+)%\)", col):
                    count += 1
                    if abs(100 * int(a) / int(b) - int(c)) > 0.50001:
                        bad.append([k, i, a, b, c])
    for k in (8, 10, 12, 16, 20, 23, 26, 29, 31):
        for i, row in enumerate(t[k][1:], 1):
            for a, b, c in {
                8: [(2, 3, 4)],
                10: [(8, 7, 9)],
                12: [(8, 7, 9)],
                16: [(9, 8, 10)],
                20: [(8, 7, 9), (13, 12, 10)],
                23: [(9, 8, 10)],
                26: [(8, 7, 9), (13, 12, 10)],
                29: [(9, 8, 10)],
                31: [(8, 7, 9), (12, 11, 13)],
            }[k]:
                aa, bb, cc = (float(row[z].strip().strip("%")) for z in (a, b, c))
                count += 1
                if abs(100 * aa / (bb if k == 8 else aa + bb) - cc) > 0.05001:
                    bad.append([k, i, aa, bb, cc])
    return count, bad


def spans(v, sep=1):
    t = np.where(v)[0]
    return [
        (int(k[0]), int(k[-1]))
        for k in np.split(t, np.where(np.diff(t) > sep)[0] + 1)
        if len(k)
    ]


def digital(path):
    import pymupdf as pm

    d = pm.open(path, filetype="pdf")
    for i in range(7):
        p = d[4 + i // 3]
        q = sorted(p.get_images(), key=lambda a: p.get_image_rects(a[0])[0].y0)[i % 3]
        o = pm.Pixmap(d, q[0])
        x = (
            np.frombuffer(o.samples, dtype="uint8")
            .reshape((o.height, o.width, 3))
            .astype(int)
        )
        h = x[:, :, 2] - x[:, :, 0]
        gray = (x.min(2) > 20) & (x.max(2) < 178) & (np.ptp(x, axis=2) < 8)
        ya = np.where(gray.sum(1) > 1500)[0]
        g = spans(gray[ya[-4]])
        z = np.where((x[:, :, 0] < 254).sum(1) > 1700)[0]
        bot = (z[z > 800][0],)
        v = []
        for (l, r), n in zip(
            g, [6, 2, 2, 2, 4, 2, 13, 5, 3, 2, 4, 3, 3, 3, 3, 6, 5], strict=True
        ):
            for z in range(n):
                a = round((l + r) / 2 + (z - (n - 1) / 2) * 21.7)
                j = np.where(h[: bot[0], a] > 50)[0]
                v.append(int(bot[0] - j.min()) if len(j) else 0)
        yield v


here = Path(__file__).resolve().parent


def read(file):
    with (here / file).open() as f:
        return list(csv.DictReader(f))


def verify(raw, heights):
    for k, item in json.loads((here / "sources.json").read_text())["items"].items():
        if "sha256" in item:
            assert (
                hashlib.sha256((raw / k).read_bytes()).hexdigest() == item["sha256"]
            ), k
    source = ET.parse(raw / "series")
    rows = [
        ["".join(c.itertext()) for c in r.findall("td")]
        for r in source.findall(".//table//tr")
        if r.find("td") is not None
    ]
    assert [int(r[1]) for r in rows] == ages and [
        int(r[-1].strip("+")) for r in rows
    ] == years
    assert "Pazopanib × 2 months" in rows[5][-2]
    with ZipFile(raw / "tables") as doc:
        x = ET.fromstring(doc.read("word/document.xml"))
        assert len([k for k in doc.namelist() if k.startswith("word/media/")]) == 55
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    t = {
        i: [
            [
                "".join(z.text or "" for z in c.iter(w + "t"))
                for c in r.findall(w + "tc")
            ]
            for r in b.findall(w + "tr")
        ]
        for i, b in enumerate(x.find(w + "body").findall(w + "tbl"), 1)
    }
    assert len(t) == 36
    text = "".join(z.text or "" for z in x.iter(w + "t"))
    for phrase in (
        "noticed in May 2011",
        "10/2014",
        "12/2015",
        "Started pazopanib",
        "D/C pazopanib",
        "15 Total somatic mutations",
        "No specific outlier expression",
    ):
        assert phrase in text, phrase
    assert [len(t[i]) - 1 for i in [3, 4, 10, 16, 23, 29, 35]] == [
        19,
        8,
        28,
        26,
        14,
        8,
        2,
    ]
    assert len({r[2] for r in t[3][1:]} & {r[2] for r in t[4][1:]}) == 3
    assert len({tuple(r[3:7]) for r in t[23][1:]}) == 13
    assert len({tuple(r[2:6]) for r in t[10][1:]}) == 28 and "28" in t[13][2][0]
    assert all(
        r[0] == rows[0][0].replace("-", "_") and r[0] not in t[3][0][8]
        for r in t[3][1:]
    )
    genes = json.loads((raw / "genes2").read_text())["result"]
    assert {(genes[i]["name"], genes[i]["chromosome"]) for i in genes["uids"]} == {
        ("EWSR1", "22"),
        ("NR4A3", "9"),
    }
    assert all(r[:5] == ["EWSR1", "9", r[2], "NR4A3", "22"] for r in t[11][1:4])
    for k in (18, 19, 24, 25, 30):
        j = 4 if k == 30 else 3
        assert t[k][1][0:2] + t[k][1][j : j + 2] == ["NR4A3", "9", "EWSR1", "22"]
    n, dev = ratios(t)
    assert (
        n == 268
        and len(dev) == 5
        and max(abs(100 * a / (a + b) - c) for _, _, a, b, c in dev) < 0.056
    )
    assert list(digital(str(raw / "pdf"))) == heights
    cites = json.loads((raw / "citations").read_text())["results"]
    assert [s["doi"] for s in cites] == [r["doi"] for r in read("passages.csv")]
    assert (
        len(
            json.loads((raw / "citedby").read_text())["linksets"][0]["linksetdbs"][0][
                "links"
            ]
        )
        == 19
    )


ages = [51, 65, 56, 33, 34, 36]
years = [7, 20, 4, 13, 23, 2]
assert (
    median(ages) == 43.5 and median(years) == 10 and (min(years), max(years)) == (2, 23)
)
assert [median([x, 7, 4, 13, 23, 2]) for x in (0, 6)] == [5.5, 6.5]


def months(y, m, end_y, end_m):
    return 12 * (end_y - y) + end_m - m


assert [
    months(*a)
    for a in [
        (2009, 3, 2009, 11),
        (2009, 11, 2011, 11),
        (2009, 11, 2014, 6),
        (2014, 10, 2015, 12),
    ]
] == [8, 24, 55, 14]
assert [2**i for i in (-4, 0, 4)] == [0.0625, 1, 16]
h = json.loads((here / "heights.json").read_text())
assert len(h) == 7
for i, v in enumerate(h):
    assert len(v) == 68
    other = v[6:31] + v[36:]
    p, w = [ttest_ind(v[:6], other, equal_var=x).pvalue for x in [True, False]]
    print("ABCDEFG"[i], round(p, 7), round(w, 7))
    if i == 0:
        assert p < 0.0002 and 0.05 < w < 0.051
        assert 0.173 < ttest_ind(v[:6], v[6:]).pvalue < 0.175
        for delta, low in ((1, 0.048), (-1, 0.053)):
            a = np.maximum(0, np.array(v[:6]) + delta)
            b = np.maximum(0, np.array(other) - delta)
            assert low < ttest_ind(a, b, equal_var=False).pvalue < low + 0.001
    else:
        assert p > 0.4
if len(sys.argv) > 1:
    verify(Path(sys.argv[1]), h)
for f in ("checks.csv", "coverage.csv", "passages.csv"):
    r = read(f)
    assert r and all(all(a.values()) and None not in a for a in r)
    if f == "checks.csv":
        assert all(
            a["id"] == f"chugh-{i:02}" and a["report"] == "10.18632/oncotarget.15568"
            for i, a in enumerate(r, 1)
        )
    if f == "coverage.csv":
        assert {a["area"] for a in r} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        }
print("OK")
