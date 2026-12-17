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

scope = read("scope.csv")
assert len(scope) == len({r["record"] for r in scope}) == 10
checks = Counter(
    r["record"]
    for s in ("systematic", "tables", "recurrence", "survival", "diagnosis", "safety")
    for r in read("../../2026-12-16-emc-" + s + "/evidence.csv")
)
assert all(
    int(r["checks_at_first_tracker"]) == checks[r["record"]] >= 10 for r in scope
)
assert all(r["reason"] and r["next_step"] for r in scope)
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    for r in scope:
        doc = E.parse(raw / r["pmcid"])
        assert r["record"] == "PMID:" + doc.findtext(
            ".//article-id[@pub-id-type='pmid']"
        )
        assert [
            len(doc.findall(".//" + tag))
            for tag in ("fig", "table-wrap", "supplementary-material", "ref")
        ] == [int(r[k]) for k in ("figures", "tables", "supplement_tags", "references")]
        body = norm(doc.find(".//body")).lower()
        if r["record"] == "PMID:40831041":
            assert "common type, grade ii" in body and "nr4a3" in body
        else:
            assert "myxoid chondrosarcoma" in body
print("Ten backlog scope records verified")
