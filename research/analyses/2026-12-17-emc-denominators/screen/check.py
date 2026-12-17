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
assert len(r) == len(d) == 42 and len(v) == 84
assert {x["rank"] for x in d if len(set(x["material_pair"])) > 1} == {
    "13",
    "14",
    "16",
    "22",
}
assert {x["rank"] for x in d if len(set(x["code_pair"])) > 1} == {"19", "39"}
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
        for a in E.parse(raw / "fullpool").findall("PubmedArticle")
    }

    for x in r:
        t = x["title"]
        if x["record"].startswith("PMID:"):
            e = docs[x["record"][5:]]
            assert norm(e.find(".//ArticleTitle")).rstrip(".") == t.rstrip(".")
            a = norm(e.find(".//Abstract"))
        elif x["record"] == "10.5603/ocp.2018.0045":
            import subprocess

            pdf = raw.parents[1] / "stains" / "raw" / "pdf58"
            s = subprocess.check_output(
                ["pdftotext", "-layout", "-f", "1", "-l", "1", str(pdf), "-"]
            ).decode()
            a = " ".join(
                line[42:].strip()
                for line in s.split("ABSTRACT" + chr(10), 1)[1]
                .split("Key words:", 1)[0]
                .splitlines()
                if line[42:].strip()
            )
            assert t in s
        else:
            q = json.loads(
                (
                    raw.parents[1] / "additions" / "raw" / x["file"].split("/")[1]
                ).read_bytes()
            )["resultList"]["result"][0]
            assert q["doi"] == x["record"] and q["title"] == t
            a = q["abstractText"]
        assert (
            hashlib.sha256(f"{x['rank']}. {t}\n{a}\n".encode()).hexdigest()
            == x["digest"]
        )
print("Reconciled 42 new pairs")
