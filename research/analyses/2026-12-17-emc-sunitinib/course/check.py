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


import re
from fractions import Fraction
from itertools import product
from math import comb, prod

assert len(read("checks.csv")) == 28
assert [int(r["ref"]) for r in read("references.csv")] == list(range(1, 40))
assert (
    len(
        [
            r
            for r in read("coverage.csv")
            if r["area"] == "figures" and r["record"] == "PMID:23058004"
        ]
    )
    == 4
)
assert [
    b - a
    for a, b in zip(
        [2006 * 12 + 10, 2008 * 12 + 2, 2009 * 12 + 12],
        [2008 * 12 + 2, 2009 * 12 + 12, 2011 * 12 + 6],
        strict=True,
    )
] == [16, 22, 18]
assert [round(100 * n / 22) for n in (2, 18, 2)] == [9, 82, 9]
assert [round(100 * n / 24) for n in (13, 22)] == [54, 92]
assert [
    n
    for n in range(1, 25)
    if {29.2, 16.7, 12.5} <= {round(100 * x / n, 1) for x in range(n + 1)}
] == [24]
assert [round(100 * x / 24, 1) for x in (7, 4, 3)] == [29.2, 16.7, 12.5]


def overlap(a, b, n):
    return [x for x in range(n + 1) if min(a - x, b - x, n - a - b + x) >= 0]


for n, least in [(24, 10), (23, 11)]:
    assert overlap(18, 16, n) == list(range(least, 17))
    assert [min(overlap(16, g, n)) for g in (20, 22)] == [least + 2, least + 4]


def operating(g, p):
    return sum(
        comb(20, i) * comb(2, j) * p ** (i + j) * (1 - p) ** (22 - i - j)
        for i in range(g, 21)
        for j in range(3)
        if i + j >= 15
    )


assert [round(operating(g, p), 6) for g in [13, 14] for p in [0.5, 0.8]] == [
    0.066900,
    0.943855,
    0.048418,
    0.908943,
]


def km(x):
    return prod(Fraction(23 - i - e, 23 - i) for i, e in enumerate(x))


ok = [
    x
    for x in product((0, 1), repeat=7)
    if Fraction(765, 1000) <= km(x) < Fraction(775, 1000)
]
assert len(ok) == 13 and {sum(x) for x in ok} == {5}
assert round(100 * 16 / 23, 1) == 69.6 and round(900 / 17) == 53
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    z = build(raw / "PMC3534218")
    assert (
        len(z.findall(".//fig")) == 4
        and not z.findall(".//table-wrap")
        and not z.findall(".//supplementary-material")
    )
    assert len(build(raw / "supp").findall(".//{*}Key")) == 8
    assert [r["pmid"] for r in read("references.csv")] == [
        r.findtext('.//pub-id[@pub-id-type="pmid"]', "") for r in z.iter("ref")
    ]
    assert len(list(pmdata(raw / "ref"))) == 37
    assert all(
        s in norm(z.find(".//body"))
        for s in [
            "50 g/day",
            "5 weeks",
            "5 months after",
            "2 months from",
            "4 months from",
        ]
    )
    assert "50 mg/day" in norm(z.find(".//abstract"))

    def js(a):
        return json.loads((raw / a).read_text())

    for a in ["new12", "supdate"]:
        assert js(a)["message"]["total-results"] == 0
    t = re.sub("<[^>]+>", "", js("newconf")["message"]["abstract"])
    assert all(
        s in t
        for s in ("16/23", "77%", "18 (82%)", "29.2%", "6/23", "13.2", "NCT03277924")
    )
    r = (
        js("reg")["protocolSection"]["descriptionModule"]["detailedDescription"]
        .split("COHORT 2 - Extraskeletal")[-1]
        .split("COHORT 3")[0]
    )
    assert "13 cases over the 20" in r and "15 patients" in r
    assert any(
        i["citingPaper"]["externalIds"].get("PubMed") == "42165400"
        for i in js("scite")["data"]
    )
    a = build(raw / "PMC13367083")
    assert "jco.2025.43.16_suppl.11513" not in norm(a.getroot()).lower()
    assert any(
        "jco.2024.42.16_suppl.11513" in norm(r).lower() and "angiosarcomas" in norm(r)
        for r in a.iter("ref")
    )
    for ref, key, disease in [
        ("cit0105", "asps", "alveolar soft-part"),
        ("cit0142", "angio", "angiosarcomas"),
    ]:
        record = js(key)["message"]
        assert disease in record["title"][0].lower()
        assert record["DOI"].lower() in norm(a.find(f'.//ref[@id="{ref}"]')).lower()
    assert "alveolar soft-part" in norm(a.find('.//ref[@id="cit0105"]')).lower()
    assert any("NCT05836571" in norm(i) and "EMC" in norm(i) for i in a.iter("tr"))
print(
    "Two cases, 39 references, separate response sets, stage gates and 13 compatible histories"
)
