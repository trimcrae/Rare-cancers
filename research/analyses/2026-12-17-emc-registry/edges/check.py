import csv
import hashlib
import json
import re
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


from io import BytesIO
from zipfile import ZipFile

assert len(read("checks.csv")) == 7
assert round(2800 / 31) == 90 and round(17600 / 187) == 94
assert 1 + 12 + 34 == 47 and 47 + 76 == 123
assert [
    round(100 * a / b, 1)
    for a, b in [(47, 123), (19, 65), (38, 104), (9, 19), (46, 65)]
] == [38.2, 29.2, 36.5, 47.4, 70.8]
assert 13 + 5 + 3 == 21 == 1 + 2 + 18
if len(sys.argv) > 1:
    import openpyxl
    import pymupdf

    raw = Path(sys.argv[1])
    verify(raw)
    assert (
        set(json.load((raw / "exact").open())["esearchresult"]["idlist"])
        == {r["pmid"] for r in pmdata(raw / "legacy")}
        and len(list(pmdata(raw / "legacy"))) == 10
    )
    pdf = " ".join(
        " ".join(
            p.get_text() for p in pymupdf.open(raw / "yoshpdf", filetype="pdf")
        ).split()
    )
    assert "28 (90%)" in pdf and "176 out of 187" in pdf
    t = norm(E.parse(raw / "PMC9750778").find(".//body"))
    assert all(
        x in t
        for x in (
            "extrasolar myxochondrosarcoma",
            "extracorporeal myxochondrosarcoma",
            "extraskeletal myxoid chondrosarcoma (EMC)",
            "94%",
        )
    )
    doc = E.parse(raw / "PMC6473235")
    assert "46.3%" in norm(doc.find(".//abstract"))

    def table(k):
        return [
            [norm(c) for c in row]
            for row in doc.findall(".//table-wrap")[k - 1].findall(".//tr")
        ]

    assert table(2)[4][1:] == ["47 (38.2%)", "19 (29.2%)", "38 (36.5%)", "9 (47.4%)"]
    assert table(2)[3][2] == "46 (70.1%)"
    assert ["Chondrosarcoma", "", "", "3", "5", "8"] in table(3)
    assert "13 patients had leiomyosarcomas" in norm(
        E.parse(raw / "PMC7328961").find(".//body")
    )
    assert "47 centrally confirmed ASPS" in norm(
        E.parse(raw / "PMC9145625").find(".//body")
    )
    with ZipFile(raw / "pm191") as z:
        assert len([x for x in z.namelist() if x.endswith(("xlsx", "docx"))]) == 3
        data = z.read(next(x for x in z.namelist() if x.endswith("3.xlsx")))
        rows = list(openpyxl.load_workbook(BytesIO(data), read_only=True).active.values)
        assert "alveolar soft part sarcoma" in rows[0][0] and "NR4A3" in rows[2][-1]
    assert "Choose your home organisation" in (raw / "calistex").read_text()
if len(sys.argv) > 2:
    root = here.parents[1] / "2026-12-16-emc-systematic/bodies"

    def data(f):
        return list(csv.DictReader((root / f).open()))

    sha = {r["key"]: r["sha256"] for r in data("sources.csv") if r["status"] == "200"}
    found = []
    count = 0
    from lxml import etree as et

    for r in data("locations.csv"):
        if r["access"] != "body":
            continue
        count += 1
        k = r["key"]
        v = (Path(sys.argv[2]) / k).read_bytes()
        assert hashlib.sha256(v).hexdigest() == sha[k]
        if re.search(b"(?i)myxo[ -]?chondrosarc", v) and re.search(
            r"(?i)myxo[ -]?chondrosarc", norm(et.fromstring(v).find(".//body"))
        ):
            found.append(k)
    assert count == 1625 and sorted(found) == [
        "PMC3055022",
        "PMC5708947",
        "PMC6886464",
        "PMC9750778",
    ]
print("Diagnostic terminology, treatment counts and context verified")
