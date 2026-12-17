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


from collections import Counter


def build(p):
    return E.parse(p)


import re
from zipfile import ZipFile

ids = [
    "31827370",
    "32391141",
    "32910151",
    "27234989",
    "28882536",
    "32601077",
    "35255445",
    "36686827",
    "36905579",
    "37736255",
    "40909947",
]
pmcs = [
    "6881752",
    "7203838",
    "7489365",
    "4939148",
    "5622179",
    "7669707",
    "9058915",
    "9853527",
    "10166169",
    "10511123",
    "12404982",
]
checks = read("checks.csv")
coverage = read("coverage.csv")
book = json.loads((here / "sources.json").read_text())
assert list(checks[0]) == [
    "id",
    "report",
    "stream",
    "domain",
    "locator",
    "reported",
    "test",
    "status",
    "reader_guidance",
    "root",
]
assert list(coverage[0]) == ["record", "area", "locator", "assessment", "outcome"]
assert len(checks) == 27
for i, r in enumerate(checks, 1):
    assert (
        r["id"] == f"regimens-{i:02}"
        and all(r.values())
        and r["root"].startswith("regimens-")
    )
    assert r["status"] in {
        "compatible",
        "conditional",
        "unresolved",
        "conflict_as_printed",
    }
assert {r["record"] for r in coverage} == {"PMID:" + p for p in ids}
for c, p in zip(pmcs, ids):
    anchor = book["identifiers"]["PMC" + c]
    assert p in anchor["pubmed_url"] and any(
        r["report"] in (anchor["doi"], "pmid:" + p) for r in checks
    )
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + p} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert all(
    all(r.values()) and r["outcome"] in {"Checked", "Unresolved", "Not applicable"}
    for r in coverage
)


def pct(x, y):
    return round(100 * x / y, 1)


assert (pct(3, 6), pct(4, 6)) == (50, 66.7)
assert [round(100 * x / y, 2) for x, y in [(3, 11), (3, 7), (2, 11)]] == [
    27.27,
    42.86,
    18.18,
]
assert pct(2, 7) == 28.6 and pct(2, 11) == 18.2
assert 5 + 4 - 7 == 2
hist = [75, 19, 13, 10, 8, 6, 5, 5, 5, 4, 3, 3, 2, 2, 1, 1]
partial = [2, 2, 13, 5, 1, 1, 4, 5]
assert sum(hist) == 162 and 96 + 81 == 177
assert (
    sum(partial) == 33 and 2 + 34 + 79 + 58 == 173 and 2 + sum(partial) + 79 + 58 == 172
)
assert [pct(x, 172) for x in (3, 36, 82, 57, 7)] == [1.7, 20.9, 47.7, 33.1, 4.1]
assert pct(6, 54) == 11.1 and 55 - 1 == 54
assert 34 + 3 == 30 + 7 == 37 and max(0, 3 - 30) == 0 and min(3, 7) == 3
assert 16 + 52 == 68 and (pct(9, 52), pct(6, 52)) == (17.3, 11.5)
assert (pct(6, 20), pct(2 + 2 + 1 + 1 + 1, 20)) == (30, 35)
assert pct(4, 43) == 9.3 and 1 + 5 + 33 + 7 == 46


