"""Offline reconciliation. Optionally verify archived public sources against tables."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())


def rows(name):
    with (here / name).open() as f:
        return list(csv.reader(f))[1:]


c = rows("candidates.csv")
m = rows("patients.csv")
sets = [{r[0] for r in c if r[i] == "1"} for i in range(1, 5)]
assert [len(s) for s in sets] == [7, 9, 12, 14]
assert len(c) == len(set.union(*sets)) == 16
assert Counter(r[5] for r in c) == {
    "full": 9,
    "excerpt": 3,
    "metadata": 2,
    "abstract": 2,
}
assert Counter(r[-2] for r in m) == {"2": 2, "3": 1, "4": 1, "5": 1}
assert [r[0] for r in m if r[5] == "Interferon"] == ["5"]
assert [r[0] for r in m if r[6] == "Stable/6 y"] == ["2"]
mm = 11
assert int(m[1][4].split()[0]) * 10 / mm == 10
print(
    "16 candidates, 9 full citation contexts. 5 pulmonary rows, conditional factor 10 in row 2."
)
if len(sys.argv) == 1:
    raise SystemExit
import pymupdf
from lxml import etree, html

cache = Path(sys.argv[1])
for k, r in sources.items():
    if r.get("bytes", 0) > 0:
        assert hashlib.sha256((cache / k).read_bytes()).hexdigest() == r["sha256"], k


def data(k):
    return json.loads((cache / k).read_text())


def xml(k):
    return etree.parse(str(cache / k))


def txt(t):
    return " ".join("".join(t.itertext()).split())


def pdf(k):
    with pymupdf.open(stream=(cache / k).read_bytes(), filetype="pdf") as doc:
        return [" ".join(p.get_text().split()) for p in doc]


records = {
    a.findtext("./MedlineCitation/PMID"): a
    for k in ["ab", "pub", "pub2", "tabpub"]
    for a in xml(k).findall("./PubmedArticle")
}


def abstract(pm):
    return txt(records[pm].find(".//Abstract"))


assert "responded dramatically to 16 months of therapy" in abstract("7606973")
assert "Neoplasms, Unknown Primary" in records["7606973"].xpath(
    ".//DescriptorName/text()"
)
assert set(data("pm")["linksets"][0]["linksetdbs"][0]["links"]) == sets[0]
assert {i["id"] for i in data("ep")["citationList"]["citation"]} == sets[1]
doi = {
    a.findtext('./PubmedData/ArticleIdList/ArticleId[@IdType="doi"]'): p
    for p, a in records.items()
}
assert {
    next(
        i[5:]
        if i.startswith("pmid:")
        else {str(k).lower(): v for k, v in doi.items()}[i[4:].lower()]
        for i in r["citing"].split()
        if i.startswith(("pmid:", "doi:"))
    )
    for r in data("oc")
} == sets[2]
ss = {
    (
        e["citingPaper"]["externalIds"].get("PubMed")
        or "CorpusId:" + str(e["citingPaper"]["externalIds"]["CorpusId"])
    ): e
    for e in data("ss")["data"]
}
assert set(ss) == sets[3] and "12 months" in str(ss["22678528"]["contexts"])
for k, i in [("ogcr", 23), ("newcr", 14)]:
    assert (
        data(k)["message"]["reference"][i - 1]["DOI"].lower()
        == "10.1378/chest.108.1.281"
    )
j = html.parse(str(cache / "PMC5059262html"))
table = j.xpath('//section[@id="t1"]//table//tr')[1:]
assert [[txt(x) for x in row.xpath("td")] for row in table] == [r[:7] for r in m]
for row in m:
    assert f"https://pubmed.ncbi.nlm.nih.gov/{row[-1]}/" in j.xpath(
        f'//li[@id="r{row[-2]}"]//a/@href'
    )
assert "6 years after operation (3)" in txt(
    j.getroot()
) and "interferon alfa-2b" in txt(j.getroot())
assert f"{mm} mm in size" in abstract(
    "15782574"
) and "6-year postoperative" in abstract("15782574")
assert "45 days after diagnosis" in abstract("21496864")
assert "5.4" in pdf("fir")[0] and "67-year-old" in pdf("fir")[0]
assert "January 1990" in " ".join(pdf("fir"))
assert all(
    s in txt(xml("PMC7049877").find(".//table"))
    for s in ["69/M", "53/M", "35/M", "72 months", "67/M"]
)
d = xml("PMC2779719")
t = d.xpath('//tr[td="Interferon"]')[0]
assert [txt(x) for x in t.xpath("./td")] == ["", "Interferon", "1", "", ""]
assert "12 months after the completion of therapy" in txt(d.getroot())
assert "12 months after the completion of therapy" in txt(
    html.parse(str(cache / "PMC3029822html")).getroot()
)
for k, phrase in [
    ("PMC3534218", "response to interferon"),
    ("PMC4579798", "investigated in several studies"),
    ("PMC4492482", "partial response has been observed"),
    ("PMC12504171", "disease control maintained for 16 months"),
]:
    assert phrase in txt(xml(k).getroot())
assert "4. Rubinger" in pdf("jaz")[4] and "25. Rubinger" in pdf("pl")[6]
print("Archived sources, candidate lists, table, timing and case anchors verified.")
