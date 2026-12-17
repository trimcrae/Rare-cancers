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


from math import comb

rows = read("checks.csv")
assert len(rows) == 3 and {r["root"] for r in rows} == {"drilon-local-rt"}
p = [comb(27, k) * comb(46, 22 - k) / comb(73, 22) for k in range(23)]
assert round(sum(x for x in p if x <= p[9]), 4) == 0.7923 and 9 / 22 > 18 / 51
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)

    def full(k):
        return norm(build(raw / ("PMC" + str(k))).find("body"))

    dr = norm(build(raw / "PMC2779719").findall(".//table-wrap")[1])
    assert "Local35% (18)41% (9)37% (27)" in dr
    assert "63% vs." in full(7771031) and "33, 80%" in full(7771031)
    assert "better local control and OS" in full(8891938) and "alone.3,4,7" in full(
        8891938
    )
    assert (
        full(9044308).count("better local control compared to surgery alone [8-10]")
        == 2
    )
    assert "87 patients" in full(7563993) and "87 patients" in full(9131214)
    assert "41 vs. 35%, p = 0.79" in full(12398172)
    assert "recurrence developed in four" in norm(build(raw / "mc").find(".//Abstract"))
    assert "recurrence.2,3,7" in full(8891938)
    assert "survival benefit" in norm(build(raw / "primary").find(".//Abstract"))
    for name in ["notice1", "notice2"]:
        assert json.loads((raw / name).read_text())["message"]["total-results"] == 0
print(
    "Reproduced crude local recurrence comparison, with treatment selection unresolved."
)
