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


import re

rx = re.compile(r"extra[- ]?skeletal myxoid|\bEMCS?\b", re.IGNORECASE)


def scan(a):
    b = a.find(".//body")

    def match(r):
        s = E.tostring(r, encoding="unicode").lower()
        return (
            "19451429" in s
            or "10.1200/jco.2008.20.9890" in s
            or ("george" in s and "sunitinib" in s and "gastrointestinal" in s)
        )

    refs = [r.get("id", "") for r in a.iter("ref") if match(r)]
    uses = (
        [
            i
            for i, x in enumerate(b.iter("xref"), 1)
            if set(x.get("rid", "").split()).intersection(refs)
        ]
        if b is not None
        else []
    )
    return {
        "refs": " ".join(refs),
        "xref_positions": " ".join(map(str, uses)),
        "mentions": str(len(rx.findall(norm(b)))),
    }


s = read("discovery.csv")
assert Counter(r["index"] for r in s) == {"pm": 141, "ss": 314, "oc": 299}
assert len({r["record"] for r in s}) == 348
x = read("passages.csv")
assert len(x) == 125 and sum(r["state"] == "XML" for r in x) == 110
assert (
    sum(bool(r["refs"]) for r in x) == 107
    and sum(bool(r["xref_positions"]) for r in x) == 92
)
assert [r["file"] for r in x if r["mentions"] not in ("", "0")] == [
    r["file"] for r in read("queue.csv")
]
assert len(read("queue.csv")) == 12
assert {(r["index"], r["rank"], r["record"]) for r in read("relationships.csv")} == {
    (r["index"], r["rank"], r["record"])
    for r in s
    if r["linkage"].startswith(("Disc", "Check"))
}
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    pm = sorted(i.text for i in build(raw / "pm").findall(".//Link/Id"))
    oc = json.loads((raw / "oc").read_text())
    ss = json.loads((raw / "ss").read_text())["data"]
    for r in s:
        i = int(r["rank"]) - 1
        if r["index"] == "pm":
            assert pm[i] == r["pmid"]
        elif r["index"] == "oc":
            t = dict(s.split(":", 1) for s in oc[i]["citing"].split())
            assert (t.get("pmid", ""), t.get("doi", "").lower()) == (
                r["pmid"],
                r["doi"],
            )
        else:
            t = ss[i]["citingPaper"]["externalIds"]
            assert (
                t.get("PubMed", ""),
                (t.get("DOI") or "").lower(),
                "CorpusId:" + str(t.get("CorpusId", "")),
            ) == (r["pmid"], r["doi"], r["corpus"])
    for r in x:
        if r["state"] == "XML":
            assert scan(build(raw / r["file"])) == {
                k: r[k] for k in ("refs", "xref_positions", "mentions")
            }, r["file"]
    n = {v.findtext(".//PMID"): v for v in build(raw / "notice").iter("PubmedArticle")}
    for a, b, c in [
        ("36303190", "RetractionOf", "24341609"),
        ("29485136", "ErratumFor", "29066973"),
    ]:
        assert n[a].findtext('.//CommentsCorrections[@RefType="' + b + '"]/PMID') == c
    assert json.loads((raw / "oa2").read_text())["ids"]["pmid"].endswith("/28775967")
print(
    "754 sightings, 348 mapped keys, 125 body routes, 12 leads and 6 identifier exceptions"
)
