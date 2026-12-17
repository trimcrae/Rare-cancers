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


r = read("records.csv")
d = read("discovery.csv")
assert len(r) == 43 and Counter(x["action"] for x in d) == {
    "alias": 4,
    "new": 39,
    "linked": 43,
}
assert {x["record"] for x in r} == {x["record"] for x in d if x["action"] != "linked"}
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    for file in {x["file"] for x in d}:
        k, name = file.split("/")
        if k == "sites":
            assert (
                norm(
                    E.parse(raw.parents[1] / k / "raw" / name).find(
                        './/article-id[@pub-id-type="pmid"]'
                    )
                )
                == "43095471"
            )
            continue
        j = json.loads((raw.parents[1] / k / "raw" / name).read_bytes())
        src = (
            j["citationList"]["citation"]
            if k == "additions"
            else j["resultList"]["result"]
        )
        ids = {x["id"] for x in src}
        expected = {x["identifier"][5:] for x in d if x["file"] == file}
        assert ids == expected and len(ids) == j["hitCount"], file
    meta = {x["pmid"]: x for x in pmdata(raw / "pool")}
    assert all(
        x["doi"] == meta[x["identifier"][5:]]["doi"]
        for x in d
        if x["file"].startswith(("series/", "additions/"))
    )
print("Reconciled 86 routes and 39 new records")
