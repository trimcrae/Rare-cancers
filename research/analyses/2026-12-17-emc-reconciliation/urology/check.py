"""Genitourinary and differential audit, with optional private source replay."""

import csv
import hashlib
import json
import statistics as st
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
s = json.loads((here / "sources.json").read_text())
files = s["items"]


def rows(file):
    with (here / (file + ".csv")).open(encoding="utf8") as fp:
        return list(csv.DictReader(fp))


checks = rows("checks")
coverage = rows("coverage")
links = rows("passages")
full = {
    "31915021": ("PMC6950797", 3, 2, 30),
    "32467817": ("PMC7250519", 1, 0, 7),
    "23372917": ("PMC3557567", 4, 0, 19),
    "25737787": ("PMC4337112", 4, 0, 20),
    "32664169": ("PMC7360213", 4, 1, 16),
    "36984455": ("PMC10051176", 3, 0, 23),
    "41036096": ("PMC12481103", 4, 0, 10),
}
assert [r["id"] for r in checks] == [f"urology-{i + 1:02}" for i in range(len(checks))]
for r in checks:
    assert all(r.values()) and r["status"] in {
        "conflict_as_printed",
        "conditional",
        "compatible",
        "unresolved",
    }
    assert r["report"] in s["identifiers"] or r["report"].startswith("pmid:")
for m, (key, n, t, b) in full.items():
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + m} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
    for f in [key, "list" + key, "pdf" + key]:
        assert len(files[f]["sha256"]) == 64
for r in links:
    assert r["index"] in files and r["state"] != "inspect" and r["notes"]
    if r["file"]:
        assert r["file"] in files
assert len({(r["seed"], r["citing"]) for r in links}) == len(links) == 91
# Tao Table 1, ordered cases. The image is transcribed, not machine-read.
age = [83, 71, 66, 75, 71, 84, 45, 66, 62, 64, 73, 78, 78, 56, 63, 78]
sex = "FMMMFMMMMMFMFMMF"
months = [24, 13, 0, 37, 73, 10, 0, 6, 21, 35, 25, 23, 15, 13, 0, 3]
outcome = "NDUNR DUNNN RNNRU N".replace(" ", "")
assert (round(st.mean(age), 1), round(st.stdev(age), 1)) == (69.6, 10.3)
assert (round(st.mean(age[3:]), 2), min(age[3:]), max(age[3:])) == (68.69, 45, 84)
assert sex.count("M") == 11 and sex[3:].count("M") == 9
assert [outcome.count(d) for d in "NRDU"] == [8, 3, 2, 3]
assert all((m == 0) == (d == "U") for m, d in zip(months, outcome, strict=True))
assert 5 + (16 - 13) == 8
assert [
    round(100 * a / b, 2) for a, b in [(2, 2), (2, 3), (3, 4), (0, 15), (15, 15)]
] == [100, 66.67, 75, 0, 100]
assert 72 + 38 + 1 == 111
assert [round(100 * k / 111, 1) for k in (38, 39)] == [34.2, 35.1]
assert round((224 / 112.09) / (100 / 200.17), 2) == 4
assert 18 + 6 == 24 and 9 + 12 == 21 and 12 + 14 == 26
assert 57 + 29 == 86 and round(8600 / 106, 1) == 81.1
assert 9 + 1 + 1 == 11 and 84 / 12 == 7 and 75 - 65 == 10
print(
    len(checks), "checks", len(coverage), "coverage rows", len(links), "citation links"
)
if len(sys.argv) == 1:
    sys.exit(0)
raw = Path(sys.argv[1])


def doc(k):
    return ET.parse(raw / k).getroot()


def txt(x):
    return " ".join("".join(x.itertext()).split())


def js(k):
    return json.loads((raw / k).read_text())


for key, d in files.items():
    if "sha256" in d:
        assert hashlib.sha256((raw / key).read_bytes()).hexdigest() == d["sha256"], key
for m, (key, n, t, b) in full.items():
    x = doc(key)
    assert m in [a.text for a in x.findall(".//article-id")]
    assert [len(x.findall(".//" + tag)) for tag in ["fig", "table-wrap", "ref"]] == [
        n,
        t,
        b,
    ]
    assert not x.findall(".//supplementary-material")
    for g in x.iter("graphic"):
        assert key + g.get("{http://www.w3.org/1999/xlink}href") in files
    assert {k.text.split(".")[-1] for k in doc("list" + key).findall(".//{*}Key")} <= {
        "pdf",
        "jpg",
        "json",
        "xml",
        "txt",
    }
    cross = js(("upd" if m == "25737787" else "cr") + m)["message"]
    assert not cross.get("update-to") and not cross.get("updated-by")
    assert cross["DOI"].lower() in {r["report"] for r in checks}
absmap = {
    a.findtext("./MedlineCitation/PMID"): a
    for k in ("pub0", "pub1", "ref0", "ref65", "qa", "ages", "gist")
    for a in doc(k).iter("PubmedArticle")
}
for m in full:
    assert not absmap[m].findall(".//CommentsCorrections")
for m, need in {
    "3697943": ["Seventy-two", "Thirty-eight", "one case"],
    "25733289": ["16-year-old"],
    "19535127": ["5 cases also positive for cytokeratin 20", "64 years", "95%"],
    "18580682": ["3 out of 4", "no major fusion"],
    "36754860": ["Four keratin-positive"],
    "12911733": ["Mean time to diagnosis was 6 months"],
    "15157219": ["urethroplasty", "chemotherapy"],
    "4035849": ["nine local recurrences", "two metastatic lung lesions"],
    "30325000": ["18 years", "5 months", "incomplete surgical resection"],
    "19309044": ["20 pulmonary nodules", "Two years"],
}.items():
    for phrase in need:
        assert phrase in txt(absmap[m]), (m, phrase)
for k, phrases in {
    "PMC6950797": ["65%", "completely negative for CK"],
    "PMC3335514": ["approximately 75% of cases"],
    "PMC7250519": ["painless left lower", "Prophylactic pegfilgrastim"],
    "PMC11104285": ["Left upper abdominal pain", "Neutropenic fever and sepsis"],
    "PMC4337112": ["median time of 6 months"],
    "PMC3475952": ["13 months following surgery"],
    "PMC7360213": ["all cases were reactive for CK20", "negative for CK20"],
    "PMC10051176": ["39%", "November 2022"],
    "PMC4388572": ["35.4%", "8.1%"],
    "PMC12481103": ["after 1973"],
    "PMC3557567": ["84 months", "usually do not stain for CK"],
}.items():
    for phrase in phrases:
        assert phrase in txt(doc(k)), (k, phrase)
tab = doc("PMC6950797").find(".//table-wrap")
marks = [txt(r.findall("td")[-1]) for r in tab.iter("tr") if r.findall("td")]
assert [marks.count(a) for a in ["+", "–", "10%"]] == [7, 15, 1]
assert 558675 in js("icite4035849")["data"][0]["references"]
for r in links:
    assert int(r["citing"]) in js(r["index"])["data"][0]["cited_by"]
assert js("bundle")["page"]["totalElements"] == 0
for v in ("18 ans", "5 mois", "CHAHDI"):
    assert v in (raw / "thesis").read_text()
assert "45-year-old" in (raw / "kr2").read_text()
print(
    "Archive verified. Figure interpretation, source attribution and case linkage require human review."
)
