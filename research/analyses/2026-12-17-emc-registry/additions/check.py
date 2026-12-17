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

rows = read("records.csv")
links = read("discovery.csv")
assert len(rows) == 73 and len({r["record"] for r in rows}) == 73
assert Counter(t["action"] for t in links) == {"new": 66, "linked": 4, "alias": 7}
assert {r["record"] for r in rows} == {
    r["record"] for r in links if r["action"] != "linked"
}
assert all(r["title"] and r["source"].startswith("https://") for r in rows)
with (here.parent / "screen/roster.csv").open() as f:
    reg = list(csv.DictReader(f))
assert [r["record"] for r in reg[233:]] == [
    r["record"] for r in links if r["action"] == "new"
]
if len(sys.argv) > 1:
    archive = Path(sys.argv[1]).resolve().parents[1]
    for r in links:
        lane, key = r["file"].split("/", 1)
        file = archive / lane / "raw" / key
        assert file.is_file(), r
        if key in ("pub", "legacy", "citemeta") and lane in ("edges", "eribulin"):
            assert any(
                r["record"] == "PMID:" + a["pmid"] and a["title"] == r["title"]
                for a in pmdata(file)
            )
    dates = {
        a.findtext(".//PMID"): (
            norm(a.find(".//ArticleDate")),
            norm(a.find(".//PubDate")),
        )
        for a in E.parse(archive / "screen/raw/more").findall("PubmedArticle")
    }
    assert {
        k: dates[k][0] or dates[k][1]
        for k in [r["pmid"] for r in rows if r["year"] == "2026"]
    } == {
        "41862709": "20260320",
        "41657738": "20260122",
        "42267444": "20260610",
        "42473191": "2026Jul",
        "42245773": "20260602",
        "42738327": "20260829",
    }
print(
    "66 new candidates with 7 additional aliases. Earlier and later versions kept distinct"
)
