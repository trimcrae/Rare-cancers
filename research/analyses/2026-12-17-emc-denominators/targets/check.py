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
    "35745797",
    "35110418",
    "34944614",
    "34824604",
    "34572886",
    "32213540",
    "33322802",
    "29370992",
]
pmcs = [
    "9231369",
    "9187109",
    "8698536",
    "8580588",
    "8466224",
    "8292921",
    "7763753",
    "6126546",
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
assert len(checks) == 35 and len(coverage) == 106
assert {x["record"] for x in coverage} == {"PMID:" + x for x in ids}
for c, p in zip(pmcs, ids):
    r = book["identifiers"]["PMC" + c]
    assert p in r["pubmed_url"] and any(x["report"] == r["doi"] for x in checks)
    assert {x["area"] for x in coverage if x["record"] == "PMID:" + p} == {
        "text",
        "results",
        "tables",
        "figures",
        "supplements",
        "linked sources",
    }
assert all(
    all(x.values()) and x["outcome"] in ("Checked", "Unresolved", "Not applicable")
    for x in coverage
)
for i, x in enumerate(checks, 1):
    assert (
        x["id"] == f"targets-{i:02}"
        and all(x.values())
        and x["root"].startswith("targets-")
    )
    assert x["status"] in {
        "compatible",
        "conditional",
        "unresolved",
        "conflict_as_printed",
        "publicly_corrected",
    }


def pct(a, b):
    return round(100 * a / b, 1)


sub = [28, 14, 12, 8, 7, 6, 13]
assert sum(sub) == 88 and 124 - 3 - 2 - 1 - 23 == 95 and 40 + 52 == 92
assert 19 + 35 - 39 == 15 and pct(39, 95) == 41.1
assert (pct(7, 9), pct(6, 9), round(700 / 33), round(600 / 33)) == (77.8, 66.7, 21, 18)
assert 9 + 34 + 33 == 76 and 10 + 35 + 33 == 78 and 3 + 8 > 10
assert (6 + 3 + 1 + 5 + 33) == 48 and pct(48, 59) == 81.4
assert pct(4, 22) == 18.2 and pct(4, 26) == 15.4
assert 9 + 14 + 7 + 2 + 1 == 33 and 9 + 14 + 10 == 33
assert 289 + 106 + 18 == 290 + 105 + 18 == 414 - 1 and pct(69, 588) == 11.7
assert 8 + 5 * 2 + 4 == 22 and 17 + 18 + 16 == 60 - 8 - 1
assert 1 + 5 == 6 and 1 + 8 == 9 and pct(7, 23) == 30.4
assert 182 - 48 == 71 + 63 == 38 + 45 + 17 + 34
assert 5 + 16 + 1 + 13 == 35 and 9 + 5 + 7 + 3 == 24
assert 81 + 14 == 95 and 96 - 11 == 85 == 43 + 42
assert (pct(6, 38), pct(6, 41), pct(2, 42), pct(3, 42)) == (15.8, 14.6, 4.8, 7.1)


def check_sources(raw):
    verify(raw)

    def xml(c):
        return build(raw / ("PMC" + str(c)))

    def txt(c):
        return norm(xml(c).getroot())

    def table(c, j=0):
        return [
            [norm(e) for e in r]
            for r in xml(c).findall(".//table-wrap")[j].findall(".//tr")
        ]

    def js(k):
        return json.loads((raw / k).read_text())

    for i, (c, p) in enumerate(zip(pmcs, ids)):
        a = xml(c)
        assert a.findtext('.//article-id[@pub-id-type="pmid"]') == p
        assert js("cr" + p)["message"]["total-results"] == int(i == 5)
        for e in a.findall(".//graphic"):
            k = (
                str(i)
                + e.get("{http://www.w3.org/1999/xlink}href")
                + ("cdn" if i in (1, 5, 7) else "")
            )
            assert (raw / k).read_bytes()[:2] == b"\xff\xd8"
    for f in ["PMC9187109figshare", "PMC8292921figshare"]:
        for obj in js(f):
            for r in js(str(obj["id"]))["files"]:
                k = str(r["id"]) + r["name"]
                assert (raw / k).stat().st_size == r["size"]
                assert book["items"][k]["url"] == r["download_url"]

    def doc(k):
        with ZipFile(next(raw.glob(k + "*docx"))) as z:
            return E.fromstring(z.read("word/document.xml"))

    t = next(x for x in table(9231369) if x[0].startswith("Subtypes"))
    assert [int(x) for x in re.findall(r"(\d+) \(", t[-1])] == sub
    assert "54 DLT events were observed in 39" in txt(9231369)
    d = doc("39939546")
    rows = [
        [norm(e) for e in r.findall("{*}tc")]
        for r in d.findall(".//{*}tbl")[0].findall(".//{*}tr")
    ][1:]
    assert [sum(map(int, col)) for col in list(zip(*rows))[1:]] == [34, 33, 67]
    assert ["Extra-skeletal myxoid chondrosarcoma", "1", "1", "2"] in rows
    assert "Nausea7 (21%)" in norm(d)
    assert "6/10 (phase 1)" in txt(9187109)
    assert "8 (66.7%)" in str(table(9187109))

    def results(k):
        return js(k)["resultsSection"]

    def starts(k, j):
        return [
            int(x["numSubjects"])
            for x in results(k)["participantFlowModule"]["periods"][j]["milestones"][0][
                "achievements"
            ]
        ]

    def outcome(k, j):
        return results(k)["outcomeMeasuresModule"]["outcomeMeasures"][j]

    def observations(t):
        return [r["value"] for r in t["classes"][0]["categories"][0]["measurements"]]

    assert starts("01154452", 0) == [6, 4, 0, 0] and starts("01154452", 1) == [
        0,
        0,
        35,
        33,
    ]
    assert observations(outcome("01154452", 2)) == ["2", "2", "17", "16"]
    assert "1/4 emCS" in txt(8698536) and "CBR: 81%" in txt(8698536)
    assert "extraskeletal myxoid chondrosarcoma (n=1)" in txt(7674086)
    assert "2-year PFS – 40%" in txt(8580588)
    assert Counter(
        re.findall("PR|PD|SD|NA|NK", "".join(x[1] for x in table(8580588, 3)[1:]))
    ) == Counter(PR=9, SD=14, PD=7, NA=2, NK=1)
    m = next(
        x
        for x in build(raw / "metadata").findall("PubmedArticle")
        if x.findtext(".//PMID") == "31331701"
    )
    assert "22 patients" in norm(m) and "four (18%" in norm(m)
    r = table(8466224)
    j = next(i for i, x in enumerate(r) if "Mesenchymal tumor" in x)
    assert sum(int(x[-1]) for x in r[j + 1 : j + 25]) == 69
    assert any("Extraskeletal myxoid" in " ".join(x) and x[-1] == "2" for x in r)
    with ZipFile(next(raw.glob("4*.zip"))) as z:
        assert z.read(z.namelist()[0]).startswith(b"%PDF")
    assert "Ex, extraskeletal myxoid chondrosarcoma" in txt(8292921)
    ihc = table(8292921)
    j = next(i for i, x in enumerate(ihc) if "IHC): central" in x[0])
    scores = [
        [int(y.split()[0]) for y in x[1:4]]
        for x in ihc[j:]
        if x[0] in ("0", "1+", "2+", "3+")
    ]
    assert [sum(x) for x in zip(*scores)] == [16, 20, 18]
    assert (
        js("cr32213540")["message"]["items"][0]["DOI"].lower()
        == "10.1158/2159-8290.cd-20-0703"
    )
    assert "incorrectly" in js("oa")["abstract_inverted_index"]
    assert starts("02564900", 1)[-3:] == [18, 20, 22]
    assert observations(outcome("02564900", 0))[-1] == "30.4"
    assert "Other sarcomas eligible in cohort D" in txt(7763753)
    assert "134 of the 182" in txt(7763753)
    assert txt(6126546).lower().count("extraskeletal myxoid chondrosarcoma (1)") == 2
    assert starts("02500797", 0)[:2] == [43, 42] and observations(
        outcome("02500797", 0)
    )[:2] == ["2", "6"]


if len(sys.argv) > 1:
    check_sources(Path(sys.argv[1]))
print(len(checks), "checks,", len(coverage), "coverage rows,", len(ids), "reports")
