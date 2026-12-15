"""Recover dates and test linkages without inferring trial identity."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZipFile

from lxml import etree as et

here = Path(__file__).resolve().parent
rows = list(csv.DictReader((here / "timeline.csv").open()))


def month(s):
    y, m = map(int, s.split("-"))
    return y * 12 + m


dates = [month(x["month"]) for x in rows]
assert dates == sorted(dates)
assert dates[-1] - dates[3] == 55 and dates[3] - dates[2] == 2
assert dates[4] - dates[3] == 24 and dates[5] - dates[4] == 2
assert month("2008-09") <= dates[3] <= month("2009-12") and dates[3] < month("2014-06")


def text(x):
    return " ".join(" ".join(x.itertext()).split())


if len(sys.argv) > 1:
    d = Path(sys.argv[1])
    for name, v in json.loads((here / "sources.json").read_text()).items():
        if "sha256" in v:
            assert hashlib.sha256((d / name).read_bytes()).hexdigest() == v["sha256"]

    def read(n):
        return json.loads((d / n).read_text())

    x = et.parse(d / "PMC5400622")
    patient = [text(r) for r in x.xpath("//tr") if "MO-1381" in text(r)]
    assert (
        len(patient) == 1
        and "Lung" in patient[0]
        and "Cyclophosphamide × 24 months with Rapamycin × 55 months" in patient[0]
    )
    with ZipFile(d / "oncotarget-08-21770-s002.docx") as z:
        nodes = et.fromstring(z.read("word/document.xml")).xpath(
            '//*[local-name()="p"]'
        )
    paras = ["".join(p.itertext()) for p in nodes]
    start = next(i for i, p in enumerate(paras) if "MO_1381: PATIENT HISTORY" in p)
    history = " ".join(paras[start : start + 12])
    for r in rows:
        assert r["source_fragment"] in history, r
    assert (
        "biopsy of the lung nodule with pathology revealing metastatic extraskeletal myxoid chondrosarcoma"
        in history
        and "Cytoxan was on hold" in history
        and "rapamycin was stopped" in history
    )
    synonyms = read("pubchem")["InformationList"]["Information"][0]["Synonym"]
    assert {"sirolimus", "rapamycin"} <= {s.lower() for s in synonyms}
    s = read("trial")
    p = s["protocolSection"]
    assert p["identificationModule"]["nctId"] == "NCT00743509"
    assert (
        p["designModule"]["enrollmentInfo"]["count"] == 49
        and "previously treated with chemotherapy"
        in p["eligibilityModule"]["eligibilityCriteria"]
    )
    a = s["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][0]
    assert (
        a["timeFrame"] == "6 months"
        and a["denoms"][0]["counts"][0]["value"] == "47"
        and a["classes"][0]["categories"][0]["measurements"][0]["value"] == "10"
    )
    assert (
        read("trial2")["protocolSection"]["statusModule"]["startDateStruct"]["date"]
        == "2014-06"
    )
    b = et.parse(d / "trialpuba").xpath('//PubmedArticle[.//PMID="22525224"]')[0]
    assert "from September 2008 to December 2009" in text(
        b
    ) and "two completed 12 cycles" in text(b)
    assert read("emcpub")["esearchresult"]["count"] == "0"
    assert read("updates")["message"]["total-results"] == 0
    print(
        "Verified treatment table, supplement, drug synonym, trial and search records"
    )
print(
    "Growth preceded start by 2 calendar months. Start to stop spans 55 calendar months."
)

# Conditional intersection of the two baseline EMC cases with outcome subsets.
assert [(max(0, 2 + n - 49), min(2, n)) for n in (41, 47)] == [(0, 2), (0, 2)]
if len(sys.argv) > 1:
    plasma = et.parse(d / "plasma")
    a = plasma.xpath("//table-wrap")[1]
    assert "57 (19–82)" in text(a) and "28/21" in text(a)
    assert "Extraskeletal myxoid chondrosarcoma 2 1" in text(a)
    assert "second sample was obtained from 41 patients" in text(plasma.getroot())
    r = s["resultsSection"]
    flow = r["participantFlowModule"]["periods"][0]["milestones"]
    assert {f["type"]: int(f["achievements"][0]["numSubjects"]) for f in flow} == {
        "STARTED": 49,
        "COMPLETED": 47,
        "NOT COMPLETED": 2,
    }
    base = r["baselineCharacteristicsModule"]["measures"]
    cats = {item["title"]: item["classes"][0]["categories"] for item in base}
    ages = cats["Age, Continuous"][0]["measurements"][0]
    assert [int(ages[k]) for k in ("value", "lowerLimit", "upperLimit")] == [57, 19, 82]
    assert {
        g["title"]: int(g["measurements"][0]["value"])
        for g in cats["Sex: Female, Male"]
    } == {"Female": 21, "Male": 28}
    assert r["adverseEventsModule"]["eventGroups"][0]["seriousNumAtRisk"] == 49
