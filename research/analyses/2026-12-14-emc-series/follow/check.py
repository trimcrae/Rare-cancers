"""Replay the forward-citation search accounting and publication checks."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent


def load(name):
    with (root / name).open() as h:
        return list(csv.DictReader(h))


cand = load("candidates.csv")
fields = load("fields.csv")
src = json.loads((root / "sources.json").read_text())
assert len(cand) == 33 and len({r["key"] for r in cand if r["access"] == "full"}) == 22
assert all(r["key"] in src for r in cand)
assert len(fields) == 42
counts = Counter(r["sex"] for r in fields)
assert counts == {"male": 25, "female": 15, "UV": 2}
assert sum(36 <= int(r["age"]) <= 66 for r in fields if r["age"].isdigit()) == 19
assert sum(int(r["age"]) <= 17 for r in fields if r["age"].isdigit()) == 5
assert fields[0]["sex"] == fields[13]["sex"] == "male"
assert fields[0]["age"] == fields[13]["age"] == "56"
assert round(25 / 15, 1) == 1.7 and 24 / 16 == 1.5 and round(29 / 18, 1) == 1.6
assert round(200 / 42, 2) == 4.76
assert 24 + 8 + 4 + 2 == 38
assert [round(m / (2 - m), 1) for m in range(2)] == [0.0, 1.0]
print(
    "42 entries, 25:15 as printed, 24:16 if only index row changed. Shao head/neck n=2."
)
if len(sys.argv) == 1:
    raise SystemExit
import pymupdf
from lxml import etree, html

cache = Path(sys.argv[1])


def raw(k):
    b = (cache / k).read_bytes()
    assert hashlib.sha256(b).hexdigest() == src[k]["sha256"], k
    return b


def j(k):
    return json.loads(raw(k))


def page(k, n):
    with pymupdf.open(stream=raw(k), filetype="pdf") as doc:
        return " ".join(doc[n - 1].get_text().split())


def norm(t):
    return " ".join("".join(t.itertext()).split())


ss = j("ss")["data"]
assert [x["citingPaper"]["title"] for x in ss] == [r["title"] for r in cand[:31]]
assert len(ss) == 31
assert (
    j("oa")["cited_by_count"] == 27
    and j("cr")["message"]["is-referenced-by-count"] == 22
)


def links(k):
    return j(k)["linksets"][0]["linksetdbs"][0]["links"]


assert len(links("pub2")) == 17 and set(links("pub2")) <= {
    r["pubmed"] for r in cand[:31]
}
assert len(links("pmc")) == 14
for i in links("pmc"):
    d = etree.fromstring(raw("PMC" + i))
    assert any(
        "27402218" in norm(r) or "40 chinese cases" in norm(r).lower()
        for r in d.xpath("//ref")
    )
oc = j("oc")
assert len(oc) == 25
union = {i["doi"].lower() for i in cand}
for r in oc:
    assert any(
        (p.startswith("doi:") and p[4:].lower() in union) or p == "pmid:39086683"
        for p in r["citing"].split()
    )
for r in cand:
    raw(r["key"])
preview = html.fromstring(raw("preview"))
text = norm(preview.xpath('//*[@id="s0020"]')[0])
assert "25 males and 15 females" in text and "2 in the head and neck (5%)" in text
p = etree.fromstring(raw("pubx")).find(".//PubmedArticle")
assert p.findtext(".//PMID") == "27402218"
assert "5- and 7-year survival was 71% and 60%" in norm(p)
assert (
    "a study of head and neck cases reported a ratio of 1.7:1 (Shao et al. 2016)"
    in page("rpdf", 2)
)
assert "56‑year‑old female" in page("fpdf", 1)
assert "4.86% (n = 2 cases)" in page("fpdf", 2)
assert page("fpdf", 3).count("56/male Parotid gland Surgery 12 None/alive") == 2
d = etree.fromstring(raw("PMC6933961"))
tab = [[norm(t) for t in r] for r in d.xpath("//table-wrap//tr[td]")]
assert tab[0][-5:] == tab[13][-5:]
assert "27402218" in norm(d.xpath('//ref[@id="ref16"]')[0])
for row, vals in zip(fields, tab, strict=True):
    age, _, sex = vals[-5].partition("/")
    assert row["age"] == age and row["sex"] == (sex or "UV")
assert "60.4%(n = 29)" in page("lpdf", 3) and "37.5%(n = 18)" in page("lpdf", 3)
assert "82% to 91%, 65% to 78%, and 58% to 78%, respectively [3]" in page("f30", 2)
assert "Shao R" in page("f30", 3)
assert "82%, 65%, and 58%" in norm(etree.fromstring(raw("dil")))
print(
    "Search lists, 14 reference links, printed ratios, 42 table fields and survival extracts checked."
)
lung = page("f18", 2)
for term in (
    "after seven months",
    "bilateral lung field",
    "probably metastasis",
    "Gefitinib",
    "planned for external beam",
):
    assert term in lung, term
assert "eight months" in page("f18", 1)
for k in ["f18", "f28"]:
    t = page(k, 2)
    assert "cardiomegaly with bronchitis" in t and "measured 6.0x3.5x3.5 cm" in t
    assert "above knee amputation" in t and "63 year old female" in page(k, 1)
