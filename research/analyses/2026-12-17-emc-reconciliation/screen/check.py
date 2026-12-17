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


v = read("votes.csv")
r = read("roster.csv")
d = read("decisions.csv")
assert len(v) == 838 and len(r) == len(d) == 419
assert sum(i["abstract"] == "yes" for i in r) == 391
for i, (a, b) in enumerate(zip(r, d, strict=True), 1):
    assert a["record"] == b["record"] and int(a["rank"]) == int(b["rank"]) == i
    q = [j for j in v if int(j["rank"]) == i]
    assert len(q) == len({j["reader"] for j in q} - {a["origin"]}) == 2
    assert all(t["code"] in "PSHLCUD" and t["material"] in "Y?N" for t in q)
    for c in ("code", "material"):
        assert "".join(t[c] for t in q) == b[c + "_pair"]
    assert b["route"] and b["rationale"]
assert sum(t["code_pair"][0] != t["code_pair"][1] for t in d) == 36
assert sum(t["material_pair"][0] != t["material_pair"][1] for t in d) == 42
if len(sys.argv) > 1:
    from lxml import etree as et

    raw = Path(sys.argv[1])
    meta = verify(raw)
    documents = {}
    h = hashlib.sha256()
    for a in r:
        record = a["record"]
        k, j = a["file"].split("/")
        f = raw.parents[1] / k / "raw" / j
        if f not in documents:
            data = f.read_bytes()
            assert (
                hashlib.sha256(data).hexdigest()
                == json.loads((here.parent / k / "sources.json").read_text())["items"][
                    j
                ]["sha256"]
            )
            documents[f] = et.fromstring(data) if record.startswith("PMID:") else data
        x = documents[f]
        abst = ""
        if record.startswith("PMID:"):
            ref = next(
                t
                for t in x.iter("PubmedArticle")
                if t.findtext(".//PMID") == record[5:]
            )
            abst = norm(ref.find(".//Abstract"))
        elif x.lstrip().startswith(b"{"):
            obj = json.loads(x)
            z = obj.get("message", obj)
            if "studies" in obj and len(obj["studies"]) == 1:
                z = obj["studies"][0]
            if isinstance(z, dict):
                if "protocolSection" in z:
                    abst = z["protocolSection"]["descriptionModule"].get(
                        "briefSummary", ""
                    )
                elif record.startswith("DOI:"):
                    u = next(
                        (
                            o
                            for o in z.get("items", z.get("results", [z]))
                            if (o.get("DOI") or o.get("doi") or "")
                            .lower()
                            .removeprefix("https://doi.org/")
                            == record[4:]
                        ),
                        {},
                    )
                    if u.get("abstract"):
                        abst = norm(et.HTML(u["abstract"]))
                    if u.get("abstract_inverted_index"):
                        abst = " ".join(
                            w
                            for _, w in sorted(
                                (i, w)
                                for w, ii in u["abstract_inverted_index"].items()
                                for i in ii
                            )
                        )
        if j == "dopre":
            t = next(
                t
                for t in obj["resultList"]["result"]
                if t.get("doi", "").lower() == record[4:]
            )
            abst = norm(et.HTML(t["abstractText"]))
        text = (a["rank"] + ". " + a["title"] + "\n" + abst + "\n").encode()
        assert hashlib.sha256(text).hexdigest() == a["digest"], a["rank"]
        h.update(text)
    assert h.hexdigest() == meta["reader_input_sha256"]
print("419 input records, 838 readings and 36 route disagreements")
