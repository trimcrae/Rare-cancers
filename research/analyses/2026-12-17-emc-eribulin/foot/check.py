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


for mean, high, low, printed, target in [
    (54, 57.5, 47.3, 1.21, 0.189),
    (65.6, 87.2, 52.3, 1.66, 0.532),
]:
    assert round((high - low) / mean, 3) == target
    assert (high - low + 0.1) / (mean - 0.05) < printed - 0.005
    assert (high - 0.05) / (low + 0.05) < printed + 0.005 and (high + 0.05) / (
        low - 0.05
    ) > printed - 0.005
assert len(read("checks.csv")) == 10
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    t = build(raw / "7709054")
    assert len(t.findall(".//fig")) == 3 and not t.findall(".//table-wrap")
    txt = norm(t.getroot())
    for s in [
        "extraskeletal mucinous",
        "{Dmax-Dmin}/Dmean",
        "54.0, 57.5 and 47.3",
        "65.6, 87.2 and 52.3",
        "1.21, 0.71",
        "1.66, 4.44",
        "4 years",
        "2007; 37",
    ]:
        assert s in txt, s
    assert next(iter(pmdata(raw / "method")))["year"] == "1997"
    assert (
        "mesenchymal" in norm(build(raw / "5288621").find(".//article-title")).lower()
    )
    rows = [
        list(map(norm, r))
        for r in build(raw / "PMC10416357").iter("tr")
        if "Nakamura" in norm(r)
    ]
    assert len(rows) == 1 and rows[0][5:7] == ["healthy for another 4 years", "NS"]
    assert "extraskeletal myxoid chondrosarcoma" in (raw / "syn").read_text().lower()
    t = build(raw / "citer")
    ref = t.findall(".//ref")[32]
    assert "10.3348/jkrs.2007.56.6.585" in norm(ref)
    assert [
        norm(s.find("title"))
        for s in t.iter("sec")
        for x in s.findall("./p//xref")
        if x.get("rid") == ref.get("id")
    ] == ["Rhabdomyosarcoma"] * 3
    for k in ["updates", "pnotice", "bnotice"]:
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
print(
    "Tested both displayed dose formulas and the rounding alternative. Diagnosis remains unresolved."
)

from math import floor

assert [floor(100 * a / b) for a, b in [(57.5, 47.3), (87.2, 52.3)]] == [121, 166]
assert 87.15 / 52.34 > 1.665 > 87.151 / 52.349 and 1.205 < 57.46 / 47.34 < 1.215
