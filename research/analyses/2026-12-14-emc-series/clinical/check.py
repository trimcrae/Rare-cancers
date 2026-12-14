"""Bound possible overlap, check archived text and reproduce table and timeline counts."""

import csv
import hashlib
import json
import re
import sys
from decimal import Decimal
from pathlib import Path
from statistics import mean
from xml.etree import ElementTree as et
from zipfile import ZipFile

root = Path(__file__).resolve().parent


def rows(k):
    with (root / k).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def norm(s):
    return " ".join(s.split())


sources = json.loads((root / "sources.json").read_text())
ids = [set(sources[k]["pmids"]) for k in ("team", "zh", "author", "china")]
assert list(map(len, ids)) == [37, 15, 19, 54]
records = rows("scan.csv")
assert len(records) == len(set.union(*ids)) == 104 and set.union(*ids) == {
    r["pmid"] for r in records
}
assert sum(int(r["author_match_count"]) >= 2 for r in records) == 8
assert {r["pmid"] for r in records if r["regional_label"] == "1"} == {
    "24183859",
    "27402218",
    "31954383",
    "34873305",
    "40668466",
}
assert (
    sum(bool(r["pmc"]) for r in records) == 46
    and sum(int(r["archive"]) for r in records) == 39
)
print(
    "104 distinct records, 8 with at least two exact author names, 5 regional text matches."
)
data = rows("measurements.csv")
age = [int(r["age"]) for r in data]
longest = [max(float(r[k]) for k in ["axis1_cm", "axis2_cm"]) for r in data]
assert len(data) == 13 and (sum(age), min(age), max(age)) == (597, 28, 65)
assert (round(mean(age), 1), round(mean(longest), 1), min(longest), max(longest)) == (
    45.9,
    5.7,
    1.5,
    12,
)
assert {i for i, r in enumerate(longest, 1) if r > 8.9} == {12}
assert set(range(5, 20)).isdisjoint(range(2 * 12, 4 * 12 + 1))
events = rows("timeline.csv")
a, b, c, d = [Decimal(r["years"]) for r in events if r["site"] == "lung"]
assert [r["event"] for r in events if r["site"] == "lung"] == [
    "nodule removal",
    "stabilization",
    "slight progression",
    "stabilization",
]
assert (c - a, c - b, d - c) == tuple(map(Decimal, ("1.10", "0.85", "0.49")))
assert [r["site"] for r in events if r["years"] == "2.70"] == [
    "lung",
    "thigh",
    "lower abdomen",
]
print(
    "Zhang Table 1",
    mean(age),
    mean(longest),
    "Zou Figure 2 elapsed years",
    c - a,
    c - b,
    d - c,
)


def bound(n, x, y):
    return max(0, x + y - n), min(x, y)


assert bound(16, 15, 2) == (1, 2) and bound(14, 7, 2) == (0, 2)
if len(sys.argv) == 1:
    raise SystemExit
raw = Path(sys.argv[1])
for k, r in sources.items():
    if r.get("sha256"):
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k


def doc(k):
    return et.parse(raw / k)


def text(d):
    return norm("".join(d.itertext()))


for k in ("team", "zh", "author", "china"):
    assert (
        json.loads((raw / k).read_text())["esearchresult"]["idlist"]
        == sources[k]["pmids"]
    )
arts = {
    a.findtext(".//PMID"): a
    for k in ["pub0", "pub100"]
    for a in doc(k).findall(".//PubmedArticle")
}


def names(a):
    return {
        (x.findtext("ForeName") or "", x.findtext("LastName") or "")
        for x in a.findall(".//Author")
    }


def abstract(a):
    return " ".join(text(s) for s in a.findall(".//AbstractText"))


for r in records:
    a = arts[r["pmid"]]
    assert text(a.find("./MedlineCitation/Article/ArticleTitle")) == r["title"]
    assert len(names(a) & names(arts["27402218"])) == int(r["author_match_count"])
    aff = " ".join(p.text or "" for p in a.findall(".//Affiliation"))
    assert bool(
        re.search("Fudan|Zhenjiang|Jiangsu|Nanjing", aff, re.IGNORECASE)
        and "chondrosarcoma" in (r["title"] + abstract(a)).lower()
    ) == bool(int(r["regional_label"]))
for k, terms in {
    "27402218": ["Apart from an adolescent", "12 of 14", "71% and 60%"],
    "24183859": [
        "between 1994 and 2011",
        "one case of myxoid chondrosarcoma",
        "15 patients with conventional",
    ],
    "31954383": [
        "1994年1月至2018年5月",
        "15例鼻外入路切除术",
        "2例诊断为黏液软骨肉瘤",
        "疾病特异性生存率",
        "总体生存率",
    ],
    "41644428": ["13 cases", "15/16", "例13", "7/14", "2/14"],
}.items():
    for t in terms:
        assert t in abstract(arts[k]), (k, t)
x = doc("PMC6011095")
for tr, r in zip(x.findall(".//table-wrap//tr")[1:], data, strict=True):
    cells = [text(c) for c in tr.findall("td")]
    assert [cells[0], cells[1], *cells[5].split("x")] == list(r.values())
for k, phrases in {
    "PMC6011095": [
        "41.9 years",
        "within 5-19 months",
        "within 10-33 months",
        "within 2-4 years",
        "lung metastases",
        "approximately 70%",
    ],
    "PMC11285543": [
        "years with T = 1",
        "1.11 years",
        "1.36 years",
        "in all three tumor samples",
        "Shao et al., 2016",
    ],
}.items():
    body = text(doc(k).find(".//body"))
    for p in phrases:
        assert p in body, p
for k in ("tbl1", "tbl2", "tbl3"):
    with ZipFile(raw / k) as z:
        labels = text(et.fromstring(z.read("xl/sharedStrings.xml")))
        assert not re.search(
            "chemotherapy|treatment response|lung diameter", labels, re.IGNORECASE
        )
assert "Overall survival was 100% at 5 years and 88% at 10 years" in abstract(
    doc("comparator").find(".//PubmedArticle")
)
import pymupdf

with pymupdf.open(raw / "PMC6011095pdf") as pdf:
    for page, v in [(2, "41.9"), (3, "12x10"), (4, "5-19"), (4, "10-33"), (6, "2-4")]:
        assert v in norm(pdf[page - 1].get_text())
with pymupdf.open(raw / "PMC11285543pdf") as pdf:
    assert "FIGURE 2" in pdf[2].get_text() and "1.11" in pdf[9].get_text()
print(
    "Regional affiliation and exact author checks, article text, page labels, figure hash and supplemental workbooks verified."
)
