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

added = read("records.csv")
log = read("discovery.csv")
assert len(added) == 155 and len({r["record"] for r in log}) == len(log) == 166
assert Counter(r["action"] for r in log) == {"new": 136, "alias": 19, "linked": 11}
assert {r["record"] for r in added} == {
    r["record"] for r in log if r["action"] != "linked"
}
assert all(r["title"] and r["source"].startswith("https://") for r in added)
assert [r["record"] for r in read("titles.csv")] == ["ASCO:2003:3317"]
if len(sys.argv) > 1:
    archive = Path(sys.argv[1]).resolve().parents[1]
    for r in log:
        folder, k = r["file"].split("/", 1)
        path = archive / folder / "raw" / k
        assert path.is_file(), r
        if folder in ("mixed", "screen", "canon") and k != "crt":
            assert any(
                "PMID:" + a["pmid"] == r["identifier"]
                and a["title"] == r["title"]
                and a["doi"] == r["doi"]
                for a in pmdata(path)
            )
        if k == "crt":
            assert json.loads(path.read_text())["message"]["DOI"].lower() == r["doi"]
print("Discovery records verified.")
