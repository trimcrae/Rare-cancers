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


r = read("roster.csv")
v = read("votes.csv")
d = read("decisions.csv")
u = read("superseded.csv")
assert len(r) == len(d) == 39 and len(u) == 72 and len(v) == 78
assert all(x["material"] == "N" for x in u)
assert all(x["code"] == "D" for x in u[::2])
assert sum(x["code"] != y["code"] for x, y in zip(u[::2], u[1::2])) == 35
assert sum(x["material_pair"] == "??" for x in d) == 10
assert [x["rank"] for x in d if len(set(x["material_pair"])) > 1] == ["18"]
for i, (x, y) in enumerate(zip(r, d, strict=True)):
    pair = v[i * 2 : i * 2 + 2]
    assert [z["reader"] for z in pair] == ["astraA", "astraB"]
    assert x["rank"] == y["rank"] == str(i + 1) and x["record"] == y["record"]
    assert all(z["rank"] == x["rank"] for z in pair)
    assert all(
        "".join(z[k] for z in pair) == y[k + "_pair"] for k in ("code", "material")
    )
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    docs = {
        norm(a.find(".//PMID")): a
        for a in E.parse(raw / "abs2").findall("PubmedArticle")
    }
    for x in r:
        e = docs[x["record"][5:]]
        a = norm(e.find(".//Abstract"))
        t = x["title"]
        assert t.rstrip(".") == norm(e.find(".//ArticleTitle")).rstrip("."), t
        text = x["rank"] + ". " + t + chr(10) + a + chr(10)
        assert hashlib.sha256(text.encode()).hexdigest() == x["digest"]
print("Verified both screening passes with strong replacements")
