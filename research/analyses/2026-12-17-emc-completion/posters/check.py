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


from fractions import Fraction
from itertools import product
from math import prod

a, b = [{k: int(v) for k, v in r.items() if k != "group"} for r in read("table.csv")]
assert (a["n"], b["n"]) == (5, 13)
for r in [a, b]:
    assert (
        r["n"]
        == r["male"] + r["female"]
        == r["metastatic"] + r["nonmetastatic"]
        == sum(r[k] for k in ("prior0", "prior1", "prior2plus"))
    )
    assert round(100 * r["prior2plus"] / 11) == r["printed2plus_pct"]
    for field in ("age", "cycles", "months"):
        assert r["min_" + field] <= r["median_" + field] <= r["max_" + field]
    assert r["pfs_min"] <= r["pfs_median"] <= r["pfs_max"]
assert [round(100 * b[k] / b["n"], 1) for k in ("male", "female")] == [69.2, 30.8]
assert a["metastatic"] + b["metastatic"] == 16
assert a["prior2plus"] + b["prior2plus"] == 11
assert a["min_cycles"] == 5 and b["min_cycles"] == 1
assert round(sum(r["mean_age"] * r["n"] for r in (a, b)) / 18, 1) == 47.3
n = b["n"] - 2
surv = [
    prod((Fraction(n - i - 1, n - i) for i, t in enumerate(p) if t), start=Fraction(1))
    for p in product((0, 1), repeat=n)
]
assert min(s for s in surv if s > 0) == Fraction(1, 11)
assert b["pfs6_pct"] == round(100 / 13) == 8 and all(round(100 * s) != 8 for s in surv)
assert 10210 + 5170 == 15380 and round(517000 / 15380, 1) == 33.6
assert len(read("checks.csv")) == 26
if len(sys.argv) > 1:
    import pymupdf

    raw = Path(sys.argv[1])
    verify(raw)
    pdf = pymupdf.open(raw / "syedconf")

    def page(i):
        return " ".join(pdf[i - 1].get_text().split())

    for i, v in (
        (129, "NR4A3"),
        (162, "2325710"),
        (163, "2338727"),
        (164, "36 months"),
        (200, "0.02 (0.00"),
        (275, "1985"),
        (276, "1995"),
        (279, "EWSR1-N4A3"),
        (280, "8-26"),
    ):
        assert v in page(i), (i, v)
    assert len(pdf[163].get_images()) == 1
    im = pymupdf.Pixmap(pdf, pdf[163].get_images()[0][0])
    assert (im.width, im.height) == (767, 610)
    assert "Fourteen out of 18" in page(163)
    assert "EWSR1-N4A3" in norm(E.parse(raw / "series").find(".//body"))
    assert "Mean age was 53" in norm(E.parse(raw / "PMC4939148").find(".//body"))
    assert (
        json.loads((raw / "trial").read_text())["protocolSection"]["statusModule"][
            "studyFirstPostDateStruct"
        ]["date"]
        == "2014-02-19"
    )
    print("Source pages checked. Inspect the raster table independently.")
print("CTOS cohort, exclusion and denominator checks passed")