def check_sources(raw):
    verify(raw)

    def xml(c):
        return build(raw / ("PMC" + str(c)))

    def table(a, nr):
        return [
            [norm(e) for e in row]
            for row in a.findall(".//table-wrap")[nr - 1].findall(".//tr")
        ]

    def txt(c):
        return norm(xml(c).find(".//body"))

    for c, p in zip(pmcs, ids):
        a = xml(c)
        assert a.findtext('.//article-id[@pub-id-type="pmid"]') == p
        assert (
            json.loads((raw / ("cr" + p)).read_text())["message"]["total-results"] == 0
        )
        for e in a.findall(".//graphic") + a.findall(".//media"):
            key = ("g" if c == "5622179" else "") + e.get(
                "{http://www.w3.org/1999/xlink}href"
            )
            assert c in book["items"][key]["url"] and (raw / key).stat().st_size > 1000
    for e in build(raw / "metadata").findall(".//CommentsCorrections"):
        assert e.get("RefType") == "CommentIn"
    nd = xml(6881752)
    rows = table(nd, 2)[1:]
    assert len(rows) == 11 and sum("gemcitabine" in x[-2] for x in rows) == 10
    assert [x[-2:] for x in rows if "myxoid" in x[3]] == [
        ["NDLS plus cyclophosphamide", "PD"]
    ]
    assert Counter(x[-1] for x in rows if x[4] == "IV") == Counter(
        NE=1, SD=1, CR=1, PR=2, PD=2
    )
    assert "3 (18.18%) deaths" in txt(6881752)
    assert ["Weakness", "1 (9.1)", "", ""] in table(nd, 3)
    ola = table(xml(7203838), 1)
    assert [int(x[1].split()[0]) for x in ola[7:23]] == hist
    assert "myxoid chondrosarcoma" in ola[18][0]
    s = txt(7203838)
    assert (
        list(
            map(
                int,
                re.findall(
                    r"n = (\d+)",
                    s.split("had a partial response (adenosarcoma")[1].split(
                        "79 patients"
                    )[0],
                ),
            )
        )
        == partial
    )
    assert "36/172" in s and "Fifty-eight patients (33.7%)" in s
    assert [x[-1] for x in table(xml(7489365), 1) if "chondrosarcoma" in x[0]] == [
        "1 (3)",
        "3 (8)",
        "1 (3)",
    ]
    assert [x[-2] for x in table(xml(7489365), 2) if len(x) == 6 and x[-2] != "0"] == [
        "1",
        "1",
        "6",
    ]

    def outcome(key, i):
        t = json.loads((raw / key).read_text())["resultsSection"][
            "outcomeMeasuresModule"
        ]["outcomeMeasures"][i]
        return [x["value"] for x in t["denoms"][0]["counts"]], [
            x["value"] for x in t["classes"][0]["categories"][0]["measurements"]
        ]

    assert [outcome("02888665", i) for i in range(6)] == [
        (["3", "3"], ["0", "0"]),
        (["31"], ["13"]),
        (["5"], ["247"]),
        (["37"], ["8.1"]),
        (["37"], ["27.6"]),
        (["5"], ["152.2"]),
    ]
    assert [outcome("01755195", i) for i in range(2)] == [
        (["54"], ["11.1"]),
        (["54"], ["49.3"]),
    ]
    assert "5 with myxoid chondrosarcoma" in txt(4939148)
    assert "one extra-skeletal myxoid chondrosarcoma" in txt(5622179)
    assert "Extra-skeletal myxoid chondrosarcoma" in (raw / "eu").read_text()
    assert "ASPS, Angio, ECM, SS" in norm(xml(7669707).getroot())

    def supplement(k):
        with ZipFile(raw / f"mmc{k}.docx") as z:
            return [
                [norm(e) for e in tr.findall("{*}tc")]
                for tr in E.fromstring(z.read("word/document.xml")).findall(".//{*}tr")
            ]

    assert any(
        "Myxoid Chondrosarcoma" in r[0] and r[1:] == ["2 (0.9%)", "1 (3.8%)"]
        for r in supplement(4)
    )
    assert ["Other", "30 (81%)", "7 (19%)", ""] in supplement(10)
    assert "T-VEC + pembrolizumab" in txt(9853527)
    assert "PRs in AS, ESMC, SS, ASPS" in txt(10166169)
    assert "initially diagnosed as sclerosing epithelioid" in txt(10511123)
    assert "second NR4A3 FISH reaction was performed and was negative" in txt(6458862)
    assert "NCT01755195" in txt(
        12404982
    ) and "1 patient with extraskeletal myxoid" in txt(8776602)
    assert "extraskeletal myxoid chondrosarcoma (n=1)" in txt(7674086)
    assert "ECM in 4 (8%)" in json.loads((raw / "interim").read_text())["abstract"]
    assert "2 extraskeletal chondrosarcomas" in (raw / "5833654html").read_text()
    k = (raw / "6990941html").read_text()
    assert (
        "Other included chondrosarcoma, extraskeletal myxoid chondrosarcoma" in k
        and "Partial response was observed in 5 histologic subtypes" in k
    )


if len(sys.argv) > 1:
    check_sources(Path(sys.argv[1]))
print(len(checks), "checks,", len(coverage), "coverage rows,", len(ids), "reports")
