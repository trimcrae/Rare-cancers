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


rows = read("records.csv")
hits = read("discovery.csv")
assert Counter(r["action"] for r in hits) == {"new": 61, "alias": 6, "linked": 30}
assert len(rows) == 67 and len({r["record"] for r in rows}) == 67
assert [r["record"] for r in hits if r["action"] == "new"] == [
    r["record"] for r in read("../screen/roster.csv")
]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    book = verify(raw)
    for j, n in enumerate([10, 5, 0], 1):
        k = f"oa{j}"
        doc = json.loads((raw / k).read_text())
        assert doc["meta"]["count"] == len(doc["results"]) == n
        assert [x["title"] for x in doc["results"]] == [
            r["title"] for r in hits if r["file"] == "additions/" + k
        ]
    for j, n in enumerate([4, 1, 0, 0, 0], 1):
        k = f"cr{j}"
        doc = json.loads((raw / k).read_text())["message"]
        assert doc["total-results"] == len(doc["items"]) == n
        assert [x["DOI"].lower() for x in doc["items"]] == [
            r["doi"] for r in hits if r["file"] == "additions/" + k
        ]
    pair = [
        json.loads((raw / ("dup" + str(i))).read_text())["message"] for i in range(2)
    ]
    assert len({v["title"][0].lower() for v in pair}) == 1
    assert all(
        v["page"].startswith("577") and v["author"][0]["family"] == "Smith"
        for v in pair
    )
    assert {
        r["record"] for r in hits if r["doi"].endswith("00006123-198105000-00012")
    } == {"PMID:7266799"}
    for r in hits:
        section, key = r["file"].split("/")
        f = raw.parents[1] / section / "raw" / key
        m = json.loads((here.parent / section / "sources.json").read_text())["items"][
            key
        ]
        assert hashlib.sha256(f.read_bytes()).hexdigest() == m["sha256"], f
        if section in ("foot", "reuse", "additions") and key in (
            "links",
            "expm",
            "citepm",
            "citepub",
            "hist",
            "metaciter",
        ):
            assert (r["identifier"], r["title"]) in [
                ("PMID:" + x["pmid"], x["title"]) for x in pmdata(f)
            ]
print("61 new records and six alias links")
