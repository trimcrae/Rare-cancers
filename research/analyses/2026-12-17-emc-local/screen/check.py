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


votes = read("votes.csv")
roster = read("roster.csv")
decisions = read("decisions.csv")
assert (
    len(roster) == 123
    and len(votes) == 246
    and sum(r["abstract"] == "yes" for r in roster) == 72
)
split = []
for i, (r, d) in enumerate(zip(roster, decisions, strict=True), 1):
    p = [v for v in votes if v["rank"] == str(i)]
    assert r["rank"] == d["rank"] == str(i) and d["record"] == r["record"]
    assert len(p) == len({x["reader"] for x in p}) == 2 and d["rationale"]
    assert all(x["code"] in set("PSHCLDU") and x["material"] in set("Y?N") for x in p)
    for k in ("code", "material"):
        assert d[k + "_pair"] == "".join(v[k] for v in p)
    if any(len(set(d[k + "_pair"])) > 1 for k in ("code", "material")):
        split.append(i)
assert split == [5, 14, 22, 23, 29, 46, 88, 93, 98, 104, 123]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    book = verify(raw)
    blocks = []
    meta = {
        k: {
            "PMID:" + a.findtext(".//PMID"): a
            for a in build(raw / k).iter("PubmedArticle")
        }
        for k in ["abstracts", "vscreen", "ascreen"]
    }
    for row in roster:
        part = row["file"]
        text = ""
        if part != "title":
            el = meta[part][row["record"]]
            text = norm(el.find(".//Abstract"))
            assert row["language"] == norm(el.find(".//Language"))
        assert bool(text) == (row["abstract"] == "yes")
        blocks.append(row["rank"] + ". " + row["title"] + "\n" + text + "\n")
    assert (
        hashlib.sha256("".join(blocks).encode()).hexdigest()
        == book["reader_input_sha256"]
    )
print("123 new paired AI screens, eleven nonidentical pairs")

origins = {
    r["record"]: r["file"].split("/")[0]
    for r in read("../additions/discovery.csv")
    if r["action"] == "new"
}
assert len(origins) == len(roster)
assert all(origins[roster[int(r["rank"]) - 1]["record"]] != r["reader"] for r in votes)
