import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def pmdata(f):
    for a in E.parse(f).findall("PubmedArticle"):
        z = {
            r.get("IdType"): norm(r)
            for r in a.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert z["pubmed"] == a.findtext("./MedlineCitation/PMID")
        yield {
            "pmid": z["pubmed"],
            "pmcid": z.get("pmc", ""),
            "doi": z.get("doi", "").lower(),
            "title": norm(a.find(".//ArticleTitle")),
            "year": norm(a.find(".//PubDate/Year"))
            or norm(a.find(".//PubDate/MedlineDate"))[:4],
        }


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


def build(p):
    return E.parse(p)


from fractions import Fraction as F
from math import comb, exp

rows = read("checks.csv")
assert len(rows) == 23


def upper(n, p):
    # Max failures given the lower edge of nearest-percent rounding.
    return n * (201 - 2 * p) // 200


sizes = (68, 162, 230)
risk = (57, 109, 39)
pct = (92, 84, 50)
caps = [upper(n, p) for n, p in zip(sizes, pct)]
assert caps == [5, 26, 116]
assert 295 + 71 == 366 and 366 + 107 == 473
limit = sum(caps) + 473 - sum(sizes)
assert limit == 160 and F(366 - limit, 366) == F(103, 183) > F(465, 1000)
assert F(366 - sum(upper(n, p - 1) for n, p in zip(sizes, pct)) - 13, 366) > F(
    475, 1000
)
assert [n - r - u for n, r, u in zip(sizes, risk, caps)] == [
    6,
    27,
    75,
] and 6 + 27 + 75 > 107
# At least 196 failures would be required by month 6 even if all censors came first.
assert 1 - F(195, 366) > F(465, 1000) > 1 - F(196, 366)
assert [upper(n, p) for n, p in zip([67, 164, 235], [91, 84, 50])] == [6, 27, 118]
assert 56 + 111 + 72 <= 241 and 67 + 164 + 235 == 466 and 481 - 466 == 15
assert 285 + 129 + 59 == 473 and 291 + 167 == 458 and 298 + 167 - 458 == 7
assert 281 + 127 + 57 == 465 and 164 + 289 == 453
assert 178 + 141 + 37 + 42 + 75 == 473 and 180 + 145 + 38 + 42 + 76 == 481


def fits(x, n, p10):
    return (2 * p10 - 1) * n <= 2000 * x < (2 * p10 + 1) * n


def hits(n, p):
    return [x for x in range(n + 1) if fits(x, n, p)]


assert [
    hits(n, p)
    for n, p in [(348, 161), (348, 374), (164, 85), (164, 238), (348, 534), (164, 323)]
] == [[56], [130], [14], [39], [186], [53]]
assert (
    7 + 63 == 56 + 14 and 130 + 39 == 169 and 186 + 53 == 239 and 512 - 239 - 20 == 253
)
assert [n for n in range(328, 349) if fits(56, n, 166) and fits(14, 492 - n, 90)] == [
    337
]


def chi(x, y):
    m, n = sum(x), sum(y)
    return sum(
        F((a * n - b * m) ** 2, m * n * (a + b)) for a, b in zip(x, y, strict=True)
    )


stat = chi([56, 130, 151], [14, 39, 102])
assert 18.9593 < stat < 18.9594 and 0.00007639 < exp(-float(stat) / 2) < 0.0000764


def fisher(a, b, c, d):
    total = a + b + c + d
    ways = [comb(a + c, j) * comb(b + d, a + b - j) for j in range(a + c + 1)]
    assert sum(ways) == comb(total, a + b)
    return F(sum(t for t in ways if t <= ways[a]), sum(ways))


assert 0.02628 < fisher(56, 281, 14, 141) < 0.02630
assert fisher(186, 151, 53, 102) < 0.0001
assert [n for n in range(1, 46) if hits(n, 24)] == [41, 42]
assert not any(hits(n, 21) for n in range(1, 46))
assert [
    (x, n, 56 - x, 337 - n)
    for n in range(182, 194)
    for x in hits(n, 164)
    if fits(56 - x, 337 - n, 169)
] == [(30, 183, 26, 154), (31, 189, 25, 148)]
assert not any(hits(n, 71) for n in range(43, 51))
assert not hits(114, 564) and not hits(177, 365) and not hits(316, 154)
assert 177 + 309 + 7 + 19 == 512 and 114 + 379 == 493 and fits(114, 493, 231)
assert all(
    fits(a, n, t)
    for a, n, t in [(62, 170, 365), (48, 311, 154), (62, 110, 564), (48, 110, 436)]
)
assert 493 - 170 - 311 == 12 and 114 - 110 == 4
# S1 in printed row order. ORR, PD, SD, NA.
sup = [
    (1, 0, 1, 0),
    (0, 2, 0, 0),
    (1, 2, 0, 0),
    (0, 0, 0, 1),
    (0, 2, 3, 0),
    (0, 0, 1, 0),
    (1, 1, 1, 0),
    (0, 2, 1, 0),
    (0, 2, 1, 1),
    (0, 0, 1, 0),
    (0, 1, 0, 0),
    (0, 2, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 1, 0, 0),
    (0, 1, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 0, 1),
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 0, 1),
    (0, 2, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 1, 0),
    (0, 1, 0, 1),
    (0, 1, 0, 0),
]


