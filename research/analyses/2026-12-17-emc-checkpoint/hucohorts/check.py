"""Aggregate checks for the two MRI studies. Raw off-tree evidence optional."""

import csv
import hashlib
import itertools
import json
import re
import subprocess
import sys
from collections import Counter
from math import comb, erfc, exp, log, pi, sqrt
from pathlib import Path
from xml.etree import ElementTree as ET

base = Path(__file__).resolve().parent
data = json.loads((base / "numbers.json").read_text())
src = json.loads((base / "sources.json").read_text())


def exact(rows):
    # Two-sided Fisher/Freeman-Halton conditional on the margins.
    n = sum(a for a, b in rows)
    marg = [a + b for a, b in rows]

    def weight(x):
        w = 1
        for a, s in zip(x, marg, strict=True):
            w *= comb(s, a)
        return w

    cutoff = weight([a for a, b in rows])

    def enum(k, rest):
        if k == len(marg) - 1:
            if 0 <= rest <= marg[k]:
                yield [rest]
            return
        for j in range(min(rest, marg[k]) + 1):
            for tail in enum(k + 1, rest - j):
                yield [j, *tail]

    return sum(w for x in enum(0, n) if (w := weight(x)) <= cutoff) / comb(sum(marg), n)


def chisq(rows, yates=False):
    col = list(map(sum, zip(*rows)))
    n = sum(col)
    v = 0
    for row in rows:
        for c, o in zip(col, row):
            e = c * sum(row) / n
            v += max(0, abs(o - e) - 0.5 * yates) ** 2 / e
    df = (len(col) - 1) * (len(rows) - 1)
    if df % 2:
        # Upper tail recurrence from a chi-square with one df.
        x = v / 2
        tail = erfc(sqrt(x))
        inc = exp(-x) * 2 * sqrt(x / pi)
        for k in range(1, df, 2):
            tail += inc
            inc *= x / (k / 2 + 1)
        return tail
    assert df % 2 == 0
    w = s = exp(-v / 2)
    for j in range(1, df // 2):
        w *= v / (2 * j)
        s += w
    return s


sets = [(69, 99), (46, 77), (24, 20)]


def check_s3():
    groups = [0, 2, 5, 7, 9, 11, 13, 16, 19]
    for s, (p, n) in enumerate(sets):
        k = s * 3 + 1
        for a, b in itertools.pairwise(groups):
            d = data["S3"][a:b]
            v = [list(map(int, t[k : k + 2])) for t in d]
            if a == 2 and s == 2:
                assert v == [[5, 5], [6, 14], [9, 25]]
                v = [[i, j - i] for i, j in v]
                assert round(exact(v), 3) == 0.030
                print("S3 grade candidate", v, "exact, Pearson", exact(v), chisq(v))
            assert list(map(sum, zip(*v))) == [n, p]
            q = float(d[0][k + 2])
            ds = [exact(v), chisq(v)]
            if b - a == 2:
                ds.append(chisq(v, True))
            if min(abs(q - w) for w in ds) > 0.00051:
                print("S3 method unresolved", s, d[0][0], q, ds)


def confusion():
    # Permit absent or conventionally zero PPV in models with no positive predictions.
    failures = []
    for j, t in enumerate(data["Yu2"]):
        for s, (p, n) in enumerate(sets):
            a = t[1 + 6 * s : 7 + 6 * s]
            auc, *rates = a
            if auc:
                z, l, h = map(float, re.findall(r"\d+\.\d+", auc))
                assert l <= z <= h
            else:
                assert (j, s) == (11, 0)
            best = 99
            pairs = []
            for x in range(p + 1):
                for y in range(n + 1):
                    metrics = [
                        (x + y) / (p + n),
                        x / p,
                        y / n,
                        x / (x + n - y) if x + n - y else None,
                        y / (y + p - x) if y + p - x else None,
                    ]
                    bad = []
                    for idx, (u, b) in enumerate(zip(rates, metrics, strict=True)):
                        if b is None and u in ("NA", "0.000", "0.00"):
                            continue
                        if (
                            b is None
                            or u == "NA"
                            or abs(float(u) - b)
                            > max(0.001, 0.5 * 10 ** (1 - len(u))) + 1e-10
                        ):
                            bad.append(idx)
                    if len(bad) < best:
                        best = len(bad)
                        pairs = []
                    if len(bad) == best:
                        pairs.append((x, y, bad))
            if best:
                failures.append((j, s))
                print(
                    "Yu T2 row (zero based), split, minimum disagreement TP,TN, bad columns",
                    j,
                    s,
                    pairs[:3],
                )
            if (j, s) == (0, 1):
                assert pairs == [(3, 74, [1])]
            if (j, s) == (1, 2):
                assert pairs == [(18, 17, [])]
    assert failures == [(0, 1), (2, 0), (7, 0), (7, 2), (8, 2)]
    print("T2 unmatched", len(failures))


def plot(raw):
    risks = [
        [[105, 85, 58, 46, 35, 24], [63, 33, 14, 9, 7, 2]],
        [[77, 65, 52, 31, 15, 10], [46, 31, 17, 11, 4, 3]],
        [[9, 9, 6, 3, 1, 1], [35, 20, 10, 7, 2, 1]],
        [[191, 159, 116, 80, 51, 35], [144, 84, 41, 27, 13, 6]],
    ]
    for j, e in enumerate(([18, 13, 0, 31], [51, 33, 24, 108])):
        assert sum(e[:3]) == e[3]
        assert list(map(sum, zip(*(v[j] for v in risks[:3])))) == risks[3][j]
    for j, (m, lo, hi) in enumerate(
        [(20, 0.90, 0.96), (24, 0.69, 0.75), (16, 0.75, 0.83), (20, 0.79, 0.85)]
    ):
        # Panel origin, 60 months ~289.5 px. Scan line at m ± 2 pixels.
        if raw:
            from PIL import Image

            with Image.open(next(raw.glob("40644*Fig5_HTML.jpg"))) as im:
                assert im.size == (762, 719)
                xx = round([73, 456][j % 2] + 4.825 * m)
                y0 = [233, 603][j // 2]
                v = []
                for x in range(xx - 2, xx + 3):
                    for y in range(y0 - 165, y0 + 2):
                        r, g, b = im.getpixel((x, y))
                        if r < 125 and min(g, b) > 135:
                            v.append((y0 - y) / 165)
                assert v and lo <= min(v) <= max(v) <= hi
        r = risks[j][1]
        if j != 1:
            assert lo > 1 - r[2] / r[0]
        else:
            assert lo < -log(0.487) < hi and 1 - 0.487 < lo
    assert all(-log(q) > 1 for q in [0.27, 0.325, 0.363])
    assert [
        round(100 * (1 - z), 1) for z in [0.890, 0.850, 0.763, 0.363, 0.264, 0.084]
    ] == [11, 15, 23.7, 63.7, 73.6, 91.6]
    assert sqrt(1.0005 * 1.0145) < 1.0135


def crombe():
    def parse(a):
        x, y, z = map(float, re.findall(r"\d+(?:\.\d+)?", a))
        assert abs(x * 100 / y - z) <= 0.051, (a, x * 100 / y)
        return int(x), int(y)

    c = data["C1"]
    for r in c:
        a, b, d, e = [parse(s)[0] for s in r[1:]]
        assert d + e == a and b <= a
    ix = [0, 2, 4, 20, 23, 27, 30, 32, 34, 37]
    for i, j in itertools.pairwise(ix):
        for k in range(1, 5):
            vv = [parse(r[k]) for r in c[i:j]]
            assert sum(a for a, b in vv) == vv[0][1]
            if len({b for a, b in vv}) > 1:
                print("T1 differing denominators", i, k, vv)
    whole = []
    for i, j in itertools.pairwise(ix):
        whole.append(
            chisq([[parse(r[k])[0] for k in (3, 4)] for r in c[i:j]], j - i == 2)
        )
    assert [round(y, 4) for y in whole] == [
        0.9435,
        0.1849,
        0.5524,
        0.1914,
        0.0656,
        0.0969,
        0.2314,
        0.0000,
        0.9415,
    ]
    print(
        "All 25 had chemotherapy, conditional sampling probability",
        comb(124, 25) / comb(225, 25),
    )
    assert comb(124, 25) / comb(225, 25) < 1e-6
    groups = [[], [], []]
    c = data["C2"]
    ix = [0, 7, 10, 13, 15, 17]
    for i, j in itertools.pairwise(ix):
        for cols in ([1, 2, 3], [5, 6], [8, 9]):
            rows = [[parse(r[k])[0] for k in cols] for r in c[i:j]]
            assert list(map(sum, zip(*rows))) == [parse(c[i][k])[1] for k in cols]
            q = chisq(rows, (len(cols) == j - i == 2))
            p = [
                ["0.0101", "0.2498", "0.2634"],
                ["0.1559", "0.0274", "0.0168"],
                ["0.0001", "0", "0"],
                ["0.0005", "0", "0"],
                ["0.1867", "0.9942", "0.9129"],
            ][ix.index(i)][[1, 5, 8].index(cols[0])]
            groups[[1, 5, 8].index(cols[0])].append((q, float(p)))
    # Size P is below .0001. Assume it falls below .00001 for this sensitivity check.
    for low in (0, 0.00000999):
        for sig in groups:
            rawp = [q for q, _ in sig] + [low]
            adj = [
                min(1, min(q * 6 / j for j, q in enumerate(sorted(rawp), 1) if q >= x))
                for x in rawp
            ]
            for (_, want), v in zip(sig, adj[:5]):
                if want == 0:
                    assert v < 0.0001
                else:
                    assert abs(want - v) < 0.0000501, (want, v)
    print(
        "All 15 categorical results match a six-test correction per cluster definition"
    )
    assert sum([829, -66, -446, -92]) == 225
    assert 70 == 12 + 24 + 34 == 18 + 52 == 15 + 55
    assert 32 == 5 + 11 + 16 == 7 + 25 == 6 + 26 == 12 + 20 == 7 + 9 + 16
    assert (
        225 == 67 + 71 + 87 == 136 + 89
        and 110 == 38 + 38 + 34 == 41 + 69 == 45 + 65 == 40 + 70
    )
    a1 = [
        [67, 58, 54, 49, 35, 27, 18],
        [71, 61, 52, 41, 27, 15, 13],
        [87, 69, 54, 43, 29, 18, 10],
    ]
    a2 = [[89, 81, 76, 68, 52, 40, 27], [136, 107, 84, 65, 39, 20, 14]]
    assert list(map(sum, zip(*a1))) == list(map(sum, zip(*a2)))
    # Figure 2e risk counts at 0,12,...,72 months.
    a, b, c, d = [
        [16, 15, 15, 13, 10, 8, 6],
        [25, 22, 20, 16, 11, 7, 5],
        [29, 25, 23, 21, 19, 14, 7],
        [40, 29, 20, 14, 7, 2, 2],
    ]
    assert list(map(sum, zip(a, b))) == [41, 37, 35, 29, 21, 15, 11]
    assert list(map(sum, zip(c, d))) == [69, 54, 43, 35, 26, 16, 9]
    assert list(map(sum, zip(a, b, c))) == [70, 62, 58, 50, 40, 29, 18]
    assert (53 + 26 + 29, 110 - 2) == (108, 108)
    assert (225 - 3 - 4, 225 - 4) == (218, 221) and 70 - 2 == 68
    assert 59 * 3 + 4 == 181 and 51 + 54 + 47 == 46 + 52 + 52 + 2 == 152
    f = lambda x: float(x.replace(",", "."))
    g = data["ST8"]
    assert len(g) == 67 and Counter(r[2] for r in g) == {"UP": 1, "DOWN": 24, "EQ": 42}
    assert sum(f(r[0]) <= 0.05 for r in g) == 52
    assert sum(f(r[0]) <= 0.05 and abs(f(r[1])) >= 2 for r in g) == 26


def rawcheck(raw):
    for k, r in src["items"].items():
        if "sha256" in r:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k
    for k in ["38720384upd", "crcm2"]:
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
    assert "not yet approved" in (raw / "geoquick").read_text()
    for k in ("PMC11077743", "PMC11161510"):
        z = ET.parse(raw / k)
        assert len(z.findall(".//body//fig")) == 5
        tab = z.findall(".//table-wrap")
        assert len(tab) == 4

        def table(j, tab=tab):
            return [
                [" ".join("".join(x.itertext()).split()) for x in tr]
                for tr in tab[j].iter("tr")
            ]

        if k.endswith("743"):
            assert [r[-19:] for r in table(1)[2:]] == data["Yu2"]
            assert "0.487" in table(3)[6][3]
        else:
            assert [
                [r[0]] + r[1:5] for r in table(0) if len(r) > 1 and "/" in r[1]
            ] == data["C1"]
            assert [r for r in table(1) if len(r) > 1 and "/" in r[1]] == data["C2"]
    from zipfile import ZipFile

    with ZipFile(next(raw.glob("*MOESM1*.docx"))) as w:
        z = ET.fromstring(w.read("word/document.xml"))
        vals = [
            ["".join(t.itertext()).strip() for t in r.findall("{*}tc")]
            for r in z.findall(".//{*}tbl")[-1].findall("{*}tr")
        ]
        assert [v for v in vals if len(v) > 1 and v[1].isdigit()] == data["S3"]
    from openpyxl import load_workbook

    a = list(load_workbook(raw / "clinical.xlsx").active.values)[1:52]
    assert sum("lungs" in t[10] for t in a) == 19
    assert sum(t[10] != "--" for t in a) == 27
    assert sum(t[10] == "--" and t[2] == "Male" for t in a) == 8
    assert sum(t[10] != "--" and t[2] == "Female" for t in a) == 11
    assert sum(t[6] == "Intermediate" for t in a) == 15
    assert not any("rhabdo" in t[3].lower() for t in a)
    txt = subprocess.check_output(
        ["pdftotext", "-layout", str(next(raw.glob("PMC11161510*MOESM1*.pdf"))), "-"],
        text=True,
    )
    a = txt.split("Supplementary Table ST8.")[1].split("Supplementary Table ST9.")[0]
    assert [
        x.split()[-3:] for x in a.splitlines() if re.search(r"(?:DOWN|UP|EQ)\s*$", x)
    ] == data["ST8"]
    a = txt.split("Supplementary Table ST9.")[1].split("Supplementary Table ST10.")[0]
    assert [x.count("<0.001") for x in re.split("T2-WI|FS CE-T1-WI|T1-WI", a)[1:]] == [
        51,
        54,
        47,
    ]
    assert (
        sum(
            float(x.split()[-4].replace(",", ".")) <= 0.05
            for x in txt.split("Supplementary Table ST8.")[1]
            .split("Supplementary Table ST9.")[0]
            .splitlines()
            if re.search(r"(?:DOWN|UP|EQ)\s*$", x)
        )
        == 59
    )
    assert "6.04 (2.48-14.73)" in txt and "3.28 (1.26-8.77)" in txt


raw = Path(sys.argv[1]) if len(sys.argv) > 1 else None
check_s3()
confusion()
plot(raw)
crombe()
if raw:
    rawcheck(raw)


def rows(name):
    with (base / (name + ".csv")).open(encoding="utf-8") as h:
        a = list(csv.DictReader(h))
        assert a and all(
            None not in r and all(x.strip() for x in r.values()) for r in a
        )
        return a


checks = rows("checks")
cov = rows("coverage")
ps = rows("passages")
assert [q["id"] for q in checks] == [f"hucohorts-{n:02}" for n in range(1, 41)]
assert {r["status"] for r in checks} == {
    "compatible",
    "conditional",
    "conflict_as_printed",
    "unresolved",
}
assert len(ps) == 20 and len({p["citing"] for p in ps}) == 19
for k in ("38720384", "38849448"):
    assert {q["area"] for q in cov if q["record"] == "PMID:" + k} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert sum(q["report"] == "pmid:" + k for q in checks) == (
        19 if k == "38720384" else 21
    )
    if raw:
        pm = {z.text for z in ET.parse(raw / (k + "cite")).findall(".//Link/Id")}
        eu = {
            r["id"]
            for r in json.loads((raw / (k + "euro")).read_text())["citationList"][
                "citation"
            ]
            if r["source"] == "MED"
        }
        here = [q for q in ps if q["cited"] == "PMID:" + k]
        assert pm | eu == {
            x["citing"][5:] for x in here if x["citing"].startswith("PMID:")
        }
        mydoi = src["identifiers"]["PMID:" + k]["doi"]
        cited = {
            re.search(r"doi:(\S+)", z["citing"])[1].lower()
            for z in json.loads((raw / (k + "oc")).read_text())
            if "doi:" in z["citing"]
        }
        assert cited - {mydoi} <= {src["identifiers"][q["citing"]]["doi"] for q in here}
        for q in here:
            if q["file"].startswith("PMC"):
                a = ET.parse(raw / q["file"])
                p, n = map(int, re.findall(r"\d+", q["locator"])[:2])
                r = "".join(a.findall(".//ref")[n - 1].itertext())
                assert mydoi in r.lower() or k in r
                assert a.findall(".//body//p")[p - 1] is not None
print(
    len(checks),
    "checks,",
    len(cov),
    "coverage rows and",
    len(ps),
    "citation edges verified.",
)
