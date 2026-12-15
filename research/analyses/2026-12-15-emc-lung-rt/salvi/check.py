"""Test author links and Kretzschmar follow-up sensitivity using saved extracts."""

import csv
import hashlib
import json
import sys
from itertools import product
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET
from zipfile import ZipFile

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Re-run without -O")


def data(file):
    return list(csv.reader((root / file).open()))[1:]


def text(node):
    return " ".join("".join(node.itertext()).split())


byline = data("byline.csv")
names = [{r[0]: r[i] for r in byline if r[i]} for i in range(1, 5)]
assert [len(x) for x in names] == [10, 20, 12, 9]
a, b, c, d = names
assert a.items() <= b.items()
assert {k for k, v in a.items() if k in c and c[k][0] == v[0]} == set(a) - {"Magi"}
assert {k for k, v in c.items() if d.get(k) == v} == {"Salvi", "Longhi", "Frezza"}
screen = data("screen.csv")
assert [sum(r[2] == q for r in screen) for q in ("cited", "author")] == [24, 7]

follow = data("followup.csv")
table = follow[:53]
assert [int(x[0]) for x in table] == list(range(1, 54))
assert len({x[2] for x in follow}) == 55
assert sum(x[4] != "N/A" for x in table) == 45
rad = [x for x in follow if "R" in x[3]]
assert len(rad) == 17 and sum(x[3] == "SR" for x in rad) == 4
assert [x[1] for x in rad if x[5]] == ["Song", "Mehta", "Gutkin"]
assert [x[4:] for x in rad if x[5]] == [["19", "45"], ["20", "25"], ["25.6", "62.8"]]
assert table[35][1:] == ["Frakulli", "55", "R", "49", ""]


def medians(fr, only=False):
    fixed = [
        float(v) if name != "Frakulli" else fr
        for _, name, _, arm, v, alt in rad
        if not alt and (not only or arm == "R")
    ]
    pairs = [list(map(float, x[4:])) for x in rad if x[5] and (not only or x[3] == "R")]
    return sorted({median([*fixed, *choice]) for choice in product(*pairs)})


assert medians(49) == [25.6, 27, 36] and medians(17) == [20, 25, 25.6, 27]
assert medians(49, True) == [25.6, 27] and medians(17, True) == [20, 25]
# A different, hypothetical convention can return 34.
assert median([float(x[4]) for x in rad if not x[5]] + [32, 62.8]) == 34
print("SBRT median possibilities in months", medians(49), medians(17))
if len(sys.argv) == 1:
    sys.exit()

raw = Path(sys.argv[1])
for key, record in json.loads((root / "sources.json").read_text()).items():
    if "sha256" in record:
        assert hashlib.sha256((raw / key).read_bytes()).hexdigest() == record["sha256"]


def xml(k):
    return ET.parse(raw / k).getroot()


def js(k):
    return json.loads((raw / k).read_text())


for k, author, date in [("salvi", a, 4), ("final", b, 9)]:
    m = js(k)["message"]
    selection = json.loads((root / "meetings.json").read_text())[k]
    assert selection == {key: m[key] for key in selection}
    assert {x["family"]: x["given"] for x in m["author"]} == author
    assert m["published"]["date-parts"][0][:2] == [2015, date]
    assert any(
        t["DOI"].lower() == m["DOI"].lower()
        for t in js("pubposter")["message"]["items"]
    )
for k in ["cited", "author"]:
    papers = xml(k).findall("PubmedArticle")
    assert [
        [
            p.findtext("MedlineCitation/PMID"),
            p.findtext('.//ArticleId[@IdType="pmc"]') or "",
            k,
            text(p.find(".//ArticleTitle")),
        ]
        for p in papers
    ] == [r for r in screen if r[2] == k]
assert set(js("elink")["linksets"][0]["linksetdbs"][0]["links"]) == {
    x[0] for x in screen if x[2] == "cited"
}
assert set(js("nmore")["esearchresult"]["idlist"]) == {
    x[0] for x in screen if x[2] == "author"
}
p = xml("pmf")
assert p.findtext(".//PMID") == "26408729"
assert {
    x.findtext("LastName"): x.findtext("ForeName") for x in p.findall(".//Author")
} == c
assert all(
    q in text(p)
    for q in [
        "October 2010 to July 2014",
        "Bellaria Hospital",
        "Rizzoli Orthopaedic Institute",
        "24 patients with 68 LM",
        "median follow-up after SBRT was 17 months",
        "85.9% and 66.4%",
    ]
)
assert "myxoid" not in text(p.find(".//Abstract")).lower()
l = xml("PMC11544818")
assert {
    x.findtext("surname"): x.findtext("given-names")
    for x in l.findall(".//contrib-group/contrib/name")
} == d
assert all(
    q in text(l)
    for q in [
        "Rizzoli Orthopedic Institute and Bellaria Hospital",
        "enrolled between 2010 and 2021",
        "Extra-skeletal Myxoid Chondrosarcoma5",
        "26408729",
    ]
)
for k in ["PMC7693687", "PMC10105948"]:
    (row,) = [r for r in xml(k).iter("tr") if "Frakulli" in text(r)]
    assert any(text(x) in ("17", "17 months") for x in row)
    assert "24" in text(row) and "68" in text(row)
with ZipFile(raw / "mmc5.docx") as z:
    doc = ET.fromstring(z.read("word/document.xml"))
rws = [[text(c) for c in r.findall("{*}tc")] for r in doc.findall(".//{*}tr")][2:-1]
for x, y in zip(table, rws, strict=True):
    assert x[1] in y[0]
    assert x[3] == ("S" if y[4] else "") + ("R" if y[5] else "")
    assert y[11] == (x[4] if not x[5] else "19 (LC) / 45 (OS)")
row = rws[35]
assert (
    row[5] == "24 / 68"
    and row[11] == "49"
    and "Chondrosarcoma" in row[3]
    and "Myxoid" not in row[3]
)
assert "85.9" in row[13] and "66.4" in row[19]
assert (
    "20 months (range: 3–43 months) for local control, and 25 months (range: 19–48 months) for overall survival"
    in text(xml("PMC3807836"))
)
assert all(
    q in text(xml("PMC9976442"))
    for q in [
        "from primary diagnosis was 62.8 months",
        "from the end of SBRT was 25.6 months",
    ]
)
assert all(
    q in text(xml("PMC12804006").find("body"))
    for q in [
        "13 on SBRT only",
        "Four publications reported on both surgery and SBRT",
        "SBRT: 34 months",
        "49 studies reporting",
    ]
)
print("Matched meeting records, article sources, review and all follow-up rows")
