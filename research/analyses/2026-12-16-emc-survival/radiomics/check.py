"""Check the Zhang report. Optional second pass against receipt-keyed public files."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from math import comb, erfc, exp, log, sqrt
from pathlib import Path
from zipfile import ZipFile

base = Path(__file__).resolve().parent
meta = json.loads((base / "sources.json").read_text())
archive = Path(sys.argv[1]) if len(sys.argv) > 1 else None

with (base / "checks.csv").open() as fp:
    checks = list(csv.DictReader(fp))
assert [x["id"] for x in checks] == [f"radiomics-{i:02}" for i in range(1, 35)]
assert {x["report"] for x in checks} == {meta["identifiers"]["PMC13798919"]["doi"]}
# Table 1, order of histology rows. Columns are all, event-free, progression.
hist = [
    (9, 5, 4),
    (19, 8, 11),
    (17, 9, 8),
    (16, 13, 3),
    (8, 4, 4),
    (30, 18, 12),
    (43, 37, 6),
    (20, 10, 10),
    (2, 0, 2),
    (8, 4, 4),
    (2, 2, 0),
    (1, 0, 1),
    (10, 6, 5),
    (3, 1, 2),
    (14, 4, 10),
    (50, 14, 36),
    (40, 14, 26),
    (7, 2, 5),
    (6, 1, 5),
]
non = {4, 7, 8, 14}
excluded = {9, 12}


def totals(positions):
    return tuple(sum(hist[i - 1][j] for i in positions) for j in range(3))


all_rows = set(range(1, 20))
assert [i for i, (n, f, p) in enumerate(hist, 1) if n != f + p] == [13]
assert hist[13] == (3, 1, 2)
assert totals(all_rows) == (305, 152, 154)
assert totals(non) == (82, 61, 21)
assert totals(excluded) == (3, 0, 3)
assert totals(all_rows - non - excluded) == (220, 91, 130)
assert totals(non - {7}) == (39, 24, 15)
assert 149 - 3 == 146 and 125 + 23 == 148 and 221 + 81 == 302
assert 156 + 149 == 305 and 39 + 42 == 81 and 15 + 8 == 23
# Nine binary rows. Each entry follows Table 1 column order.
binary = [
    ((158, 147), (77, 79), (79, 70)),
    ((185, 120), (63, 93), (57, 92)),
    ((196, 109), (62, 94), (15, 134)),
    ((172, 133), (128, 28), (45, 104)),
    ((132, 173), (94, 62), (38, 111)),
    ((77, 228), (60, 96), (17, 132)),
    ((116, 189), (90, 66), (26, 123)),
    ((247, 58), (141, 15), (106, 43)),
    ((164, 141), (98, 58), (66, 83)),
]
for i, (n, a, b) in enumerate(binary):
    assert (sum(n), sum(a), sum(b)) == (305, 156, 149)
    assert (tuple(x + y for x, y in zip(a, b, strict=True)) == n) == (i >= 4)
assert [tuple(x + y for x, y in zip(a, b, strict=True)) for _, a, b in binary[:4]] == [
    (156, 149),
    (120, 185),
    (77, 228),
    (173, 132),
]
age = (156 * 57.5 + 149 * 57.42) / 305
sd = sqrt(
    (155 * 14.87**2 + 148 * 16.11**2 + 156 * 149 * (57.5 - 57.42) ** 2 / 305) / 304
)
assert (round(age), round(sd)) == (57, 15)

# Table S3. Integer units of .001. Ties at rounding boundaries allowed either way.
scores = (885, 865, 822, 846, 833, 795)


def feasible(vals, n, h):
    # For n comparable pairs and 1/h credit steps, require an integer
    # inside [n*h*(value-.0005),n*h*(value+.0005)].
    return [
        ((2 * v - 1) * n * h + 1999) // 2000 <= ((2 * v + 1) * n * h) // 2000
        for v in vals
    ]


def first(vals, h):
    return next(k for k in range(1, 1001) if all(feasible(vals, k, h)))


assert comb(17, 2) == 136 and comb(25, 2) < 312 <= comb(26, 2)
assert [first(scores, i) for i in (1, 2)] == [557, 312]
assert [first(scores[:3], i) for i in (1, 2)] == [208, 104]
assert [first(scores[3:], i) for i in (1, 2)] == [78, 39]
assert first((803, 782, 780, 789, 769, 779), 2) == 305 < comb(44, 2)
assert [
    (n, feasible(scores, n, 2))
    for n in range(1, 137)
    if sum(feasible(scores, n, 2)) >= 5
] == [(78, [True, True, False, True, True, True])]
assert [round(1000 * k / 78) for k in (69, 67.5, 64, 66, 65, 62)] == [
    885,
    865,
    821,
    846,
    833,
    795,
]
assert all(
    feasible((v,), d, 1)[0]
    for v, d in zip(scores, (52, 52, 45, 78, 78, 78), strict=True)
)
# Abstract feasibility examples only. On n=17, events with k+1 at risk
# contribute k pairs when event times are distinct. Intervening removals
# can be censorings. These are not claimed patient timelines.
for n, parts in [
    (52, [16, 15, 14, 7]),
    (45, [16, 15, 14]),
    (78, [16, 15, 14, 13, 12, 8]),
]:
    assert sum(parts) == n and len(set(parts)) == len(parts) and max(parts) < 17
assert round(64 / 78, 3) == 0.821
assert all(
    x[0] == max(x)
    for x in [
        (819, 767, 754),
        (809, 752, 743),
        (803, 782, 780),
        (789, 769, 779),
        scores[:3],
        scores[3:],
    ]
)
for ranking in ([888, 864, 843, 826], [843, 824, 819], [826, 809, 805]):
    assert ranking == sorted(ranking, reverse=True)

# Table 3. Can any log-symmetric Wald interval produce every rounded entry?
# Search interior grid points for witnesses. p=0 denotes p < .001.
cox = [
    (0.891, 0.469, 1.690, 0.723),
    (0.743, 0.507, 1.089, 0.128),
    (2.944, 1.959, 4.424, 0),
    (1.298, 0.861, 1.956, 0.213),
    (1.069, 0.610, 1.874, 0.815),
    (0.733, 0.434, 1.239, 0.246),
    (1.107, 0.794, 1.543, 0.550),
    (1.484, 1.147, 1.921, 0.003),
    (2.516, 1.963, 3.224, 0),
]


def wald(h, l, u, p):
    for i in range(-49, 50):
        for j in range(-49, 50):
            a, b = l + i / 100000, u + j / 100000
            x = sqrt(a * b)
            pv = erfc(abs(log(x) * 3.91992796908 / log(b / a)) / sqrt(2))
            if abs(x - h) < 0.0005 and (
                (p == 0 and pv < 0.001) or (p and abs(p - pv) < 0.0005)
            ):
                return True
    return False


assert all(wald(*row) for row in cox)
# Figure 5A. Two scores span ten units. Use a generous independent
# +/- four pixels for each measured width to test graphical uncertainty.
for length, delta, target in [(478, 10, 1.484), (755, 10, 2.516), (116, 1, 2.944)]:
    low = exp((length - 4) * 100 / (755 + 4) / delta * (755 - 4) / 180 * 13 / (673 + 4))
    high = exp(
        (length + 4) * 100 / (755 - 4) / delta * (755 + 4) / 180 * 13 / (673 - 4)
    )
    assert not low - 0.0005 <= target <= high + 0.0005
    print("Nomogram conditional HR range", round(low, 3), round(high, 3))
assert sum([14, 4, 3, 3, 2, 1]) == 27 and sum([14, 5, 7, 2, 1, 1, 1]) == 31
for ranking in ([493, 452, 384], [519, 415, 391]):
    assert ranking == sorted(ranking, reverse=True)
print("Subgroups, patient counts, pair bounds and regression checks passed")


def clean(x):
    return " ".join(" ".join(x.itertext()).split())


def images(path):
    import numpy as np
    from PIL import Image

    def planes(fig):
        a = np.asarray(
            Image.open(path / f"40644_2026_1123_Fig{fig}_HTML.webp").convert("RGB"),
            dtype=int,
        )
        return a.transpose(2, 0, 1)

    r, g, b = planes(4)
    assert r.shape == (2392, 1600)
    dark = (r < 100) & (g < 100) & (b < 100)
    blue = (b - r > 60) & (g > r + 15)
    amber = (r - b > 60) & (g > b + 12)
    # y boundaries, x for 20 and 60, high or low risk drop around 59, low tail.
    spots = [
        (55, 500, 1092, 1339, "blue", 1448),
        (654, 1108, 1064, 1267, "none", 1446),
        (1259, 1713, 1066, 1269, "amber", 1448),
        (1864, 2317, 1064, 1267, "none", 1370),
    ]
    for y, bot, p, q, label, end in spots:
        for tick in (p, q):
            assert dark[bot + 2 : bot + 8, tick - 2 : tick + 3].sum() >= 3

        def xx(t, p=p, q=q):
            return round(p + (q - p) * (t - 20) / 40)

        zone = slice(xx(57), xx(61) + 1)
        high = blue[y - 1 : bot + 2, zone]
        low = amber[y - 1 : bot + 2, zone]
        assert (high.sum(0).max() >= 12) == (label == "blue")
        assert (low.sum(0).max() >= 12) == (label == "amber")
        if label == "none":
            assert low.sum(0).max() <= 5
            assert len(set(np.where(low)[0])) <= 5
            assert len(set(np.where(high)[0])) <= 5
        assert abs(max(np.where(amber[y : bot + 1, :])[1]) - end) <= 2
    r, g, b = planes(5)
    black = (r < 100) & (g < 100) & (b < 100)
    for y, left, right in [
        (73, 443, 1198),
        (119, 443, 921),
        (164, 443, 1198),
        (210, 443, 559),
        (255, 443, 1199),
        (301, 470, 1143),
    ]:
        xs = np.where(black[y - 1 : y + 1, 400:].any(axis=0))[0] + 400
        assert abs(xs.min() - left) <= 2 and abs(xs.max() - right) <= 2
    curve = (b > r + 40) & (b > g + 30)
    assert all(curve[680:695, j].any() for j in range(281, 286))
    assert (903 - 695) / (903 - 558) > 0.60 and 0.49 < (283 - 92) / (475 - 92) < 0.51
    r, g, b = planes(3)
    assert ((r - b > 60) & (g > b + 12))[217:228, 566].any()
    assert 0.32 < (566 - 477) / (744 - 477) < 0.35 and (277 - 217) / (277 - 36) < 0.26


def verify(path):
    for name, r in meta["files"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((path / name).read_bytes()).hexdigest() == r["sha256"]
            ), name
    x = ET.parse(path / "PMC13798919")
    t1, t2, t3 = x.findall("body//table-wrap")

    def tab(t):
        return [[clean(v) for v in row] for row in t.iter("tr")]

    rows = tab(t1)
    assert "extraskeletal myxoid chondrosarcoma" in rows[27]
    assert [tuple(map(int, r[1:])) for r in rows[14:]] == hist
    assert [
        tuple(tuple(map(int, v.split("/"))) for v in r[1:]) for r in rows[4:13]
    ] == binary
    assert [round(1000 * float(r[2].split("(")[0])) for r in tab(t2)[2:]] == [
        824,
        819,
        767,
        754,
        843,
        805,
        809,
        752,
        743,
        826,
        864,
        888,
    ]
    mr = next(r for r in tab(t3) if r[0] == "multiple")
    assert mr[2] == "0.128" and "0.743" in mr[3]
    tc = [
        r
        for r in tab(t3)
        if len(r) == 4 and "(" in "".join(r[2:]) and "0." in "".join(r[2:])
    ]
    for i, (r, (h, l, u, p)) in enumerate(zip(tc, cox, strict=True)):
        z = re.findall(r"\d+\.\d+", " ".join(r[2:]))
        if i == 1:
            z = z[1:] + z[:1]
        assert list(map(float, z)) == [h, l, u, p or 0.001], z
    raw = clean(x.getroot())
    for phrase in [
        "305 patients",
        "221 were classified as cellular (125 events)",
        "81 as non‑cellular (23 events)",
        "myxoid ( n = 39, events = 15)",
        "lipomatous ( n = 42, events = 8)",
        "local recurrence or distant metastasis",
        "No datasets were generated or analysed",
        "clear cell chondrosarcoma",
        "80%",
        "149 patients experienced disease progression",
    ]:
        assert phrase in raw, phrase
    pdf = (
        subprocess.check_output(["pdftotext", "-layout", str(path / "pubpdf"), "-"])
        .decode()
        .split("\f")
    )
    assert meta["files"]["pmcpdf"]["sha256"] == meta["files"]["pubpdf"]["sha256"]
    assert re.search(r"extraskeletal myxoid +3 +1 +2", pdf[4])
    assert re.search(r"Rhabdomyosarcoma +10 +6 +5", pdf[4])
    assert re.search(r"multiple +< 0.001 +0.128 +0.743", pdf[9])
    assert "0.888(0.857" in pdf[5] and "No datasets were generated" in pdf[9]
    with ZipFile(path / "40644_2026_1123_MOESM1_ESM.docx") as zipfile:
        s = ET.fromstring(zipfile.read("word/document.xml"))
        assert len([v for v in zipfile.namelist() if v.startswith("word/media/")]) == 3
    st = [
        [
            ["".join(c.itertext()).strip() for c in r.findall("{*}tc")]
            for r in t.findall("{*}tr")
        ]
        for t in s.findall(".//{*}tbl")
    ]
    assert len(st) == 4
    for t, n in zip(st[:2], [27, 31], strict=True):
        labels = [f.strip() for r in t[1:] for f in r[1].split(",")]
        assert len(set(labels)) == n == sum(int(r[2]) for r in t[1:])
        assert sum("_glszm_" in f for f in labels) == 14
    assert [sum("_glcm_" in r[1] for r in t[1:]) for t in st[:2]] == [2, 1]
    assert [len(re.findall("_glcm_", str(t))) for t in st[:2]] == [3, 1]
    assert [int(x.split(".")[1][:3]) for r in st[2][1:] for x in r[1:]] == [
        384,
        415,
        452,
        391,
        493,
        519,
    ]
    assert [int(r[3].split(".")[1][:3]) for r in st[3][1:]] == [
        803,
        782,
        780,
        789,
        769,
        779,
        *scores,
    ]
    assert "events=23" in st[3][7][0] and "events=125" in st[3][1][0]
    assert "non‑R0 resection" in clean(s)
    assert len(ET.parse(path / "pm").findall(".//CommentsCorrections")) == 0
    assert not ET.parse(path / "elink").findall(".//Link/Id")
    assert json.loads((path / "updates").read_bytes())["message"]["total-results"] == 0
    assert json.loads((path / "oa").read_bytes())["cited_by_count"] == 0
    assert (
        json.loads((path / "ep").read_bytes())["resultList"]["result"][0][
            "citedByCount"
        ]
        == 0
    )
    for f, phrase in [
        ("hu", "122 consecutive patients"),
        ("ref11", "expanded 3 mm"),
        ("ref13", "10 mm outward"),
        ("ref14", "10 mm in three dimensions"),
        ("ref28", "grade of STS malignancy"),
        ("ref29", "meningiomas and brain metastases"),
    ]:
        assert phrase in clean(ET.parse(path / f).getroot()), f
    assert "clear cell" not in clean(
        ET.parse(path / "ref11").find("body")
    ).lower().replace("-", " ")
    assert "No datasets" in clean(x.getroot())
    assert "122 STS patients" in clean(ET.parse(path / "overlap").getroot())
    assert "equal contribution note" in (path / "36042117").read_text()
    images(path)
    print("Verified archive hashes, text, figures and supplement")


if archive:
    verify(archive)
