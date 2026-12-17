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
    "linked": 184,
    "new": 419,
    "alias": 1,
}
assert [t["record"] for t in discovery if t["action"] != "linked"] == [
    t["record"] for t in records
]
assert sum(not t["year"] for t in records) == 0
assert all(t["year"] == "" or int(t["year"]) <= 2027 for t in records)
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
        if r["identifier"].startswith("FDA:NDA"):
            # FDA prints the application on the cover without the NDA type prefix.
            number = r["identifier"].removeprefix("FDA:NDA").lower()
            assert number in texts[f].split("\f", 1)[0]
            assert f"nda {number.split('orig')[0]}" in texts[f]
            continue
        assert (
            r["identifier"].split(":")[-1].lower() in texts[f]
            or r["doi"]
            and r["doi"].lower() in texts[f]
        ), r
print("604 intake links, 419 new, one alias and 184 matched")


import datetime


def dates(raw):
    for key in sorted(Path(raw.parents[1] / "screen/raw").glob("abs*")):
        for a in E.parse(key).iter("PubmedArticle"):
            ident = "PMID:" + a.findtext(".//PMID")
            if ident not in boundary:
                continue
            n = a.find(".//ArticleDate")
            if n is None:
                n = a.find('.//PubMedPubDate[@PubStatus="pubmed"]')
                kind = "PubMed posting"
            else:
                kind = "Electronic"
            date = datetime.date(
                *(int(n.findtext(s)) for s in ("Year", "Month", "Day"))
            ).isoformat()
            yield {
                "record": ident,
                "signal": date,
                "basis": kind,
                "file": "screen/" + key.name,
            }
    for v in sorted(
        json.loads((raw.parents[1] / "trialcut/raw/pre").read_bytes())["resultList"][
            "result"
        ],
        key=lambda x: x["id"],
    ):
        ident = "DOI:" + v["doi"].lower()
        if ident in boundary:
            yield {
                "record": ident,
                "signal": v["firstPublicationDate"],
                "basis": "Europe PMC preprint",
                "file": "trialcut/pre",
            }
    for v in json.loads((raw.parents[1] / "trialcut/raw/publicq").read_bytes())[
        "message"
    ]["items"]:
        k = "DOI:" + v["DOI"].lower()
        if k in boundary:
            yield {
                "record": k,
                "signal": datetime.date(*v["published"]["date-parts"][0]).isoformat(),
                "basis": "Crossref published",
                "file": "trialcut/publicq",
            }


boundary = {
    r["record"] for r in discovery if r["year"] >= "2026" and r["action"] == "new"
}

ds = read("dates.csv")
assert {r["record"] for r in ds} == boundary
assert len(ds) == 54 and all(t["signal"] <= "2026-12-15" for t in ds)
if len(sys.argv) > 1:
    verify(raw)
    assert list(dates(raw)) == ds
