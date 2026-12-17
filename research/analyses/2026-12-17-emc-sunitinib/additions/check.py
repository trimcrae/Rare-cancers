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


import subprocess
from urllib.parse import unquote

discovery = read("discovery.csv")
records = read("records.csv")
assert Counter(t["action"] for t in discovery) == {
    "new": 522,
    "alias": 13,
    "linked": 63,
}
assert [t["record"] for t in discovery if t["action"] != "linked"] == [
    t["record"] for t in records
]
assert sum(not t["year"] for t in records) == 3
assert all(t["year"] == "" or int(t["year"]) <= 2026 for t in records)
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    texts = {}
    for r in discovery:
        name, key = r["file"].split("/")
        f = raw.parents[1] / name / "raw" / key
        if f not in texts:
            q = json.loads((here.parent / name / "sources.json").read_text())["items"][
                key
            ]
            b = f.read_bytes()
            assert (
                q["url"].startswith("http")
                and hashlib.sha256(b).hexdigest() == q["sha256"]
            )
            t = (
                subprocess.check_output(["pdftotext", str(f), "-"]).decode()
                if b.startswith(b"%PDF")
                else b.decode(errors="replace")
            )
            texts[f] = unquote(t).lower().replace(chr(92) + "/", "/")
        assert (
            r["identifier"].split(":")[-1].lower() in texts[f]
            or r["doi"]
            and r["doi"].lower() in texts[f]
        ), r
print("598 intake links, 522 additions and 13 aliases")
