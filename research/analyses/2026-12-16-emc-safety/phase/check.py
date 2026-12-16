"""Recheck aggregate allocations and vector-curve geometry. Supply the raw folder for receipt and source checks."""

import json
import sys
from hashlib import sha256
from itertools import product
from math import comb, exp, log, prod, sqrt
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from scipy.stats import chi2_contingency

P = Path(__file__).resolve().parent
inputs = json.loads((P / "inputs.json").read_text())
sources = json.loads((P / "sources.json").read_text())
s5 = inputs["S5"]
s7 = inputs["S7"]
curves = inputs["S3_figure"]


def triples(maximum, rr, dr, base=200):
    def vals(prop, n, limit):
        raw = prop.strip("%")
        sig = 10 if "." in raw else 1
        pct = round(float(raw) * sig)
        return [
            a for a in range(min(n, limit) + 1) if abs(100 * sig * a - pct * n) * 2 <= n
        ]

    for n in range(max(1, maximum - (214 - base)), maximum + 1):
        for a in vals(rr, n, 19):
            for b in vals(dr, n, 123):
                if a <= b:
                    yield n, a, b


def exact(ns, ks):
    k = sum(ks)

    def wt(v):
        return prod(comb(n, t) for n, t in zip(ns, v, strict=True))

    def alloc(nums, k):
        if len(nums) == 1:
            if 0 <= k <= nums[0]:
                yield (k,)
        else:
            for v in range(max(0, k - sum(nums[1:])), min(nums[0], k) + 1):
                for a in alloc(nums[1:], k - v):
                    yield (v, *a)

    w0 = wt(ks)
    return sum(w for v in alloc(ns, k) if (w := wt(v)) <= w0) / comb(sum(ns), k)


def response():
    assert [
        n
        for n in range(123, 215)
        if abs(1000 * 19 - 95 * n) * 2 <= n and abs(1000 * 123 - 615 * n) * 2 <= n
    ] == [200]
    assert round(1900 / 214, 1) == 8.9 and round(12300 / 214, 1) == 57.5
    counts = []
    for key, (caps, orr, dcr, op, dp) in s5.items():
        assert sum(caps) == 214
        solutions = [
            s
            for s in product(*(triples(*a) for a in zip(caps, orr, dcr, strict=True)))
            if list(map(sum, zip(*s))) == [200, 19, 123]
        ]
        counts.append(len(solutions))
        print("S5", key, "reported P", op, dp)
        for sol in solutions:
            ns, *ks = zip(*sol)
            p = [round(exact(ns, x), 6) for x in ks] if len(ns) <= 3 else []
            print(sol, p)
            if key == "line":
                assert p == [0.038328, 0.012527]
            if key == "screen":
                assert sol[-1] == (28, 0, 10) and p == [0.126811, 0.009582]
            if key == "prior" and ns[0] == 39:
                assert p == [0.015036, 0.003211]
            if key == "hist":
                assert sol[-1] == (32, 5, 24)
    assert counts == [1, 1, 1, 1, 2, 7, 3]
    assert [
        n
        for n in range(1, 27)
        if any(abs(100 * a - 69 * n) * 2 <= n for a in range(n + 1))
    ] == [13, 16, 26]


