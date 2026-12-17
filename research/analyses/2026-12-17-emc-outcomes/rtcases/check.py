"""Verify the public case audit. Supply the source cache as an optional argument."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from statistics import mean

base = Path(__file__).resolve().parent


def rows(name):
    with (base / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


cs = rows("checks")
ms = rows("markers")
qs = rows("qiu")
ps = rows("passages")
cv = rows("coverage")
src = json.loads((base / "sources.json").read_text())
assert [r["id"] for r in cs] == [f"rtcases-{i:02}" for i in range(1, 45)]
assert all(all(r.values()) and r["root"].startswith("rtcases-") for r in cs)
assert len({(r["marker"], r["diagnosis"]) for r in ms}) == len(ms) == 108
assert len({r["marker"] for r in ms}) == 12
assert len({r["diagnosis"] for r in ms}) == 9
assert len({r["source"] for r in qs}) == 7
assert len({(r["original"], r["source"]) for r in ps}) == len(ps) == 19
assert all(r["source"] in src["identifiers"].values() for r in ps + qs)
for rec, ct in [
    ("PMID:41055792", 40),
    ("PMID:25838713", 2),
    ("10.1017/s1460396914000284", 2),
]:
    assert sum(r["report"] == rec.lower() for r in cs) == ct
    assert {r["area"] for r in cv if r["record"] == rec} == {
        "text",
        "figures",
        "tables",
        "results",
        "linked sources",
        "supplements",
    }
assert len(cv) == 32
assert 36 / 10 == 3.6 and round(30.8 / 11, 1) == 2.8
assert round(100 * 4 / 401, 2) == 1.0 and 4 / 401 < 0.01
assert 6 < 29 * 365.25 / 12 / 7 / (19 - 1) < 8
# Counting an explicit boost within one group does not determine the course calendar.
assert len([30, 12 + 18, 40, 30, 50, 35, 40, 45, 36]) == 9
assert 30 + 12 + 18 == 60
assert round(19 / 73 * 100) == 26
assert (round(4 / 26 * 100, 2), round(7 / 12 * 100, 2)) == (15.38, 58.33)
assert (round(50 / 62 * 100, 1), round(50 / 67 * 100, 1), round(16 / 26 * 100, 1)) == (
    80.6,
    74.6,
    61.5,
)
assert round(4 / 22 * 100) == 18 and round(100 / 26) == 4
sizes = [19, 4.5, 16.5, 7, 12, 12.2, 12]
assert round(mean(sizes), 2) == 11.89 and sum(v > 10 for v in sizes) == 5
assert round(13 / 16 * 100) == 81 and round(76 / 12, 1) == 6.3
assert round(373 / 439 * 100) == 85
print(
    "44 checks across three reports, 108 marker comparisons, 19 unique citation edges. Derived values verified."
)
if len(sys.argv) == 1:
    sys.exit()
from lxml import etree as et

cache = Path(sys.argv[1])


def b(k):
    return (cache / k).read_bytes()


def j(k):
    return json.loads(b(k))


def xml(k):
    return et.fromstring(b(k))


def h(k):
    return et.HTML(b(k).decode())


def text(e):
    return " ".join("".join(e.itertext()).split())


for k, it in src["items"].items():
    if it.get("sha256"):
        assert hashlib.sha256(b(k)).hexdigest() == it["sha256"], k
for k in ("rupdate", "gup", "qup"):
    assert j(k)["message"]["total-results"] == 0
r = xml("PMC12504171")
assert len(r.findall(".//ref")) == 142 and not r.findall(".//supplementary-material")
assert [len(i.findall("p")) for i in r.findall(".//body//sec")] == [
    1,
    7,
    2,
    4,
    1,
    4,
    5,
    5,
    5,
    2,
]
for k in ("gdx", "rjournal"):
    assert not h(k).xpath('//a[contains(@href,"MOESM")]')
sec = r.find('.//sec[@id="Sec7"]')
for t in sec.findall("p")[3:5]:
    u = text(t)
    assert all(
        f in u
        for f in (
            "120 mg/m2",
            "100 mg/m2 after two cycles",
            "30.8 Gy in 11",
            "19 courses",
            "29 months",
            "12 × 7 × 6",
            "26.4 Gy",
            "18 Gy boost",
            "65 Gy",
        )
    )
assert "buccal space (Gupta" in text(r.find('.//sec[@id="Sec2"]'))
pdf = subprocess.check_output(
    ["pdftotext", "-f", "12", "-l", "12", str(cache / "rpdf"), "-"]
).decode()
assert pdf.count("120 mg/m2") == pdf.count("after two cycles") == 2
g = h("gpm").xpath("//article")[0]
assert len(g.xpath(".//figure")) == 9 and len(g.xpath(".//li[.//cite]")) == 30
assert not g.xpath(".//table")
assert all(
    t in text(g)
    for t in (
        "diagnosis of EMCS with dedifferentiation",
        "differentiated from extraskeletal myxoid chondrosarcoma",
        "58.52 Gy",
        "9 months post-radiotherapy",
        "prominent nucleoli",
    )
)
u = text(h("hpm").xpath("//article")[0])
assert all(
    t in u
    for t in (
        "120 mg/body/course",
        "after two courses",
        "100 mg/body after three courses",
        "30.8 Gy equivalent",
        "19 courses",
        "29 months",
        "6 years after the original diagnosis",
        "Seven years after the start of treatment",
    )
)
for k in ["qart", "qpdf", "q1"]:
    assert "ten courses of hypofractionated radiotherapy" in text(h(k))
assert {t["DOI"].lower() for t in j("qc")["message"]["reference"]} == {
    t["DOI"].lower() for t in j("qlist")["message"]["items"]
}
for i, k in enumerate(("q", "h", "g", "r")):
    orig = [
        "10.1017/s1460396914000284",
        "10.1136/bcr-2022-250218",
        "PMID:25838713",
        "PMID:41055792",
    ][i]
    ss = {a["citingPaper"]["externalIds"]["DOI"].lower() for a in j(k + "ss")["data"]}
    oc = {a["citing"].split("doi:")[1].split()[0] for a in j(k + "oc")}
    for col, eligible in [("opencitations", oc), ("semantic", ss)]:
        assert {
            t["source"].split("doi.org/")[1]
            for t in ps
            if t["original"] == orig and t[col] == "1"
        } == eligible
for k, rid in [
    ("PMC13598529", "bib0001"),
    ("PMC12650801", "B22-curroncol-32-00615"),
    ("PMC13206013", "B9-genes-17-00514"),
    ("PMC13119339", "R17"),
]:
    paper = xml(k)
    assert paper.findall('.//body//xref[@rid="' + rid + '"]')
    assert not re.search(
        "120 mg|buccal|adductor magnus", text(paper.find(".//body")), re.IGNORECASE
    )
marks = r.findall(".//table-wrap")[1].findall(".//tr")
profiles = {}
for tr in marks[1:]:
    mk, *vv = [text(cell) for cell in tr]
    for c, v in zip(list(marks[0])[1:], vv, strict=True):
        profiles[mk, text(c)] = {"-": "minus", "+": "plus", "±": "variable"}[v]
assert profiles == {(m["marker"], m["diagnosis"]): m["sign"] for m in ms}
abstracts = {
    n.findtext(".//PMID"): text(n.find(".//Abstract"))
    for i in [0, 45, 90]
    for n in xml("refs" + str(i)).iter("PubmedArticle")
    if n.find(".//Abstract") is not None
}
assert "retrospective study" in abstracts["32612944"]
assert "16 months of therapy" in abstracts["7606973"]
assert "22 patients" in abstracts["31331701"]
assert "mesenchymal chondrosarcoma" in abstracts["25838713"]
assert "myxoid chondrosarcoma" in abstracts["20014564"]


def table(k, i):
    return [
        [text(cell) for cell in row]
        for row in xml(k).findall(".//table-wrap")[i - 1].findall(".//tr")
    ]


assert [float(m[3]) for m in table("PMC4015728", 1)[-10:-3]] == sizes
tab = table("PMC10746889", 2)
assert tab[0][-2:] == ["LR", "Survival"]
for marker, a1, a2 in [
    (">10 cm", "0.845", "0.039"),
    ("Tumor grades", "0.960", "0.017"),
    ("Ki-67", "0.658", "0.007"),
]:
    t = next(row for row in tab if marker in row[0])
    assert t[-2] == a1 and t[-1].startswith(a2)
assert "Table 3" in text(xml("PMC7308468").find(".//body"))
print(
    "Source hashes, case distinctions, units, repeated PDF and XML claims, tables, records and citation checks passed."
)
