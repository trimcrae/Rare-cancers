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
from datetime import datetime

rows = read("discovery.csv")
adds = read("records.csv")
assert len(rows) == 246 and len(adds) == 160
assert Counter(r["action"] for r in rows) == {"new": 160, "linked": 86}
assert [r["record"] for r in rows if r["action"] == "new"] == [
    r["record"] for r in adds
]
assert (
    len({r["record"] for r in adds}) == 160 and max(r["year"] for r in adds) == "2026"
)
assert sum(r["year"] == "2026" for r in adds) == 21
assert sum(r["record"].startswith("CITED:BJCR173:") for r in adds) == 2
assert {r["record"] for r in adds} == set(
    json.loads((here / "sources.json").read_text())["identifiers"]
)
public = {r["record"]: r["source"] for r in adds}
texts = {}
for row in rows:
    name, key = row["file"].split("/")
    receipt = json.loads((here.parent / name / "sources.json").read_text())["items"][
        key
    ]
    assert receipt["sha256"] and receipt["url"].startswith("http")
    if len(sys.argv) > 1:
        base = Path(sys.argv[1]).parent.parent
        f = base / name / "raw" / key
        if f not in texts:
            b = f.read_bytes()
            assert hashlib.sha256(b).hexdigest() == receipt["sha256"]
            s = (
                subprocess.check_output(["pdftotext", str(f), "-"]).decode()
                if b.startswith(b"%PDF")
                else b.decode()
            )
            texts[f] = s.lower().replace(chr(92) + "/", "/")
        s = texts[f]
        needle = row["identifier"].split(":")[-1].lower()
        if row["file"] == "reuse/brazil":
            assert {"ref10": "dornelas", "ref14": "world sarcoma network"}[needle] in s
        elif key == "jpnd":
            assert public[row["record"]].lower() in s
        else:
            assert needle in s or row["doi"] and row["doi"].lower() in s, (
                row["file"],
                needle,
            )
if len(sys.argv) > 1:
    src = {
        v.findtext(".//PMID"): v
        for v in build(base / "screen/raw/abstracts").iter("PubmedArticle")
    }
    for r in adds:
        if r["year"] != "2026":
            continue
        if r["pmid"]:
            el = src[r["pmid"]]
            d = norm(el.find(".//ArticleDate"))
            if not d:
                pub = el.find(".//PubDate")
                d = (
                    pub.findtext("Year")
                    + datetime.strptime(pub.findtext("Month"), "%b").strftime("%m")
                    + pub.findtext("Day", "28").zfill(2)
                )
            assert len(d) == 8 and d <= "20261215"
        else:
            key = next(r0["file"] for r0 in rows if r0["record"] == r["record"])
            x = json.loads((base / key.replace("/", "/raw/")).read_text())
            if "results" in x:
                assert (
                    next(
                        a["publication_date"]
                        for a in x["results"]
                        if (a.get("doi") or "").lower().endswith(r["doi"])
                    )
                    == "2026-05-28"
                )
            else:
                m = x["message"]
                assert next(
                    a["published"]["date-parts"][0]
                    for a in m.get("items", [m])
                    if a["DOI"].lower() == r["doi"]
                )[:2] <= [2026, 10]
    assert {
        norm(a.find("PMID"))
        for a in src["31081028"].iter("CommentsCorrections")
        if a.get("RefType") == "CommentIn"
    } == {"31046083", "31539019", "31584607"}
print("160 additional leads, 86 existing or repeated links")