def total(v):
    return [sum(x) for x in zip(*v, strict=True)]


assert len(sup) == 26 and total(sup) == [4, 23, 12, 5]
mapped = [1, 2, 3, 4, 5, 6, 8, 10, 12, 13, 15]
assert total([sup[i - 1] for i in mapped]) == [2, 12, 7, 1]
assert total([sup[i - 1] for i in mapped + [11, 14, 17]]) == [2, 14, 8, 1]
assert total([(2, 14, 8, 1), (1, 6, 4, 0)]) == [3, 20, 12, 1]
assert (
    61 + 1 + 20 == 82
    and round(100 * (6 + 10) / 61) == 26
    and 41 * 3 == 123
    and 69 * 3 == 207
)
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    for t, n, num in [("NCT02793050", 510, 1), ("NCT01548144", 178, 4)]:
        data = json.loads((raw / t).read_bytes())
        m = data["protocolSection"]
        assert not data["hasResults"] and m["designModule"]["enrollmentInfo"] == {
            "count": n,
            "type": "ACTUAL",
        }
        assert len(m["armsInterventionsModule"]["armGroups"]) == num
        assert len(m["outcomesModule"]["primaryOutcomes"]) == 1
        if n == 510:
            assert (
                len(m["contactsLocationsModule"]["locations"]) == 26
                and len(m["outcomesModule"]["secondaryOutcomes"]) == 5
                and len(m["outcomesModule"]["otherOutcomes"]) == 1
            )
            assert "Post-trabectedin" in str(m["outcomesModule"])
    for p, terms in {
        7958606: ["56.4%", "36.5%", "15.4%", "0.00227", "86.4%", "16.6%", "Table S1"],
        9780071: ["EMC", "MPNST", "NCT02793050"],
        8114359: [
            "RECIST 1.0",
            "RECISTv1.1",
            "DCTN1-ALK",
            "69 cycles",
            "41 cycles",
            "EWSR1-CREB3L1",
        ],
        4467062: ["alternating days", "200 mg", "NCT01548144"],
        5130597: ["NCT01548144", "CREB1"],
        11874058: ["48 cycles", "NCT01548144"],
    }.items():
        text = norm(E.parse(raw / ("PMC" + str(p))).getroot())
        for name in terms:
            assert name in text, (p, name)
    assert (raw / "pdf7958606").read_bytes().startswith(b"%PDF")
    assert (raw / "oacancers-13-01053-s001.pdf").read_bytes().startswith(b"%PDF")
    for x in ["status0", "status2", "updatestatus"]:
        assert json.loads((raw / x).read_bytes())["message"]["total-results"] == 0
print(
    "Six-month event ceiling",
    limit,
    "minimum PFS",
    float(F(206, 366)),
    "three-category p",
    exp(-float(stat) / 2),
)
