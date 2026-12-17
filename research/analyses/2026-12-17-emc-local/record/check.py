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


import math
from itertools import product

tests = read("checks.csv")
assert [r["id"] for r in tests] == [f"record-{i:02}" for i in range(1, 58)]
assert len(read("passages.csv")) == 12 and len(read("coverage.csv")) == 28


# All percentages below are expressed as tenths of a percent.
def fits(a, b, y):
    return (2 * y - 1) * b <= 2000 * a < (2 * y + 1) * b


assert fits(39, 60, 650) and fits(44, 60, 733) and fits(18, 60, 300)
assert [n for n in range(12, 45) if fits(12, n, 300) or 12000 // n == 300] == [40]
assert fits(12, 44, 273)
pairs = [(a, b) for b in range(1, 61) for a in range(b + 1)]
assert not any(fits(a, b, 416) for a, b in pairs)
assert [(a, b) for a, b in pairs if 1000 * a // b == 416] == [
    (5 * i, 12 * i) for i in range(1, 6)
]
assert all(fits(a, b, 417) for a, b in [(5, 12), (25, 60)])
assert max(n for n in range(1, 61) if 5 * min(n, 25) > 4 * n) == 31
distant = {
    d for d, both in product(range(26), range(19)) if 18 + d - both == 25 and both <= d
}
assert distant == set(range(7, 26))
assert (
    24 + 12 + 7 == 43 and fits(2, 24, 83) and fits(3, 12, 250) and round(500 / 7) == 71
)
assert 26 + 12 + 2 + 9 == 49 and fits(14, 49, 286) and fits(20, 49, 408)
assert (
    2000 // 26 == 76 and 4000 // 26 == 153 and fits(4, 26, 154) and not fits(4, 26, 152)
)
assert 7000 // 12 == 583 and 14 - 2 - 5 == 7 and 20 - 4 - 7 == 9
assert min(x for x in range(8) if 7 + 9 - x <= 11) == 5
# Constructive checks of compatibility with rounded log-Wald intervals.
for hr, upper, limits, p in [
    (6.054, 27.652, (1.33, 27.7), 0.020),
    (5.07, 20.10, (1.3, 20.1), 0.021),
]:
    lower = hr**2 / upper
    assert (round(lower, 2 if hr > 6 else 1), round(upper, 1)) == limits
    se = math.log(upper / hr) / 1.96
    assert round(math.erfc(math.log(hr) / se / math.sqrt(2)), 3) == p


def months(a, b):
    return 12 * (b[0] - a[0]) + b[1] - a[1]


assert months((2019, 11), (2021, 4)) == 17
assert months((2020, 7), (2021, 4)) == 9
assert months((2020, 7), (2021, 10)) == 15
assert months((2021, 3), (2021, 10)) == 7
assert months((2020, 1), (2023, 1)) == 36 and months((2021, 4), (2023, 1)) == 21
assert 16 + 7 + 1 + 2 == 26 and fits(16, 26, 615) and 12 / 16 == 6 / 8 == 0.75
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)

    def j(k):
        return json.loads((raw / k).read_text())

    def has(text, *values):
        for v in values:
            assert v in text, v

    a = build(raw / "nlm").find("PubmedArticle")
    assert a.findtext(".//PMID") == "35962783"
    us = norm(a.find(".//Abstract"))
    has(
        us,
        "65.0% (n = 39)",
        "73.3% (n = 44)",
        "41.6% (n = 25)",
        "30.0% (n = 18/60)",
        "42.7 months",
        "71.0%",
        "41.4%",
        "6.054",
        "1.33-27.7",
        "0.020",
        "5.07",
        "1.3-20.1",
        "0.021",
        "85.3%",
        "30.0% (n = 12)",
        "confounded",
    )
    assert "R1" not in us and "80%" not in us
    assert all(
        j(k)["message"]["total-results"] == 0
        for k in ("cross", "upd0", "upd1", "upd2", "vform")
    )
    assert "10.1245/s10434-020-08737-7" in [
        r.get("DOI") for r in j("gusi")["message"]["reference"]
    ]
    ch = build(raw / "PMC7308468")
    tables = ch.findall(".//table-wrap")
    has(norm(tables[1]), "R0262 (7.6%)4 (15.2%)", "R1125 (41.6%)7 (58.3%)", "R22NANA")
    has(
        norm(ch.getroot()),
        "49 patients treated with curative intent",
        "20 patients (40.8%)",
        "14 patients (28.6%)",
        "four developed metastatic disease (15.4%)",
        "five had local recurrence (41.6%)",
    )
    has(
        norm(build(raw / "PMC2779719").find(".//body")),
        "2 of 24",
        "3 of 12 patients with an R1 resection",
        "5 of 7",
    )
    review = build(raw / "PMC12504171")
    pp = next(p for p in review.iter("p") if "41.6%" in norm(p))
    has(norm(pp), "With R1", "41.6% in one study", "25% in another")
    assert {"CR21", "CR46"} <= {a.get("rid") for a in pp.iter("xref")}
    assert "jso.27062" in norm(review.find('.//ref[@id="CR46"]'))
    from subprocess import check_output

    def pdf(k):
        return check_output(["pdftotext", "-layout", str(raw / k), "-"]).decode()

    has(pdf("waz"), "25% to 41.6% [8, 9]", "10.1002/jso.27062", "10.1002/cncr.23978")
    has(pdf("bonpdf"), "Gusho", "[12]")
    for pmc, n in zip(
        [
            "12398172",
            "13598529",
            "13374579",
            "11666071",
            "12504171",
            "12376927",
            "9831112",
        ],
        [5, 6, 2, 1, 6, 2, 2],
        strict=True,
    ):
        tree = build(raw / ("PMC" + pmc))
        rs = {r.get("id") for r in tree.iter("ref") if "27062" in norm(r)}
        assert sum(x.get("rid") in rs for x in tree.iter("xref")) == n
    edges = j("guscite")["results"]
    assert len(edges) == 12
    assert {
        (
            "PMID:" + r["ids"]["pmid"].split("/")[-1]
            if r["ids"].get("pmid")
            else r["doi"].split("doi.org/")[1].lower()
        )
        for r in edges
    } == {r["record"] for r in read("passages.csv")}
    dois = {
        r["doi"].removeprefix("https://doi.org/").lower() for r in edges if r["doi"]
    }
    assert {
        x["citingPaper"]["externalIds"]["DOI"].lower() for x in j("sem")["data"]
    } <= dois
    assert {
        s[4:] for r in j("oc") for s in r["citing"].split() if s.startswith("doi:")
    } <= dois
    assert set(j("link")["linksets"][0]["linksetdbs"][0]["links"]) <= {
        r["pmid"] for r in pmdata(raw / "pubcite")
    }
    x = (raw / "open3").read_text()
    has(
        x,
        "undifferentiated chondrosarcoma",
        "subcutaneous adipose",
        "9.0",
        "24.10",
        "intermuscular",
        "Focal necrosis",
        "CD34",
        "5%",
        "two-year",
        "6-84 months",
    )
    assert (
        x.count("<figure ") == 2
        and "<table " not in x
        and len(list(pmdata(raw / "xrefs"))) == 10
    )
    assert len(j("xopen")["results"]) == 2
    assert all(
        (raw / k).read_bytes().startswith(b"\xff\xd8")
        for k in ["xfig1", "xfig2", "v1", "v2", "v3", "v4", "v5"]
    )
    v = build(raw / "PMC9831112")
    assert (
        len(v.findall(".//fig")) == 5
        and len(v.findall(".//ref")) == 12
        and not v.findall(".//table-wrap")
        and not v.findall(".//supplementary-material")
    )
    has(
        norm(v.getroot()),
        "November 2019",
        "January 2020",
        "July 2020",
        "60 Gy/30 fractions",
        "60 Gy/3 fractions",
        "April 2021",
        "October 2021",
        "Seven months after",
        "outside the initial irradiation field",
        "within the irradiated area",
        "15 months",
        "38x51x46mm",
        "seven months",
        "doxorubicin",
        "CD34",
        "MIC2",
        "q22;q12",
        "75%",
        "6.054",
        "1.33-27.7",
        "0.020",
        "5.07",
        "1.3-20.1",
        "0.021",
    )
    assert len(j("vciting")["results"]) == 4
    assert j("vcd34")["genes"][0]["geneName"]["value"] == "CD34"
    assert j("vcd99")["genes"][0]["geneName"]["value"] == "CD99"
    assert "MIC2" in [r["value"] for r in j("vcd99")["genes"][0]["synonyms"]]
    refs = {
        x.findtext(".//PMID"): norm(x.find(".//Abstract"))
        for x in build(raw / "vrefs").iter("PubmedArticle")
    }
    has(refs["3967207"], "q22;q11")
    has(refs["8634690"], "q22;q12", "six of eight")
    has(refs["24746215"], "75%")
    has(norm(build(raw / "PMC4015728").find(".//abstract")), "16 (62%)")
    has(norm(build(raw / "PMC12376927").find(".//body")), "more than 80% of cases")
print(
    "Two whole reports, four partial reports and twelve citation paths checked. AI only."
)
