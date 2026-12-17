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


d = read("discovery.csv")
rs = read("records.csv")
assert Counter(r["action"] for r in d) == {"new": 42, "linked": 27}
assert {r["record"] for r in rs} == {r["record"] for r in d if r["action"] == "new"}
assert sum(r["record"] == "10.1101/2025.08.22.25334220" for r in d) == 2
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    meta = {t["pmid"]: t for t in pmdata(raw / "allpm")}
    for file in {r["file"] for r in d}:
        lane, key = file.split("/")
        f = raw.parents[1] / lane / "raw" / key
        group = [r for r in d if r["file"] == file]
        if key == "notices2":
            assert {r["identifier"] for r in group} == {
                "PMID:" + r["pmid"] for r in pmdata(f)
            }
            continue
        if lane == "stains":
            assert group[0]["doi"].encode() in f.read_bytes().lower()
            continue
        if lane == "chondroid":
            assert all(r["identifier"][5:] in f.read_text() for r in group)
            continue
        j = json.loads(f.read_bytes())
        if lane == "imaging":
            assert (
                j["message"]["relation"]["is-preprint-of"][0]["id"]
                == "10.1002/ijc.70403"
            )
            assert j["message"]["DOI"] == group[0]["identifier"]
            continue
        rows = (
            j["citationList"]["citation"]
            if lane == "additions"
            else j["resultList"]["result"]
        )
        assert len(rows) == len(group) == j["hitCount"]
        for a, r in zip(rows, group, strict=True):
            if a["source"] == "MED":
                assert (
                    "PMID:" + a["id"] == r["identifier"]
                    and r["doi"] == meta[a["id"]]["doi"]
                )
            elif a["source"] == "PMC":
                assert a["id"] == r["identifier"] and a["title"] == r["title"]
            else:
                p = json.loads(
                    (raw / ("ppb" if a["id"] == "PPR1074020" else "ppr")).read_bytes()
                )["resultList"]["result"][0]
                assert a["id"] == p["id"] and p["doi"] == r["doi"]
print("Checked six citation lists, one molecular comparison query and linked sources")
