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
from itertools import combinations, pairwise
from math import prod

L = read("landmarks.csv")
assert len(L) == 15
assert sum(int(x["n"]) for x in L[11:13]) == 55
assert [
    sum(int(x["n"]) for x in L[a:b])
    for a, b in [(0, 3), (3, 5), (5, 7), (7, 9), (9, 11)]
] == [67] * 5


def vals(row):
    return [int(row[key].split("%")[0]) for key in ["local5", "local10"]]


assert [vals(x) for x in L[:13]] == [
    [75, 50],
    [85, 75],
    [100, 100],
    [82, 82],
    [100, 55],
    [84, 67],
    [92, 92],
    [93, 93],
    [82, 62],
    [73, 73],
    [90, 70],
    [90, 90],
    [85, 85],
]
assert "76" in L[0]["local10"] and "93" in L[0]["local10"]


def km(risks):
    return 100 * prod(F(r - 1, r) for r in risks)


poss = {km(c) for i in range(3) for c in combinations(range(1, 14), i)}
assert max(x for x in poss if x < 55) == F(160, 3)
assert min(x for x in poss if x >= 55) == F(500, 9)
assert not any(int(v + F(1, 2)) == 55 for v in poss)
assert int(km([6, 3])) == 55 and km([6, 3]) - F(111, 2) == F(1, 18)
# If another event is allowed across a landmark, nearest rounding can also fit.
assert any(int(km(c) + F(1, 2)) == 55 for c in combinations(range(1, 14), 3))


def ok(a, b, r):
    q = F(1, 2)
    factor = km(r) / 100
    return (a - q) * factor < b + q and (a + q) * factor > b - q


for i, allowed in [(0, [3]), (1, [8, 9])]:
    assert [n for n in range(1, 19) if ok(*vals(L[i]), [n])] == allowed
for i in [5, 8, 10]:
    assert any(
        ok(*vals(L[i]), [a, b]) for b, a in combinations(range(2, 19), 2) if b <= 11
    )
for i in [2, 3, 6, 7, 9, 11, 12]:
    assert (vals(L[i])[0] - 0.5) / 18 > 1
prior = here.parents[1] / "2026-12-17-emc-local/paioli/risk.csv"
with prior.open() as f:
    rows = list(csv.DictReader(f))
assert [
    (int(x["at_risk"]), int(x["events"]), int(x["censored"]))
    for x in rows
    if x["panel"] == "C"
] == [
    (50, 2, 15),
    (32, 4, 31),
    (18, 6, 43),
    (11, 7, 49),
    (6, 8, 53),
    (3, 8, 56),
    (0, 9, 58),
]
assert [
    int(x["events"]) for x in rows if x["panel"] == "D" and x["month"] in ("60", "120")
] == [19, 26]
# Before each event or at a printed tick. First six events in men, next two in women.
# Check risk monotonicity within each sex including censoring across boundaries.
steps = [
    (67, 13, ""),
    (65, 13, "m"),
    (63, 12, "m"),
    (50, 10, ""),
    (49, 10, "m"),
    (42, 9, "m"),
    (32, 9, ""),
    (32, 9, "m"),
    (25, 7, "m"),
    (18, 6, ""),
    (14, 6, "f"),
    (11, 4, ""),
    (9, 3, "f"),
    (6, 2, ""),
    (3, 1, ""),
]
for (t, w, g), (u, v, _) in pairwise(steps):
    assert 0 <= v <= w - (g == "f") and 0 <= u - v <= t - w - (g == "m")
allrisk = [t for t, w, g in steps if g]
male = [t - w for t, w, g in steps if g == "m"]
assert [int(km(a)) for a in (allrisk[:6], allrisk, male)] == [86, 71, 82]
assert 12 + 26 - 3 == 9 + 26 == 35
if len(sys.argv) > 1:
    from lxml import etree as et

    raw = Path(sys.argv[1])
    verify(raw)
    tr = [
        [norm(c) for c in r.xpath("./th|./td")]
        for r in et.HTML((raw / "pitable2").read_bytes()).xpath("//tr")
    ]
    for x in L:
        assert any(
            [r[i] for i in (0, 1, 2, 4, 5)]
            == [x[v] for v in ("group", "local5", "local10", "distant5", "distant10")]
            for r in tr
            if len(r) >= 7
        )
    assert "47 months" in norm(et.HTML((raw / "asconorm").read_bytes()))
    assert (raw / "paioli2").read_bytes().startswith(b"\x89PNG")
print("Checked recurrence landmarks and rounding counterexample")
