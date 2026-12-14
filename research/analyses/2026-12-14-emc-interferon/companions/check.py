"""Companion screen and hypothetical aggregate counts. Optional raw cache directory."""

import csv
import hashlib
import json
import sys
from fractions import Fraction
from math import comb
from pathlib import Path
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent
with (root / "screen.csv").open() as f:
    rows = list(csv.DictReader(f))
src = json.loads((root / "sources.json").read_text())
ids = {k: set(s["ids"]) for k, s in src.items() if "ids" in s}
assert [
    len(ids[k])
    for k in [
        "sTeam",
        "sPairs",
        "sAlt",
        "sNames",
        "sMix",
        "sCAfix",
        "sLocal",
        "ashteam",
    ]
] == [10, 3, 2, 41, 10, 25, 5, 2]
assert len(rows) == 86 and set.union(*ids.values()) == {r["pmid"] for r in rows}
for r in rows:
    assert set(r["queries"].split()) == {k for k, v in ids.items() if r["pmid"] in v}
assert ids["sPairs"] == {"7606973", "8114832", "8246030"}
assert ids["ashteam"] == {"41074947", "32910462"}


def fits(n, a, target):
    # Whole percentages with exact halves rounded up.
    return (2 * target - 1) * n <= 200 * a < (2 * target + 1) * n


distributions = [
    (n, a, b, n - a - b)
    for n in range(1, 45)
    for a in range(n + 1)
    for b in range(n + 1 - a)
    if all(fits(n, x, t) for x, t in zip((a, b, n - a - b), (18, 53, 29), strict=True))
]
assert distributions == [(17, 3, 9, 5), (34, 6, 18, 10), (38, 7, 20, 11)]
# Exact conditional two-sided Fisher calculation. Equal or less probable tables.
weights = [comb(7, j) * comb(31, 5 - j) for j in range(6)]
p = Fraction(sum(w for w in weights if w <= weights[3]), comb(38, 5))
assert round(float(p), 3) == 0.035
# Hypothetical groups: solid, mixed/sparse, unclassified. Columns:
# preoperative lung only, postoperative lung only, nodes only, nodes + preoperative lung.
for scenario in [
    [(0, 0, 3, 0), (0, 2, 0, 0), (2, 3, 0, 1)],
    [(0, 3, 0, 0), (0, 0, 2, 0), (2, 2, 1, 1)],
]:
    a, b, c, d = map(sum, zip(*scenario, strict=True))
    assert (a + d, b, c + d) == (3, 5, 4)
    assert [sum(z) for z in scenario] == [3, 2, 6]
assert [
    sum(1 for a in range(n + 1) if 185 * n <= 2000 * a < 187 * n) for n in range(1, 44)
] == [0] * 42 + [1]
print(
    "86 records. Enhancement fits",
    distributions,
    "example two-sided P",
    round(float(p), 7),
)
if len(sys.argv) < 2:
    raise SystemExit
cache = Path(sys.argv[1])


def obj(k):
    return json.loads((cache / k).read_bytes())


for k, s in src.items():
    if "sha256" in s:
        raw = (cache / k).read_bytes()
        assert (
            len(raw) == s["bytes"] and hashlib.sha256(raw).hexdigest() == s["sha256"]
        ), k
    if k in ids:
        j = obj(k)["esearchresult"]
        assert set(j["idlist"]) == ids[k] and int(j["count"]) == len(ids[k])
arts = {
    a.findtext("MedlineCitation/PMID"): a
    for k in ("e0", "e100")
    for a in ET.parse(cache / k).findall("PubmedArticle")
}


def norm(e):
    return " ".join("".join(e.itertext()).split())


def abstract(i):
    return norm(arts[i].find("MedlineCitation/Article/Abstract"))


def authors(i):
    return {
        (a.findtext("LastName"), a.findtext("Initials"))
        for a in arts[i].findall(".//Author")
    }


for r in rows:
    assert (
        norm(arts[r["pmid"]].find("MedlineCitation/Article/ArticleTitle")) == r["title"]
    )
case = "7606973"
assert "Neoplasms, Unknown Primary" in {
    e.text for e in arts[case].findall(".//DescriptorName")
}
assert "16 months of therapy" in abstract(case) and "of unknown cause" in abstract(case)
assert authors(case) & authors("8246030") == {("Rubinger", "M"), ("Plenderleith", "IH")}
assert {
    i
    for i in ids["sNames"]
    if arts[i].find(".//Abstract") is not None and "interferon" in abstract(i).lower()
} == {case}
for k in ("cr1", "cr2", "cr3", "crMorel"):
    r = obj(k)["message"]
    assert len(r["items"]) == r["total-results"]
    assert {
        v["DOI"]
        for v in r["items"]
        if any(
            a.get("family", "").lower()
            in ("rubinger", "worth", "lertzman", "plenderleith")
            for a in v.get("author", [])
        )
    } == {"10.1378/chest.108.1.281"}
assert [
    obj(k)["_embedded"]["searchResult"]["page"]["totalElements"]
    for k in ("uman", "uman2", "uman3", "uman4")
] == [4, 4, 0, 0]
ash, bas = "41074947", "32910462"
assert authors(ash) & authors(bas) == {
    ("Demicco", "EG"),
    ("Griffin", "AM"),
    ("Wunder", "JS"),
    ("Ferguson", "PC"),
}
for phrase in [
    "in 44 patients",
    "in 18%",
    "in 53%",
    "in 29%",
    "in four patients (9%)",
    "in three cases preoperatively, and five cases postoperatively",
    "14-128 months",
    "25 tumors",
    "six cases",
    "0.035",
]:
    assert phrase in abstract(ash), phrase
assert "extraskeletal myxoid chondrosarcoma (9.3%)" in abstract(bas)
assert "citation_doi=10.1002/cncr.33189" in (cache / "ash").read_text()
assert "without systemic intervention" in abstract("32963861")
trials = obj("ashtrials")["studies"]
assert len(trials) == 5
assert all(
    "myxoid chondrosarcoma"
    in d["protocolSection"]["eligibilityModule"]["eligibilityCriteria"].lower()
    for d in trials
)
assert obj("ashOA")["open_access"]["oa_status"] == "closed"
assert obj("basOA")["open_access"]["oa_url"] == src["basDirect"]["url"]
assert "403" in src["basDirect"]["error"]
assert any(
    r.get("key") == "5050_CR11" and r.get("DOI") == "10.1002/cncr.33189"
    for r in obj("ashCR")["message"]["reference"]
)
assert all("Document is current" in (cache / k).read_text() for k in ["basCM", "ashCM"])

assert obj("ashfig") == [] and obj("ashdata")["meta"]["total"] == 0
assert obj("ashcite")["hitCount"] == 0
print("Captured inputs, queries, titles, bylines and abstracts verified.")
