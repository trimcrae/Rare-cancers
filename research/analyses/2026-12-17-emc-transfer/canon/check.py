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


assert len(read("checks.csv")) == 8
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)

    def item(k):
        return json.loads((raw / k).read_text())

    a = item("work")
    s = " ".join(
        t
        for i, t in sorted(
            (p, t) for t, ps in a["abstract_inverted_index"].items() for p in ps
        )
    )
    for v in (
        "Extra skeletal Myxoid Chondrosarcoma",
        "atypical chondromyxoid",
        "remained to be unknown",
    ):
        assert v in s

    def authors(k):
        return [
            re.sub(r"[^a-z]", "", r["author"]["display_name"].lower())
            for r in item(k)["authorships"]
        ]

    assert authors("boulleoa") == authors("gavwork") and len(authors("gavwork")) == 7
    article = E.parse(raw / "PMC6855784")
    body = norm(article.find(".//body"))
    assert all(
        t in body
        for t in (
            "21-year-old",
            "EWSR1/ATF1",
            "EWRS1/ATF1",
            "pulmonary mesenchymal chondrosarcoma",
            "myxoid liposarcoma.6 7",
            "virtualacp.com",
        )
    )
    refs = list(pmdata(raw / "refs"))
    assert [r["pmid"] for r in refs[-2:]] == ["22925697", "1553915"]
    assert all(
        r["title"].lower().startswith("extraskeletal myxoid chondrosarcoma")
        for r in refs[-2:]
    )
    assert all(
        "extraskeletal myxoid chondrosarcoma" in norm(r).lower()
        for r in article.findall(".//ref-list/ref")[-2:]
    )
    notice = item("crt")["message"]
    r = notice["reference"][18]
    pm = next(pmdata(raw / "bmpm"))
    assert (
        "slides no longer available" in notice["title"][0]
        and len(notice["reference"]) == 36
    )
    assert (
        r["DOI"] == pm["doi"]
        and r["article-title"] == pm["title"].rstrip(".")
        and r["author"] == "Boulle"
    )
    assert item("bmcor")["message"]["total-results"] == 0
    assert any(
        t["doi"].endswith(notice["DOI"].lower())
        for t in item("co")["results"]
        if t.get("doi")
    )
print("Lung differential and access checks passed")