def margins():
    assert 13 * 2 + 3 + 211 == 240 and 240 - 214 == 26 and 214 - 13 - 2 == 199
    assert sum([11, 3, 1, 1, 2, 1, 1]) == 20 and 21 + 11 + 9 == 41
    assert sum([12, 6, 3, 1, 3, 1, 3]) == 29
    assert sum([16, 81, 1, 5, 12]) == 115 and [
        round(500 / n, 2) for n in (115, 117)
    ] == [4.35, 4.27]
    for k, (pairs, p) in s7.items():
        assert list(map(sum, zip(*pairs))) == ([140, 80] if k == "RMH" else [153, 87])
        actual = chi2_contingency(pairs, correction=False)[1]
        if p:
            assert round(actual, len(p.split(".")[1])) == float(p)
        print("S7", k, round(actual, 6), p)
    assert sum([3974, 1285, 978, 626, 99]) - 7 == 6955
    assert sum([4232, 1447, 1088, 645, 100]) == 7512
    assert (
        sum(
            [
                363,
                292,
                150,
                88,
                46,
                23,
                20,
                19,
                16,
                15,
                13,
                10,
                9,
                6,
                5,
                4,
                3,
                2,
                2,
                2,
                1,
                1,
            ]
        )
        == 1090
    )
    assert sum([26, 20, 6, 4, 3, 3, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 75
    assert 28 + 1 + 4 + 4 == 25 + 8 + 4 == 37
    assert 102 + 15 + 14 + 17 == 148 and round(1500 / 1285, 1) == 1.2
    assert sum([21, 50, 140]) == sum([53, 129, 29]) == 41 + 170 == 211
    assert sum([21, 50, 143]) == sum([53, 132, 29]) == 41 + 173 == 214
    loghr = [0.9282, 0.47, 0.7747, 0.5653, 0.4253, 0.7885]
    se = [0.277, 0.1774, 0.3802, 0.2733, 0.197, 0.2844]
    w = [1 / x**2 for x in se]
    assert round(log(2.20), 4) == loghr[-1] and [
        round(exp(loghr[-1] + z * se[-1]), 2) for z in (-1.96, 1.96)
    ] == [1.26, 3.84]
    for n in (6, 5):
        sw = sum(w[:n])
        m = sum(a * b for a, b in zip(loghr[:n], w[:n])) / sw
        est = [round(exp(m + x / sqrt(sw)), 2) for x in (0, -1.96, 1.96)]
        if n == 6:
            assert est == [1.80, 1.48, 2.18]
        print("RMH pooled PFS", n, est)


def survival():
    cens = []
    for curve, offset, risk, events in zip(
        curves,
        [79.72, 619.72],
        [[26, 23, 20, 15, 12, 8, 6, 4, 2], [26, 23, 13, 7, 3]],
        [[9.1, 10.6, 21.4, 60.8], [28.2, 46.3]],
        strict=True,
    ):
        times = [round((x - offset) * 96 / (495.08 - 79.72), 1) for x, _ in curve]
        assert [
            sum(t >= q for t in times) for q in range(0, 97, 96 // (len(risk) - 1))
        ] == risk
        y0 = 75.09
        ev = []
        c = set()
        surv = rev = 1
        med = None
        for i, (t, (_, y)) in enumerate(zip(times, curve, strict=True)):
            if y > y0:
                ev.append(t)
                surv *= 1 - 1 / (26 - i)
            else:
                c.add(t)
                rev *= 1 - 1 / (26 - i)
                if med is None and rev <= 0.5:
                    med = t
            assert abs(y - (75.09 + (1 - surv) * 149.3)) < 0.1
            y0 = y
        assert ev == events and surv > 0.5
        cens.append(c)
        print("S3", ev, "reverse median", med, "final KM", round(surv, 4))
    assert len(cens[0] & cens[1]) == 21
    print("Shared rounded censor times", len(cens[0] & cens[1]))


def docx(file):
    tree = ET.fromstring(ZipFile(file).read("word/document.xml"))
    return [
        [
            " ".join("".join(e.text or "" for e in cell.findall(".//{*}t")).split())
            for cell in row.findall("{*}tc")
        ]
        for row in tree.findall(".//{*}tr")
    ]


def rawcheck(raw):
    import fitz

    for name, item in sources["items"].items():
        if item.get("sha256"):
            assert sha256((raw / name).read_bytes()).hexdigest() == item["sha256"], name
    for key in ("updates", "updates2"):
        assert json.loads((raw / key).read_text())["message"]["total-results"] == 0
    for key in ("pm", "pm2"):
        for ref in ET.parse(raw / key).findall(".//CommentsCorrections"):
            assert not ref.get("RefType").startswith(
                ("Erratum", "Retraction", "ExpressionOfConcern")
            )
    assert (
        len(
            json.loads((raw / "el").read_text())["linksets"][0]["linksetdbs"][0][
                "links"
            ]
        )
        == 7
    )
    for name, terms in {
        "main": [
            "19/214",
            "31/117",
            "one patient was included in three",
            "1 extraskeletal myxoid chondrosarcoma",
            "60.8 months",
        ],
        "PMC10150251": ["225 patients", "214 patients", "6.5 months", "32.5 months"],
        "PMC9890057": ["214 patients", "extraskeletal myxoid chondrosarcoma (n=1)"],
        "PMC12365955": ["44% and 18%"],
    }.items():
        txt = " ".join("".join(ET.parse(raw / name).getroot().itertext()).split())
        for term in terms:
            assert term in txt, (name, term)
    assert ["Extraskeletal Myxoid Chondrosarcoma", "16"] in docx(raw / "Table_1.docx")
    sub = docx(raw / "Table_1.docx")
    headers = [i for i, r in enumerate(sub) if r[-1].lower() == "number of samples"]
    assert len(headers) == 3
    a, b, c = headers
    assert sum("Included in both cohorts" in r[-2] for r in sub[a + 1 : b]) == 7
    assert sum(int(r[-1]) for r in sub[b + 1 : c]) == 4232
    assert len(sub[c + 1 :]) == 22 and sum(int(r[-1]) for r in sub[c + 1 :]) == 1090
    assert ["Myxoid Chondrosarcoma", "13"] in sub[c + 1 :]
    assert ["Mesenchymal Chondrosarcoma", "15"] in sub[c + 1 :]
    one, two, three, four, five, six, seven = [
        docx(raw / f"mmc{i}.docx") for i in range(4, 11)
    ]
    assert list(
        map(
            sum,
            zip(
                *[
                    [int(x.split()[0]) if x != "—" else 0 for x in row[1:]]
                    for row in one[1:]
                ]
            ),
        )
    ) == [214, 26]
    assert ["Extraskelettal Myxoid Chondrosarcoma", "2 (0.9%)", "1 (3.8%)"] in one

    def rows(tbl, marker, count, size):
        idx = next(i for i, t in enumerate(tbl) if t[0] == marker) + 1
        return [
            [int(v.split()[0]) if v else 0 for v in t[1 : 1 + size]]
            for t in tbl[idx : idx + count]
        ]

    def transpose(a):
        return list(map(list, zip(*a)))

    hist = "Histotype"
    line = "Systemic treatment line of trial"
    drug = "Main molecule in trial"
    assert rows(two, drug, 5, 9) == transpose(rows(three, hist, 9, 5))
    assert rows(two, line, 3, 9) == transpose(rows(four, hist, 9, 3))
    assert rows(three, line, 3, 5) == transpose(rows(four, drug, 5, 3))
    assert rows(two, "Screening", 3, 9)[-1] == [12, 6, 3, 0, 1, 3, 0, 1, 3]
    assert rows(three, "Screening", 3, 5)[-1] == [0, 18, 10, 0, 1]
    assert rows(four, "Screening", 3, 3)[-1] == [0, 6, 23]
    assert rows(six, line, 3, 2) == [[21, 0], [11, 39], [9, 134]]
    assert rows(three, "Reason for End of Treatment", 6, 5)[3] == [0, 5, 3, 1, 2]
    assert next(r for r in three if r[0] == "Death")[2] == "5 (41%)"
    for tbl, kind in [(five, "S5"), (seven, "S7")]:
        i = 1
        for vals in inputs[kind].values():
            n = len(vals[0])
            if kind == "S5":
                assert vals[1:] == [
                    [r[j] for r in tbl[i + 1 : i + 1 + n]] for j in (1, 3)
                ] + [tbl[i][2], tbl[i][4]]
            else:
                assert vals[0] == rows(tbl, tbl[i][0], n, 2) and vals[1] == tbl[i][3]
            i += 1 + n
        assert i == len(tbl)
    with fitz.open(raw / "mmc3.pdf") as pdf:
        assert curves == [
            [[round(b.x, 2), round(b.y, 2)] for k, j, b in a["items"]]
            for a in pdf[0].get_drawings()
            if len(a["items"]) == 26
        ]
    print("Source checks passed")


if __name__ == "__main__":
    response()
    margins()
    survival()
    if len(sys.argv) > 1:
        rawcheck(Path(sys.argv[1]))
