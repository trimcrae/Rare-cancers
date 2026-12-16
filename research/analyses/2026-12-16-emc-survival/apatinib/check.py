"""Reconstruct the two Xie plots conditionally from event levels, without patient matching."""

import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as et
import zipfile
from collections import Counter
from datetime import datetime
from math import erfc, exp, log, sqrt
from pathlib import Path
from statistics import NormalDist, mean, median, stdev

from scipy.stats import t as student


def recover(y_values, deaths, tol, axis=3092):
    seq = [([], 1)]
    for y, d in zip(y_values, deaths, strict=True):
        seq = [
            (ns + list(range(n, n - d, -1)), val * (1 - d / n))
            for ns, val in seq
            for n in range(d, ns[-1] if ns else 34)
            if abs(axis - val * (1 - d / n) * (axis - 209.5) - y) <= tol
        ]
    return seq


def pred(ns, cap):
    s = 1
    v = 0
    for n in ns[:cap]:
        s *= 1 - 1 / n
        v += 1 / (n * (n - 1))
    lo, hi = [
        s ** exp(j * NormalDist().inv_cdf(0.975) * sqrt(v) / log(s)) for j in [-1, 1]
    ]
    return s, lo, hi


pfs = [
    304,
    400,
    496,
    594.5,
    694.5,
    794.5,
    903.5,
    1025.5,
    1147.5,
    1268.5,
    1390.5,
    1512.5,
    1655.5,
    1834.5,
    2014.5,
    2195.5,
    2375,
    2734,
    3092,
]
os = [298, 391, 490, 590, 694.5, 799, 908, 1181, 1500, 2296]


def valid(ns, rows):
    return all((ns[i - 1] - 1 >= n >= ns[i]) for i, n in rows)


def cmp(ns):
    return [
        (round(pred(ns, k)[j] * 100, 2))
        for k, j in [(7, 1), (7, 2), (12, 0), (12, 1), (12, 2), (19, 0), (19, 2)]
    ]


HERE = Path(__file__).resolve().parent


def read(f):
    with (HERE / f).open() as file:
        return list(csv.DictReader(file))


pcounts = [31, 29, 28, 26, 25, 24, 21, 18, 17, 16, 15, 14, 11, 8, 7, 6, 5, 4, 3, 1]
ocounts = [33, 30, 27, 26, 24, 23, 21, 8, 6, 2]
for ys, ds, ax, rr, best, cap, bounds in [
    (
        pfs,
        [1] * 17 + [2, 1],
        3092,
        [(3, 26), (7, 19), (9, 16), (12, 11), (14, 7), (16, 5), (19, 2), (19, 1)],
        pcounts,
        7,
        (75.68, 76.17),
    ),
    (
        os,
        [1] * 10,
        3092.5,
        [
            (1, 30),
            (2, 27),
            (5, 23),
            (7, 20),
            (7, 16),
            (7, 15),
            (7, 14),
            (8, 6),
            (9, 5),
            (9, 2),
        ],
        ocounts,
        8,
        (66.09, 66.51),
    ),
]:
    for tol in (2, 3, 7):
        seq = [k for k, _ in recover(ys, ds, tol, ax) if valid(k, rr)]
        vals = [100 * pred(k, cap)[0] for k in seq]
        assert best in seq and (tol != 2 or seq == [best])
        assert bounds[0] < min(vals) <= max(vals) < bounds[1]
        if ax == 3092:
            assert [
                k
                for k in seq
                if cmp(k) == [55.90, 87.75, 54.82, 33.93, 71.59, 12.46, 32.15]
            ] == [pcounts]
        assert (
            len(seq)
            == ({2: 1, 3: 1, 7: 110} if ax == 3092 else {2: 1, 3: 5, 7: 35})[tol]
        )
        print(ax, tol, len(seq), min(vals), max(vals))


def pct(n, k):
    return [round(q * 100, 2) for q in pred(n, k)]


assert pct(pcounts, 7) == [75.91, 55.90, 87.75]
assert pct(pcounts, 19) == [12.46, 2.19, 32.15]
assert round(100 * pred(ocounts, 7)[0], 1) == 75.8
assert round(100 * pred(ocounts, 8)[0], 1) == 66.3
assert pred(ocounts, 9)[0] > 0.5 > pred(ocounts, 10)[0]
assert round((3938 - 436.5) * 24 / (2432.5 - 436.5), 1) == 42.1
assert (
    all(value < lower for value, lower in [(75.8, 87), (61.9, 77)]) and 8 + 2 + 23 == 33
)
case = 11.8
assert 4.7 < case < 12.4
assert round(400 / 22) == 18 and round(400 / 26) == 15
alpha = 0.05
assert 0.08 > alpha and 0.14 > alpha and 0.04 < alpha
hr = 0.3073
high = 1.444
assert [
    round(x, 2)
    for x in [
        hr,
        hr**2 / high,
        high,
        erfc(abs(log(hr)) * 1.96 / log(high / hr) / sqrt(2)),
    ]
] == [0.31, 0.07, 1.44, 0.14]
for hr, lo, hi, p in [(0.31, 0.07, 1.44, 0.14), (6.94, 1.87, 25.77, 0)]:
    se = log(hi / lo) / (2 * 1.96)
    value = erfc(abs(log(hr)) / se / sqrt(2))
    print(hr, value)
    assert abs(p - value) < 0.012


def secs(r):
    t = lambda s: datetime.strptime(s, "%Y/%m/%d")
    return (t(r[9]) - t(r[8])).days


