"""Verify the extraction independently of current network availability."""

import csv
import json
import re
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import mean, median

here = Path(__file__).resolve().parent


def read(n):
    with (here / (n + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def txt(el):
    return " ".join("".join(el.itertext()).split())


def table2(t):
    return [[txt(z) for z in r] for r in t.xpath('.//table-wrap[@id="Tab2"]//tbody/tr')]


def reduce(r):
    return {
        "row": r[0],
        "age": r[1],
        "sex": r[2],
        "bronchial": r[3],
        "cm": r[4],
        "s100": "focal+"
        if "S100 focal+" in r[6]
        else "-"
        if re.search("S-?100-", r[6])
        else "NR",
        "genetic": "fusion"
        if "EWSR1-CREB1 fusion" in r[7]
        else "other"
        if "rearrangement" in r[7]
        else r[7],
        "treatment": r[8],
        "outcome": "unreported"
        if r[9] == "NR"
        else "brain"
        if "brain" in r[9]
        else "lung"
        if "contralateral" in r[9]
        else "renal"
        if "renal" in r[9]
        else "NEOD",
        "months": "few"
        if "brain" in r[9]
        else "36"
        if "renal" in r[9]
        else "NR"
        if r[9] == "NR"
        else re.search("[0-9]+", r[9]).group(),
    }


checks = read("checks")
assert [r["id"] for r in checks] == [f"lungmass-{i:02}" for i in range(1, 35)]
assert all(len(r) == 10 and all(r.values()) for r in checks)
coverage = read("coverage")
assert {x["area"] for x in coverage if x["record"] == "PMID:32039736"} == {
    "results",
    "tables",
    "text",
    "linked sources",
    "supplements",
    "figures",
}
assert [int(r["number"]) for r in read("passages")] == list(range(1, 21))
assert len({r["record"] for r in read("forward")}) == 33
assert (2012 - 2009) * 12 + 6 - 10 == 32 and round(54 / 2.67, 1) == 20.2
rows = read("rows")
assert [int(r["row"].split("(")[0]) for r in rows] == list(range(1, 27))


def counts(k):
    return Counter(r[k] for r in rows)


assert counts("sex") == {"F": 17, "M": 9}
ages = [int(r["age"]) for r in rows]
assert (min(ages), round(mean(ages), 2), max(ages)) == (21, 43.15, 80)
sizes = [float(r["cm"]) for r in rows if r["cm"] != "NR"]
assert (len(sizes), round(sum(sizes), 1), round(mean(sizes), 2), median(sizes)) == (
    21,
    109.9,
    5.23,
    4,
)
assert counts("bronchial") == {"EBC+": 17, "EBC-": 3, "PA/EBC-": 1, "NR": 5}
assert counts("genetic") == {"fusion": 18, "other": 1, "Negative": 5, "ND": 2}
assert counts("s100") == {"-": 24, "focal+": 1, "NR": 1}
assert rows[4]["s100"] == "focal+" and rows[4]["genetic"] == "Negative"
assert Counter(r["s100"] for r in rows if r["genetic"] == "fusion") == {
    "-": 17,
    "NR": 1,
}
assert counts("outcome") == {
    "NEOD": 16,
    "unreported": 7,
    "lung": 1,
    "renal": 1,
    "brain": 1,
}
assert [
    (rows[i]["treatment"], rows[i]["outcome"], rows[i]["months"]) for i in (21, 24)
] == [("Surgery", "NEOD", "36"), ("Surgery", "NEOD", "23")]
assert (
    sum(r["outcome"] == "NEOD" for i, r in enumerate(rows, 1) if i not in (22, 25))
    == 14
)
sources = json.loads((here / "sources.json").read_text())["items"]
if len(sys.argv) > 1:
    import pymupdf
    from lxml import etree

    raw = Path(sys.argv[1])
    for k, v in sources.items():
        if v.get("sha256"):
            assert sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k

    def xml(k):
        return etree.parse(raw / k)

    def js(k):
        return json.loads((raw / k).read_bytes())

    c = xml("PMC7008573")
    assert rows == [reduce(r) for r in table2(c)]
    assert [x["source"] for x in read("passages")] == [
        "https://pubmed.ncbi.nlm.nih.gov/"
        + r.findtext('.//pub-id[@pub-id-type="pmid"]')
        + "/"
        for r in c.findall(".//ref")
    ]
    assert [x["url"] for x in read("forward")][:-1] == [
        x["doi"] or x["id"] for x in js("oaciteC")["results"]
    ]
    assert "persistence of disease 36 months" in txt(
        xml("meta").xpath('.//PubmedArticle[.//PMID="28449608"]//Abstract')[0]
    )
    with pymupdf.open(raw / "plPDF", filetype="pdf") as pdf:
        assert "alive with disease under palliative treatment" in " ".join(
            pdf[1].get_text().split()
        )
    a = txt(xml("PMC4015728").getroot())
    assert (
        "8 of 14" in a and "Five cases showed focal" in a and "positive diffusely" in a
    )
    f = xml("PMC3371325")
    for n, k, sign in [(3, 5, "−"), (4, 2, "+")]:
        table = f.xpath(f'.//table-wrap[@id="Tab{n}"]//tr')
        assert [txt(r[k]) for r in table if txt(r[0]) in ("13", "15")] == [sign, sign]
    m = xml("meta")

    def abstract(pm):
        return txt(m.xpath(f'.//PubmedArticle[.//PMID="{pm}"]//Abstract')[0])

    assert "Of 9 tumors, 7" in abstract("21997693") and "7 of 10" in abstract(
        "21997693"
    )
    assert "7 months after resection" in abstract("25134518")
    assert mean(ages[2:12]) == 45

    def outcome(doc, n, c):
        return [txt(r[c]) for r in xml(doc).xpath(".//tr") if txt(r[0]) == n]

    assert outcome("PMC10904531", "39", -2)[-1] == "NED/3"
    assert outcome("PMC12711458", "24", -1) == ["NED/3"]
    assert "Alive with disesase (36)" in outcome("PMC11999799", "1911)", -1)[0]
    assert outcome("PMC11999799", "2213)", -1) == ["Alive with disease (23)"]
    assert "EMC was ruled out" in txt(xml("PMC11999799").getroot())
    assert "chondrosarcoma" not in txt(xml("PMC4426778").find(".//body")).lower()
    for k in ["corC", "corI", "updates22925697"]:
        assert js(k)["message"]["total-results"] == 0
    assert js("ctag")["resultList"]["result"][0]["hasSuppl"] == "N"
    hits = js("cdxredirect")[1:]
    assert [h[2] for h in hits] == ["302", "302"]
    for h, end in zip(hits, ["error404.html", "start.html"], strict=True):
        assert sources["location" + h[0] + "id_"]["location"].endswith(end)
    print("Source replay passed")
print("34 checks, 26 printed rows, 20 references, 33 leads verified")
