"""Test Park et al. against all patients in Table 3 and supplementary e-1."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from itertools import product
from math import comb, prod
from pathlib import Path
from statistics import NormalDist, median
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def text(node):
    return " ".join(" ".join(node.itertext()).split())


def supplements(p):
    with ZipFile(p) as doc:
        t = ET.fromstring(doc.read("word/document.xml"))
    for e in t.iter():
        e.tag = e.tag.split("}")[-1]

    def joined(x):
        return "".join(y.text or "" for y in x.iter("t")).strip()

    return [
        [[joined(d) for d in row.iter("tc")] for row in tbl.iter("tr")]
        for tbl in t.iter("tbl")
    ], joined(t)


def verify_files(cache, src):
    for k, r in src["items"].items():
        if "sha256" in r:
            assert (
                hashlib.sha256((cache / k).read_bytes()).hexdigest() == r["sha256"]
            ), k
    assert src["items"]["pdf"]["sha256"] == src["items"]["springer.pdf"]["sha256"]
    pages = (
        subprocess.check_output(["pdftotext", "-layout", str(cache / "pdf"), "-"])
        .decode()
        .split("\f")
    )
    assert re.search(
        "#4 .*Extraskeletal myxoid .*Buttock .*10.5/Subcutaneous.*12 .*Short-term .*0.8 ",
        pages[5],
    )
    assert "0.8 cm" in pages[4] and "18.5 months" in pages[3]
    assert "59.6" in pages[3] and "40.4" in pages[3] and "94 women" in pages[0]
    assert "7.1 (5.3, 11.5)" in pages[8]
    assert not ET.parse(cache / "pm").findall(".//CommentsCorrections")
    assert json.loads((cache / "title").read_bytes())["esearchresult"]["idlist"] == [
        "38243293"
    ]
    assert json.loads((cache / "notices").read_bytes())["message"]["total-results"] == 0
    assert not json.loads((cache / "cr").read_bytes())["message"]["relation"]
    assert len(json.loads((cache / "citing").read_bytes())["results"]) == 8
    for k, ref in [("c0.xml", "111."), ("c1.xml", "1."), ("c4.xml", "30.")]:
        doc = ET.parse(cache / k)
        entry = next(r for r in doc.iter("ref") if src["doi"] in text(r))
        assert text(entry).startswith(ref) and any(
            x.get("rid") == entry.get("id") for x in doc.iter("xref")
        )
    assert "Vasileiou G" in (cache / "c6.html").read_text()
    assert any(
        r.get("DOI") == src["doi"]
        and r["doi-asserted-by"] == "crossref"
        and "breast reconstruction" in r["unstructured"]
        for r in json.loads((cache / "c6.cr").read_bytes())["message"]["reference"]
    )
    t = ET.parse(cache / "main.xml")
    assert len(list(t.iter("supplementary-material"))) == 3
    assert "STARD" in supplements(cache / "S1")[1]
    s2 = supplements(cache / "S2")[1]
    assert all(q in s2 for q in ["94 women", "18.5 months", "0.8 cm", "75 patients"])
    (s, u), _ = supplements(cache / "S3")
    a, b, c, d, e = [
        [[text(cell) for cell in row] for row in tab.iter("tr")]
        for tab in t.iter("table-wrap")
    ]
    assert [a[i - 1][1] for i in [3, 4, 7, 8, 9, 11, 12, 13]] == [
        "104 (59.6)",
        "94 (40.4)",
        "65 (32.8)",
        "1 (0.5)",
        "132 (66.7)",
        "134 (67.7)",
        "11 (5.6)",
        "63 (31.8)",
    ]
    assert b[9] == ["Extraskeletal myxoid chondrosarcoma", "5 (2.5)"]
    assert sum(int(r[1].split()[0]) for r in b[2:11]) == 171
    foot = text(list(t.iter("table-wrap"))[1].find("table-wrap-foot"))
    assert sum(map(int, re.findall(r"n = (\d+)", foot))) == 27
    assert "extraskeletal mesenchymal chondrosarcoma (n = 1)" in foot
    for l, h in [(14, 21), (23, 24), (26, 29), (31, 32)]:
        assert sum(int(r[1].split()[0]) for r in b[l - 1 : h]) == 198
    assert "73" in u[0][2] and [r[1] for r in u[2:4]] == ["104 (52.5)", "94 (47.5)"]
    for l, h in [(3, 4), (7, 10), (12, 14), (16, 17), (20, 21), (23, 24)]:
        assert [sum(int(r[j].split()[0]) for r in u[l - 1 : h]) for j in (1, 2)] == [
            198,
            73,
        ]
    for k in [
        "94 women",
        "all patients except one",
        "0.8 cm",
        "18.5 months",
        "75 patients",
    ]:
        assert k in text(t.getroot())
    r = c[2:]
    assert [x[0].split()[0] for x in r] == [f"#{i}" for i in range(1, 21)]
    assert [i for i, x in enumerate(r, 1) if "Extraskeletal myxoid" in x[1]] == [4]
    emc = r[3]
    assert "(Grade 2)" in emc[1] and emc[2:9] == [
        "Buttock",
        "10.5/Subcutaneous",
        "-/-",
        "12",
        "Short-term USG",
        "0.8",
        "Subcutaneous",
    ]
    assert emc[9].startswith("Two") and emc[10] == "Nonpalpable"
    assert [x[6].split("(")[-1].rstrip(")") for x in r] == ["Short-term USG"] * 7 + [
        "MR",
        "P/E",
        "P/E",
        "MR",
        "P/E",
        "P/E",
        "P/E",
    ] + ["MR"] * 5 + ["P/E"]
    assert [int(x[5]) for x in r] == TIME
    assert sorted(round(10 * float(x[7])) for x in r if x[7][0].isdigit()) == ALL_SIZE
    assert r[13][7].startswith("NA") and sum(x[8] == "Subcutaneous" for x in r) == 12
    assert all((x[10] == "Palpable") == ("P/E" in x[6]) for x in r)
    assert [float(x[7]) for x in r[:7]] == US_SIZE
    assert [float(x[3].split("/")[0]) for x in r[:7]] == INITIAL
    assert [(x[1][-2], x[3].lower().endswith("subcutaneous"), x[4]) for x in r[:7]] == [
        ("3", False, "+/+"),
        ("2", True, "+/+"),
        ("2", True, "+/-"),
        ("2", True, "-/-"),
        ("3", False, "-/-"),
        ("2", True, "+/-"),
        ("2", False, "+/+"),
    ]
    assert [s[i - 1][1] for i in (3, 4, 6, 7, 8, 9, 11, 12, 14, 15, 17, 18)] == [
        z for group in GROUPS for z in group[3]
    ]
    assert [s[i - 1][2] for i in (2, 5, 10, 13, 16)] == [
        "0.71",
        "0.13",
        "0.71",
        "> 0.99",
        "0.68",
    ]
    assert d[2] + e[2] == DISPLAY


# Rows in Table 3 except where sorted. Size in cm, all sizes in mm for exact sorting.
TIME = [9, 9, 12, 12, 3, 30, 30, 27, 27, 15, 15, 1, 22, 21, 18, 12, 18, 36, 24, 21]
US_SIZE = [1.1, 2.2, 0.9, 0.8, 1.7, 1.5, 3]
INITIAL = [4, 4.5, 1.3, 10.5, 22, 4.3, 2.8]
ALL_SIZE = [8, 8, 9, 9, 11, 12, 13, 15, 16, 17, 17, 22, 24, 30, 30, 31, 35, 50, 60]
GROUPS = [
    ("grade", [122, 76], [5, 2], ["4.1 (1.7, 9.2)", "2.6 (0.7, 9.0)"], 0.71),
    (
        "size",
        [94, 62, 30, 12],
        [5, 0, 1, 1],
        ["5.3 (2.3, 11.9)", "0 (0.0, 5.8)", "0.03 (0.0, 16.7)", "0.08 (1.4, 35.4)"],
        0.13,
    ),
    ("depth", [103, 95], [3, 4], ["2.9 (1.0, 8.2)", "4.2 (1.6, 10.3)"], 0.71),
    ("radiation", [65, 133], [2, 5], ["3.1 (0.8, 10.5)", "3.8 (1.6, 8.5)"], 1),
    ("chemotherapy", [134, 64], [4, 3], ["3.0 (1.2, 7.4)", "4.7 (1.6, 12.9)"], 0.68),
]
DISPLAY = [
    "6.6 (3.9, 10.9)",
    "3.5 (1.7, 7.1)",
    "10.1 (6.6, 15.1)",
    "1.0 (0.0, 3.6)",
    "2.5 (1.1, 5.8)",
    "3.5 (1.7, 7.1)",
    "3.5 (1.7, 7.1)",
    "3.5 (1.7, 7.1)",
    "7.1 (5.3, 11.5)",
]


def fisher(n, x):
    # Probability-ordering Fisher exact test with all fixed margins.
    total = sum(x)

    def w(a):
        return prod(comb(d, k) for d, k in zip(n, a, strict=True))

    probs = [w(v) for v in product(range(total + 1), repeat=len(n)) if sum(v) == total]
    assert sum(probs) == comb(sum(n), total)
    return sum(k for k in probs if k <= w(x)) / sum(probs)


def wilson(n, x):
    z = NormalDist().inv_cdf(0.975)
    return [
        100
        * (x + z * z / 2 + s * z * (x * (1 - x / n) + z * z / 4) ** 0.5)
        / (n + z * z)
        for s in (-1, 1)
    ]


def test_park():
    assert 639 - (182 + 69 + 43) - (35 + 18) - (41 + 34 + 14 + 5) == 198
    assert (134 + 11 + 63 - 10) == (65 + 1 + 132) == 198
    assert [round(i * 100 / 198, 1) for i in (104, 94, 5, 12)] == [52.5, 47.5, 2.5, 6.1]
    assert sorted(TIME)[9:11] == [18, 18] and sum(m <= 24 for m in TIME) == 15
    assert (min(TIME), max(TIME)) == (1, 36)
    assert median(US_SIZE) == 1.5 and median(ALL_SIZE) == 17 and len(ALL_SIZE) == 19
    assert [i for i, x in enumerate(US_SIZE, 1) if x == 0.8] == [4]
    assert [i for i, x in enumerate(INITIAL, 1) if 10 <= x < 15] == [4]
    assert [
        i for i, x in enumerate(TIME[:7], 1) if x not in (3, 9, 15, 21, 27, 30, 33)
    ] == [3, 4]
    assert [
        sum(a <= z < b for z in INITIAL)
        for a, b in ((0, 5), (5, 10), (10, 15), (15, 100))
    ] == GROUPS[1][2]
    comparison = []

    def record(group, n, x, shown):
        point, l, h = [float(z) for z in re.findall(r"[0-9.]+", shown)]
        low, high = wilson(n, x)
        comparison.append(
            [
                group,
                n,
                x,
                point,
                l,
                h,
                round(100 * x / n, 3),
                round(low, 3),
                round(high, 3),
            ]
        )

    for name, n, x, printed, p in GROUPS:
        assert sum(n) == 198 and sum(x) == 7
        for d, k, t in zip(n, x, printed, strict=True):
            record(name, d, k, t)
        f = fisher(n, x)
        if name == "size":
            assert round(f, 6) == 0.162294 and round(f, 2) != p
            assert round(fisher([94, 104], [5, 2]), 3) == 0.260
        else:
            assert round(f, 2) == p
    for i, (x, t) in enumerate(
        zip((13, 7, 20, 2, 5, 7, 7, 7, 14), DISPLAY, strict=True)
    ):
        record(("local", "nodes", "false")[i // 3], 198, x, t)
    assert [r[1] for r in comparison if r[3] != round(r[6], 1)] == [30, 12]
    assert round(wilson(198, 14)[0], 1) == 4.3
    assert (
        comparison[5][4] > comparison[5][3]
        and round(100 / 30, 1) == 3.3
        and round(100 / 12, 1) == 8.3
    )
    lines = [list(map(str, x)) for x in comparison]
    if "--create" in sys.argv:
        with (HERE / "rates.csv").open("w") as fh:
            csv.writer(fh, lineterminator="\n").writerows(
                [
                    [
                        "stratum",
                        "denominator",
                        "events",
                        "printed_pct",
                        "lower",
                        "upper",
                        "computed_pct",
                        "wilson_lower",
                        "wilson_upper",
                    ],
                    *lines,
                ]
            )
    assert list(csv.reader((HERE / "rates.csv").open()))[1:] == lines


def test_ahn(raw=None):
    from math import erfc, sqrt

    # By conventional type 1 and type 2, DCE true positive, false negative,
    # false positive, true negative. Input from Results, after Table 4.
    a, b = (8, 0, 3, 5), (13, 2, 1, 0)
    tp, fn, fp, tn = [x + y for x, y in zip(a, b, strict=True)]
    assert sum(a) == sum(b) == 16 and tp + fn == 23 and fp + tn == 9
    assert (tp + fp, round(100 * (tp + fp) / 32, 1)) == (25, 78.1)
    assert round(100 * 22 / 32, 1) == 68.8
    assert [
        round(100 * n / d, 1)
        for n, d in ((15, 23), (8, 9), (tp, 23), (tn, 9), (tp + b[1], 23), (a[3], 9))
    ] == [65.2, 88.9, 91.3, 55.6, 100, 55.6]

    def paired(x, y):
        d = abs(x - y)
        n = x + y
        return [
            round(v, 4)
            for v in (
                2 * sum(comb(n, i) for i in range(min(x, y) + 1)) / 2**n,
                erfc(d / sqrt(2 * n)),
                erfc((d - 1) / sqrt(2 * n)),
            )
        ]

    assert paired(a[0], b[1]) == [0.1094, 0.0578, 0.1138]
    assert paired(a[2], b[3]) == [0.25, 0.0833, 0.2482]
    assert round((0.025 ** (1 / 23)) * 100, 1) == 85.2
    if raw:
        import html

        s = " ".join(
            html.unescape(
                re.sub("<[^>]*>", " ", (raw / "famMRhtml").read_text())
            ).split()
        )
        for phrase in (
            "Extraskeletal myxoid chondrosarcoma 0 1",
            "22 patients (78.1%)",
            "13 (81.3%) true-positive",
            "eight true-positive",
            "three false-positive",
            "postoperative granulation scar",
            "optimal cutoff being 4174",
            "8863",
            "scar tissue was confirmed at wide excision",
            "0.56 (0.23–0.88)",
        ):
            assert phrase in s, phrase
        assert (
            json.loads((raw / "mrnotice").read_bytes())["message"]["total-results"] == 0
        )
        pm = next(
            x
            for x in ET.parse(raw / "famPM").iter("PubmedArticle")
            if x.findtext(".//PMID") == "37750840"
        )
        assert not pm.findall(".//CommentsCorrections")


if __name__ == "__main__":
    args = [Path(i) for i in sys.argv[1:] if i != "--create"]
    if args:
        verify_files(args[0], json.loads((HERE / "sources.json").read_text()))
    test_park()
    test_ahn(args[0] if args else None)
    checks = list(csv.DictReader((HERE / "checks.csv").open()))
    assert len({x["id"] for x in checks}) == len(checks) and all(
        all(x.values()) for x in checks
    )
    print("Park and Ahn checks verified", len(checks))