def check_times(days):
    assert len(days) == 33 and [i + 1 for i, x in enumerate(days) if x < 0] == [13]
    assert days[12] == -200

    def summary(a):
        sd = stdev(a) / 30
        m = mean(a) / 30
        half = student.ppf(0.975, 32) * sd / sqrt(33)
        return [round(float(v), 2) for v in [m, sd, m - half, m + half]]

    assert summary(days)[:2] == [19.18, 20.4]
    for delta in (730, 731):
        a = days.copy()
        a[12] += delta
        assert summary(a) == [19.92, 19.87, 12.87, 26.96]
        assert all(sum(x > boundary for x in a) == 11 for boundary in range(720, 732))
        assert sum(x > 365 for x in a) == 17
    assert sum(x > 730 for x in days) == 11 and 17 - 11 > 1


days = [int(v["days"]) for v in read("lag.csv")]
check_times(days)


def clean(x):
    return " ".join(" ".join(x.itertext()).split())


def figures(d):
    import numpy as np
    from PIL import Image

    with tempfile.TemporaryDirectory() as dest:
        for pg, number, coords, ys in [
            (
                5,
                1,
                [
                    702,
                    702,
                    702,
                    749,
                    788,
                    867,
                    1010,
                    1078,
                    1190,
                    1340,
                    1440,
                    1550,
                    1760,
                    2050,
                    2240,
                    2400,
                    2462,
                    2720,
                ],
                pfs[:-1],
            ),
            (6, 0, [550, 770, 970, 1090, 1320, 1389, 1740, 2417, 2650, 4200], os),
        ]:
            f = Path(dest) / "chart"
            subprocess.run(
                [
                    "pdfimages",
                    "-f",
                    str(pg),
                    "-l",
                    str(pg),
                    "-j",
                    str(d / "xiepdf"),
                    str(f),
                ],
                check=True,
            )
            im = np.asarray(Image.open(str(f) + f"-{number:03d}.jpg")).astype("int16")
            assert im.shape == (3771, 4499, 3)
            mask = im[:, :, 2] - im[:, :, 0] > (55 if pg == 5 else 100)
            for x, y in zip(coords, ys, strict=True):
                xx = mask[round(y) - 9 : round(y) + 10, x]
                assert xx.sum() >= 10 and abs(np.flatnonzero(xx).mean() - 9) < 1.2, (
                    x,
                    y,
                )
            if pg == 6:
                assert all(im[3167, x].max() < 120 for x in (436, 2432, 4429))
                assert mask[1600:2180, 3938].mean() > 0.99
                assert mask[1174:1188, 2432].all()


def verify(d):
    book = json.loads((HERE / "sources.json").read_text())
    for k, m in book["files"].items():
        if "sha256" in m:
            assert hashlib.sha256((d / k).read_bytes()).hexdigest() == m["sha256"], k
    assert (d / "oldest").read_bytes() == (d / "waybackraw").read_bytes()
    with zipfile.ZipFile(d / "oldest") as b:
        t = et.fromstring(b.read("word/document.xml"))
        data = [
            ["".join(cell.itertext()).strip() for cell in row.findall("{*}tc")]
            for row in t.findall(".//{*}tr")
        ][1:]
    assert len(data) == 33 and [secs(r) for r in data] == days
    age = [int(r[2]) for r in data]
    assert (
        round(mean(age), 2),
        round(stdev(age), 2),
        median(age),
        min(age),
        max(age),
    ) == (40.91, 13.61, 41, 17, 72)
    for j, counts in [
        (1, [20, 4, 5, 1, 3]),
        (3, [9, 24]),
        (4, [14, 19]),
        (5, [9, 4, 20]),
        (6, [0, 10, 19, 1, 2, 1]),
        (7, [18, 13, 2]),
        (11, [5, 11, 4, 1, 11, 0, 1]),
    ]:
        assert Counter(int(r[j]) for r in data) == Counter(dict(enumerate(counts)))
    assert [v[10] for v in data if v[1] == "4"] == ["PR", "PR", "SD"]
    assert [v[11] for v in data if v[1] == "4"] == ["4", "0", "4"]

    def text(n):
        return clean(et.parse(d / n).getroot())

    orig = text("PMC7237692")
    assert (
        "P-value <0.05 in the univariate analysis were included in the multivariate"
        in orig
    )
    assert (
        "extraskeletal myxoid CS subtype and baseline target lesion size were significantly associated with PFS ( P =0.08 and P =0.04, respectively)"
        in orig
    )
    for s in [
        "19.92",
        "87–100",
        "77–100",
        "42.10",
        "61.9%",
        "75.8%",
        "18% 19 74%",
        "4.7 44.5%",
        "21.2 months",
        "12.43 76.40%",
    ]:
        assert s in orig, s
    assert "21.2 months" in text("PMC7563993")
    assert "4.7 months" in text("PMC11024735") and "11.8 months" in text("PMC11024735")
    assert "4.7 months" in text("itpm")
    assert "6-mo PFS: 47%" in text("PMC10971225")
    assert "median PFS of 12.4 months" in text("PMC9697271")
    assert "78.79%" in text("PMC12650801")
    assert "22 patients (one patient died" in text("pubmed")
    citations = read("citations.csv")
    assert {r["pmid"] for r in citations} == {
        v["id"]
        for v in json.loads((d / "epc2").read_text())["citationList"]["citation"]
    }
    assert {r["pmid"] for r in citations if r["citedin"] == "yes"} == {
        v.text for v in et.parse(d / "elink").findall(".//Link/Id")
    }
    assert json.loads((d / "updates").read_text())["message"]["total-results"] == 0
    figures(d)


claims = read("checks.csv")
assert len({r["id"] for r in claims}) == len(claims)
assert all(
    r["report"]
    in [
        x["doi"]
        for x in json.loads((HERE / "sources.json").read_text())["ids"].values()
    ]
    for r in claims
)
if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
