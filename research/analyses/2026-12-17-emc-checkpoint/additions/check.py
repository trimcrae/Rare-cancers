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
    "new": 323,
    "linked": 92,
}
assert [t["record"] for t in discovery if t["action"] != "linked"] == [
    t["record"] for t in records
]
assert sum(not t["year"] for t in records) == 0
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
            or r["record"] == "DOI:10.9754/journal.wmc.2010.00553"
            and "mc00553" in texts[f]
            and "slimani" in texts[f]
            and json.loads((raw / "slim").read_bytes())["message"]["resource"][
                "primary"
            ]["URL"].endswith("/article_view/553")
        ), r
print("415 intake links, 323 additions and 92 links")


import datetime


def dates(raw):
    for key in ("date0",):
        for a in E.parse(raw / key).iter("PubmedArticle"):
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
                "record": "PMID:" + a.findtext(".//PMID"),
                "signal": date,
                "basis": kind,
                "file": key,
            }
    for key in ("cr0", "cr1", "cr2"):
        r = json.loads((raw / key).read_text())["message"]
        d = r["published"]["date-parts"][0]
        date = (
            datetime.date(*d).isoformat()
            if len(d) == 3
            else r["created"]["date-time"][:10]
        )
        yield {
            "record": "DOI:" + r["DOI"].lower(),
            "signal": date,
            "basis": "Published" if len(d) == 3 else "Provisional DOI creation",
            "file": key,
        }


ds = read("dates.csv")
assert {r["record"] for r in ds} == {
    r["record"] for r in discovery if r["year"] >= "2026" and r["action"] == "new"
}
assert len(ds) == 38 and all(t["signal"] <= "2026-12-15" for t in ds)
if len(sys.argv) > 1:
    verify(raw)
    assert list(dates(raw)) == ds
