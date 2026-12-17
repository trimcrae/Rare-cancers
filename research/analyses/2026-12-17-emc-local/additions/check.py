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


def build(p):
    return E.parse(p)


rows = read("discovery.csv")
added = read("records.csv")
assert len(rows) == 198 and len(added) == 123
assert [r["record"] for r in rows if r["action"] == "new"] == [
    r["record"] for r in added
]
assert sum(r["action"] == "linked" for r in rows) == 75
assert len({r["record"] for r in added}) == 123
assert sum(not r["year"] for r in added) == 2
assert sum(r["year"] == "2026" for r in added) == 15
assert sum(r["doi"].startswith("10.7554/elife.98072") for r in added) == 5
for row in rows:
    name, key = row["file"].split("/")
    receipt = json.loads((here.parent / name / "sources.json").read_text())["items"][
        key
    ]
    assert receipt["sha256"] and receipt["url"].startswith("http")
    if len(sys.argv) > 1:
        f = Path(sys.argv[1]).parent.parent / name / "raw" / key
        assert hashlib.sha256(f.read_bytes()).hexdigest() == receipt["sha256"]
        payload = f.read_text().lower().replace(chr(92) + "/", "/")
        needle = row["identifier"].split(":")[-1].lower()
        assert needle in payload or (row["doi"] and row["doi"].lower() in payload), row[
            "file"
        ]
if len(sys.argv) > 1:
    base = Path(sys.argv[1]).parent.parent
    original = build(base / "screen/raw/abstracts")
    selected = {r["pmid"] for r in added if r["year"] == "2026" and r["pmid"]}
    dates = [
        norm(a.find(".//ArticleDate"))
        for a in original.iter("PubmedArticle")
        if a.findtext(".//PMID") in selected
    ]
    assert len(dates) == 9 and all(len(s) == 8 and s <= "20261215" for s in dates)
    for row in added:
        if row["year"] == "2026" and not row["pmid"]:
            file = next(t["file"] for t in rows if t["record"] == row["record"])
            assert (
                json.loads((base / file.replace("/", "/raw/")).read_text())[
                    "publication_date"
                ]
                <= "2026-12-15"
            )
    assert any(
        r.get("RefType") == "ErratumIn" and "108(2):176" in norm(r)
        for r in build(base / "record/raw/vrefs").iter("CommentsCorrections")
    )
print("123 records, 75 repeated or existing links, two undated leads")
