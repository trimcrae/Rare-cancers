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

rows = read("discovery.csv")
assert Counter(r["action"] for r in rows) == {"alias": 6, "new": 133, "linked": 13}
assert len(rows) == 152 and len({r["record"] for r in rows}) == 149
assert len(read("records.csv")) == 139
assert {r["record"] for r in read("records.csv")} == {
    r["record"] for r in rows if r["action"] != "linked"
}
if len(sys.argv) == 2:
    raw = Path(sys.argv[1]).resolve()
    verify(raw)
    for r in rows:
        k, key = r["file"].split("/")
        p = raw.parents[1] / k / "raw" / key
        assert p.exists()
        if k == "screen" or (k == "additions" and key.startswith("pm")):
            z = next(a for a in pmdata(p) if "PMID:" + a["pmid"] == r["identifier"])
            assert all(z[col] == r[col] for col in ("doi", "title", "year"))
        elif key == "ascooa":
            assert "3317" in p.read_text() and "9033" in p.read_text()
        elif k in ["geisflow", "additions"]:
            j = json.loads(p.read_text())["message"]
            assert j["DOI"].lower() == r["doi"] and j["title"][0] == r["title"]
        else:
            assert k in ("anemia", "wounds")
            b = p.read_text().lower()
            assert (
                r["identifier"].split(":")[-1].lower() in b or r["title"].lower() in b
            ), r["identifier"]
print("Checked 152 discovery paths")
