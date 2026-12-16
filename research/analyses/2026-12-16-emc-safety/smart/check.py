"""Offline checks. Pass the source directory to verify original extracts and figures."""

import csv
import hashlib
import io
import json
import math
import re
import sys
import zipfile
from pathlib import Path

P = Path(__file__).resolve().parent
assert __debug__


def rows(name):
    with (P / name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def pct(k, n):
    return (2000 * k + n) // (2 * n) / 10


def pearson(k, n, j, m, yates=False):
    x = max(0, abs(k * m - j * n) - yates * (n + m) / 2)
    return math.erfc(
        math.sqrt((n + m) * x * x / (n * m * (k + j) * (n + m - k - j) * 2))
    )


def samba102():
    assert 33 - 12 == 21 and 73 + 17 + 4 == 94
    assert [pct(k, 106) for k in (7, 5, 12)] == [6.6, 4.7, 11.3]
    assert [round(k * 100 / 106) for k in (73, 17, 4, 2)] == [69, 16, 4, 2]
    for values, result in (
        ((8, 33, 6, 73), 0.024),
        ((12, 33, 19, 73), 0.279),
        ((14, 106, 33, 481), 0.029),
        ((33, 106, 188, 481), 0.126),
    ):
        assert round(pearson(*values), 3) == result
    f = [math.comb(33, k) * math.comb(73, 14 - k) for k in range(15)]
    fisher = sum(v for v in f if v <= f[8]) / sum(f)
    print("Response sensitivity, exact and Yates", fisher, pearson(8, 33, 6, 73, True))
    assert fisher < 0.05 < pearson(8, 33, 6, 73, True)
    # Annual risk sets. A and C have omitted trailing cells. Explicit zeros in 101.
    common = [481, 244, 117, 71, 42, 22, 15, 6, 1, 1]
    ultra = [106, 46, 26, 16, 11, 8, 3, 3, 2, 2, 2]
    yes = [33, 16, 11, 7, 4, 2]
    no = [73, 30, 15, 9, 7, 6, 3, 3, 2, 2, 2, 1]
    yes101 = [221, 135, 75, 48, 31, 15, 8, 3, 0, 0, 0, 0, 0]
    no101 = [366, 155, 68, 39, 22, 15, 10, 6, 3, 3, 2, 1, 0]
    # Treat missing entries as zero only for tails where the curves have ended.
    assert [a + b for a, b in zip(yes + [0] * 5, no)] == ultra
    assert [a + b for a, b in zip(common + [0], ultra)] == [
        a + b for a, b in zip(yes101, no101)
    ][:11]
    assert no[11] == no101[11] == 1 and (2023 - 2013) * 12 + 1 < 11 * 12
    # Fig 2B reversed labels, counts at yearly intervals.
    assert all(a <= b for a, b in zip([73, 8, 5, 2, 1, 0], [366, 26, 11, 6, 3, 2]))
    assert all(a <= b for a, b in zip([33, 11, 4, 3, 3, 2], [221, 62, 27, 18, 9, 3]))


baseline = rows("baseline.csv")
rates = [
    [13.1, 4.9, 11.4, 5.0, 12.0, 4.9, 8.3, 5.1],
    [54.8, 30.3, 48.8, 30.5, 52.1, 31.5, 29.2, 27.5],
    [43.9, 19.9, 36.7, 20.2, 38.0, 20.9, 29.2, 18.4],
]


def samba101():
    counts = {}
    diff = []
    for r in baseline:
        i = int(r["row"])
        counts[i] = []
        for key, n in zip(
            ["matched", "unmatched", "total"], [587] * 3 if i == 1 else [221, 366, 587]
        ):
            k = int(r[key].split()[0])
            counts[i].append(k)
            if k and pct(k, n) != float(r[key].split("(")[1].split("%")[0]):
                diff.append((i, key, pct(k, n)))
        assert sum(counts[i][:2]) == counts[i][2]
    print("Table 1 cells differing with nearest tenth on given totals", diff)
    for part, total in [
        ([3, 15, 21], 1),
        (range(4, 15), 3),
        (range(16, 21), 15),
        (range(24, 28), 1),
        (range(29, 35), 1),
    ]:
        assert [sum(counts[i][j] for i in part) for j in range(3)] == counts[total]
    assert sum((i - 28) * counts[i][-1] for i in range(29, 35)) == 863
    assert 221 - counts[29][0] == 75 and pct(26, 43) == 60.5
    assert [pct(k, 587) for k in [37, 39]] == [6.3, 6.6]
    assert sum([45, 45, 27, 101, 82, 37, 153, 34]) == 524
    assert (
        258 + 269
        == 405 + 122
        == 75 + 84 + 90 + 278
        == 364 + 104 + 59
        == 361 + 166
        == 344 + 183
        == 527
    )
    ns = [221, 366, 166, 361, 142, 263, 24, 98]
    misses = []
    for j, group in enumerate(rates):
        ks = [round(v * n / 100) for v, n in zip(group, ns)]
        for i, (v, n, k) in enumerate(zip(group, ns, ks)):
            if pct(k, n) != v:
                assert all(pct(a, n) != v for a in range(n + 1))
                misses.append((j, i, pct(k, n)))
        assert [ks[4] + ks[6], ks[5] + ks[7]] == ks[2:4]
        ps = [pearson(ks[i], ns[i], ks[i + 1], ns[i + 1]) for i in range(0, 8, 2)]
        assert [p < 0.05 for p in ps] == [True, True, True, False]
        assert (
            round(pearson(ks[0] - ks[2], 55, ks[2], 166), 3) == [0.200, 0.002, 0.000][j]
        )
        print("S1 counts at nearest integers and Pearson tests", ks, ps)
    assert misses == [(1, 5, 31.6), (1, 7, 27.6)]


def split101():
    # PFS every 6 months, OS every 12. Zeros extend past end of bone curves.
    parts = [
        (
            [166, 59, 34, 18, 9, 7, 7, 7, 5, 4, 2, 2, 0, 0, 0],
            [142, 52, 29, 16, 8, 7, 6, 6, 5, 4, 2, 2, 0, 0, 0],
            [24, 7, 7, 2, 1, 0, 0, 0, 0],
        ),
        (
            [361, 70, 26, 17, 11, 7, 6, 4, 3, 2, 2, 2, 0, 0, 0],
            [263, 53, 20, 14, 10, 6, 5, 3, 3, 2, 2, 2, 0, 0, 0],
            [98, 17, 6, 3, 1, 1, 1, 1, 0],
        ),
        (
            [166, 96, 50, 29, 20, 11, 5, 3, 0, 0, 0, 0, 0],
            [142, 86, 45, 25, 18, 10, 5, 3, 0, 0, 0, 0, 0],
            [24, 10, 5, 4, 2, 1, 0, 0, 0, 0, 0],
        ),
        (
            [361, 150, 65, 37, 22, 15, 10, 6, 3, 3, 2, 1, 0],
            [263, 117, 46, 27, 15, 9, 5, 4, 2, 2, 2, 1, 0],
            [98, 33, 19, 10, 7, 6, 5, 2, 1, 1, 0],
        ),
    ]
    for j, (pooled, soft, bone) in enumerate(parts):
        mismatch = [
            (i * (6 if j < 2 else 12), a, b + c)
            for i, (a, b, c) in enumerate(
                zip(pooled, soft, bone + [0] * (len(soft) - len(bone)), strict=True)
            )
            if a != b + c
        ]
        assert mismatch == ([(12, 34, 36), (36, 7, 6), (42, 7, 6)] if not j else []), (
            mismatch
        )


def genie():
    assert sum([98, 22, 15, 14, 9, 6, 6, 5, 3, 1, 1, 1, 1]) == 182
    assert [
        round(100 * k / n, 2) for k, n in [(2, 182), (1, 182), (707, 3986), (707, 986)]
    ] == [1.10, 0.55, 17.74, 71.7]
    assert [
        (k, n) for n in range(1, 15) for k in range(n + 1) if pct(k, n) == 62.5
    ] == [(5, 8)]


def sources(d):
    import fitz
    import numpy as np
    import openpyxl
    from lxml import etree as e
    from PIL import Image

    def raw(k):
        return (d / k).read_bytes()

    for k, v in json.loads((P / "sources.json").read_text())["items"].items():
        if v.get("sha256"):
            assert hashlib.sha256(raw(k)).hexdigest() == v["sha256"], k

    def text(el):
        return " ".join("".join(el.itertext()).split())

    def xml(k):
        return e.fromstring(raw(k))

    def doc(k):
        return text(
            e.fromstring(zipfile.ZipFile(io.BytesIO(raw(k))).read("word/document.xml"))
        )

    assert "Myxoid Chondrosarcoma16Mesenchymal" in doc("Table_1.docx")
    assert "extraskeletal myxoid chondrosarcoma (n=1)" in text(xml("PMC9890057"))
    a = xml("a101")
    t1, t2 = a.findall(".//table-wrap")
    for r in baseline:
        assert list(r.values())[1:] == [
            text(c) for c in t1.findall(".//tr")[int(r["row"])]
        ]
    assert [int(x[1].text) for x in t2.findall(".//tr")[8:16]] == [
        45,
        45,
        27,
        101,
        82,
        37,
        153,
        34,
    ]
    foot = next(
        text(x)
        for x in a.findall(".//body//p")
        if "extraskeletal chondrosarcoma" in text(x)
    )
    assert sum(map(int, re.findall(r"n = (\d+)", foot))) == 65
    assert all(f"{v:.1f}%" in doc("101s1") for g in rates for v in g)
    b = text(xml("PMC9843435"))
    for anchor in [
        "OS (B) and progression-free survival (C)",
        "January 2013",
        "P = 0.291",
        "P = 0.073",
        "94 patients who had molecular profiling completed",
        "3.4% (n = 7)",
    ]:
        assert anchor in b, anchor

    def pdf(k):
        return fitz.open(stream=raw(k), filetype="pdf")

    s = pdf("sup")[4].get_text()
    assert len(re.findall(r"\b(?:PD|NE|SD)\b", s.split("Supplement Table")[0])) == 20
    assert (
        "Sclerosing Epithelioid Fibrosarcoma" in s
        and "myxoid chondrosarcoma" not in s.lower()
    )

    def image(k):
        f = pdf(k)
        src = f.extract_image(f[4].get_images()[0][0])["image"]
        return np.asarray(Image.open(io.BytesIO(src)).convert("RGB")).astype("int16")

    r, _, blue = image("p101")[:, 780].T
    gap = np.flatnonzero(np.diff((abs(r - blue) > 60).astype("int8")))
    y = (gap[::2] + gap[1::2]) // 2 + 1
    assert (len(y), sum(r[y] > blue[y])) == (61, 19)
    # Coordinates refer to image scaled to width 1800 for manual calibration
    im = image("pdf")
    assert im.shape == (2340, 3977, 3)

    def col(x):
        scale = 3977 / 1800
        return im[round(630 * scale) : round(938 * scale), round(x * scale)].T

    r, g, b = col(193)
    surv = 1 - np.median(np.flatnonzero((b - r > 80) & (b - g > 30))) / len(r)
    assert 8 / 73 < surv < 0.145 < 11 / 73
    r, g, b = col(564)
    assert any((g - r > 50) & (abs(g - b) < 45)) and not any(
        (b - r > 80) & (b - g > 30)
    )
    print("Approximate blue PFS just before month 12", float(surv))
    w1, w2, w3 = [
        openpyxl.load_workbook(io.BytesIO(raw("gs" + str(i))), data_only=True).active
        for i in [1, 2, 3]
    ]
    assert w1["C7"].value == w3["A47"].value == "Extraskeletal Myxoid Chondrosarcoma"
    assert w1["D10"].value == "Myxoid Chondrosarcoma"
    assert w2["I8"].value == "NTRK3 fusion" and w2["L8"].value == 1
    assert [c.value for c in w3[47][17:26]] == [
        "IDH2 mutation",
        "3B",
        1,
        "ARID1A mutation",
        4,
        1,
        "NTRK3 fusion",
        1,
        1,
    ]
    assert [w3[f"{c}47"].value for c in "BDFHJLO"] == [14, 1, 0, 0, 1, 1, 0]
    assert [
        sum(w3[f"{c}{i}"].value or 0 for i in range(44, 57)) for c in "BDFHJLO"
    ] == [182, 2, 0, 0, 31, 40, 1]
    assert sum(w3[f"B{i}"].value or 0 for i in range(5, 42)) == 1342
    assert w3["B5"].value == 129 and w3["J50"].value is None
    for anchor in ["2/182 = 0.55%", "707/986", "62.5%", "1.10%", "17.74%"]:
        assert anchor in text(xml("PMC11874058"))
    for k in ["gcheck", "u101", "updates"]:
        assert json.loads(raw(k))["message"]["total-results"] == 0
    assert "clinically benefited more" in text(xml("PMC9780071"))
    assert "in patients with bone tumors" in text(xml("PMC10511123"))
    print("Archive checks passed")


if __name__ == "__main__":
    split101()
    samba101()
    samba102()
    genie()
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]))
    print("Smart checks", len(rows("checks.csv")))
