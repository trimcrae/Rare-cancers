"""Retain the distinction between assay rows, tumors, individuals and dates."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
src = json.loads((here / "sources.json").read_text())


def rows(name):
    with (here / name).open(encoding="utf8") as fp:
        return list(csv.DictReader(fp))


clinical = rows("followup.csv")
assays = rows("fusion.csv")


def grouped(key):
    identities = {}
    for r in assays:
        partner = r["transcript"].split("-")[0]
        assert identities.setdefault(r[key], partner) == partner
    return identities


assert [r["case"] for r in clinical] == list("123456789")
assert len(assays) == len(grouped("assay_row")) == 12
assert Counter(grouped("tumor").values()) == {"EWS": 5, "TAF2N": 4, "TCF12": 1}
people = grouped("case")
assert Counter(people.values()) == {"EWS": 5, "TAF2N": 3, "TCF12": 1}


def months(value, unit):
    return int(value) * (12 if unit.startswith("year") else 1)


def times(t):
    return [months(*v) for v in re.findall(r"(\d+) (years?|months?)", t)]


lung = {}
for r in clinical:
    case = r["case"]
    s = r["source_followup"]
    end = times(s)[-1]
    assert int(r["last_month"]) == end
    assert r["status"] in s.split(";")[-1]
    if "pulmonary" not in s.lower():
        assert not r["lung_month"] and not r["gap_if_same_clock"]
        continue
    detected = 0 if "at primary diagnosis" in s else times(s)[0]
    assert int(r["lung_month"]) == detected
    assert int(r["gap_if_same_clock"]) == end - detected
    lung[case] = (people[case], end - detected, r["status"])
assert lung == {
    "2": ("EWS", 60, "AWD"),
    "6": ("TAF2N", 36, "AWD"),
    "7": ("EWS", 24, "TRD"),
    "9": ("TAF2N", 66, "AWD"),
}
print(
    "12 rows, 10 tumors, nine people. Lung cases, conditional months and status", lung
)
assert 48 + 41 + 10 == 99 and 117 - 99 == 18 and 99 - 76 == 23
ids = set(src["es"]["pmids"]) | set(src["es2"]["pmids"])
assert ids == {row["pmid"] for row in rows("author_screen.csv")}
assert len(ids) == 45 and set(src["es"]["pmids"]) & set(src["es2"]["pmids"]) == {
    "10366145"
}


def verify(root):
    from lxml import html

    def get(k):
        b = (root / k).read_bytes()
        assert hashlib.sha256(b).hexdigest() == src[k]["sha256"], k
        return b

    def norm(t):
        return " ".join(t.split())

    art = html.fromstring(get("PMC1868116ht"))
    for k in ["t1", "t3"]:

        def table(d, key=k):
            return [
                [norm(x.text_content()) for x in row.xpath("./td|./th")]
                for row in d.xpath(f'//*[@id="{key}"]//tr')[1:]
            ]

        records = table(art)
        assert records == table(html.fromstring(get("sjh" + k)))
        if k == "t1":
            assert [(r[0], r[-1]) for r in records] == [
                (r["case"], r["source_followup"]) for r in clinical
            ]
        else:
            assert [(r[0], r[-2]) for r in records] == [
                (r["assay_row"], r["transcript"]) for r in assays
            ]
    body = norm(art.text_content())
    for term in [
        "five, three, and one patient",
        "Case 6 I and II represent two separate metastases from one patient",
        "TEC (also called NR4A3",
        "different parts of the same tumor",
        "cases 7 to 9",
    ]:
        assert term in body, term
    for f, key, old, new in [
        ("geneews", "alias_symbol", "EWS", "EWSR1"),
        ("genetaf", "prev_symbol", "TAF2N", "TAF15"),
    ]:
        d = ET.fromstring(get(f))
        assert d.findtext('.//str[@name="symbol"]') == new and old in [
            n.text for n in d.findall(f'.//arr[@name="{key}"]/str')
        ]
    abstracts = {
        r.findtext(".//PMID"): norm(" ".join(r.find(".//Abstract").itertext()))
        if r.find(".//Abstract") is not None
        else ""
        for r in ET.fromstring(get("pub")).findall("PubmedArticle")
    }
    assert set(abstracts) == ids
    for term in [
        "117 previously unreported cases",
        "available in 99 cases",
        "35 (46%) of 76 patients",
        "90%, 70%, and 60%",
    ]:
        assert term in abstracts["10366145"]
    assert "TAF2N-TEC (four cases)" in abstracts["12598313"]
    thesis = json.loads(get("gu2"))["_embedded"]["searchResult"]
    assert thesis["page"]["totalElements"] == 4
    record = next(
        o["_embedded"]["indexableObject"]
        for o in thesis["_embedded"]["objects"]
        if o["_embedded"]["indexableObject"]["uuid"]
        == "456c4055-c841-4d53-ab98-6be2f9bf68ba"
    )
    summary = record["metadata"]["dc.description.abstract"][0]["value"]
    assert (
        "extraskeletal myxoid chondrosarcoma (117 cases)" in summary
        and "90%, 70% and 60%" in summary
    )
    assert "Ökade möjligheter" in get("bundle1ORIGINALs0").decode("latin1")
    sec = norm("".join(ET.fromstring(get("PMC4274445xml")).itertext()))
    assert "median survival time was 18 years" in sec and "90%, 70%, and 60%" in sec
    print(
        "Both source table views, population counts, aliases, thesis and later summary verified."
    )


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
