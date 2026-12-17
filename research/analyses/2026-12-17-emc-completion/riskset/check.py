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


from fractions import Fraction as F
from itertools import product
from math import prod


def km(order, n=11):
    return prod(
        (F(n - i - 1, n - i) for i, t in enumerate(order) if t == "E"), start=F(1)
    )


rows = read("../../2026-12-16-emc-systematic/surgery/data.csv")
n = len(rows)
assert n == 11 and sum(r["surgery"] == "1" and int(r["months"]) < 6 for r in rows) == 2
assert sum(int(r["months"]) > 6 for r in rows) == 5
y = F(417 - 211, 417 - 20)
for risk in range(1, 12):
    for c in range(n - risk + 1):
        v = [km(t) for t in product("EC", repeat=n - risk) if t.count("C") == c]
        assert min(v) == F(risk, n - c) and max(v) == F(risk + c, n)
orders = {"".join(t): km(t) for t in product("EC", repeat=6)}
assert len(orders) == 64
assert min(v for k, v in orders.items() if k.count("C") >= 2) == F(5, 9)
assert {k.count("C") for k, v in orders.items() if abs(v - y) <= F(3, 100)} == {1}
assert {k: v for k, v in orders.items() if abs(v - y) <= F(1, 200)} == {
    "EEECEE": F(40, 77)
}
assert min(v / 5 for k, v in orders.items() if k.count("C") >= 2) == F(1, 9)
assert km("EEECEEC") == F(40, 77)
if len(sys.argv) > 1:
    import pymupdf

    raw = Path(sys.argv[1])
    verify(raw)
    doc = pymupdf.open(raw / "fig2.pdf")
    pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.Pixmap(doc, doc[0].get_images()[0][0]))
    assert (pix.width, pix.height) == (800, 559)
    for x in range(397, 478):
        assert [j for j in range(20, 418) if pix.pixel(x, j) == (51, 51, 153)] == [
            210,
            211,
            212,
        ]
    tree = E.parse(raw / "full.xml")
    assert [
        norm(t.findall("td")[-1])
        for t in tree.findall(".//table-wrap[@id='T2']//tr")
        if t.findall("td")
    ] == [r["months"] + ("*" if r["surgery"] == "1" else "") for r in rows]
    assert "censored at the time of surgery" in norm(tree.find(".//body"))
print("Enumerated every exit order and tested both risk-count conventions")
