"""Offline arithmetic and optional checks of original public records."""

import hashlib
import json
import sys
import zipfile
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from itertools import permutations
from pathlib import Path

BASE = Path(__file__).resolve().parent
KEYS = ["4", "5", "6", "7a", "7b", "7c", "7d", "7e", "8"]


def extract(folder):
    from lxml import etree, html

    def obj(key):
        return json.loads((folder / key).read_bytes())

    def text(el):
        return " ".join(" ".join(el.itertext()).split())

    def xml(key):
        return etree.parse(str(folder / key))

    def web(key):
        return html.parse(str(folder / key))

    citation = json.loads((BASE / "sources.json").read_text())["cr3"]["selected_record"]
    (record,) = [
        x for x in obj("cr3")["message"]["items"] if x["DOI"] == citation["DOI"]
    ]
    assert {k: record[k] for k in citation} == citation
    assert "203 eligible patients" in record["abstract"]
    assert (
        "ES (n=71), OS (n=43), RMS (n=28), SS (n=25), and others (n=25)"
        in record["abstract"]
    )
    trial = obj("reg")
    assert trial["protocolSection"]["identificationModule"]["nctId"] == "NCT00642941"
    assert any(
        x["facility"].startswith("University of Michigan")
        for x in trial["protocolSection"]["contactsLocationsModule"]["locations"]
        if "facility" in x
    )
    bio = obj("bio")
    assert bio["hasResults"] is False
    assert bio["protocolSection"]["designModule"]["enrollmentInfo"] == {
        "count": 8,
        "type": "ACTUAL",
    }
    assert (
        "SARC011/Roche NO21157"
        in bio["protocolSection"]["descriptionModule"]["detailedDescription"]
    )
    assert "chondrosarcoma" not in str(bio).lower()
    assert obj("ct")["totalCount"] == len(obj("ct")["studies"]) == 14
    names = {
        "4": "Osteosarcoma",
        "5": "Synovial Sarcoma",
        "6": "Rhabdomyosarcoma",
        "7a": "Alveolar Soft Part Sarcoma",
        "7b": "Desmoplastic Small Round Cell Tumors",
        "7c": "Extraskeletal Myxoid Chondrosarcoma",
        "7d": "Clear Cell Sarcoma",
        "7e": "Myxoid Liposarcoma",
        "8": "Diagnosis Not Specified",
    }

    def collect(groups, rows, field):
        mapping = {g["title"].rstrip("."): g["id"] for g in groups}
        vals = {x["groupId"]: x[field] for x in rows}
        return {k: vals[mapping[f"Cohort {k}: {names[k]}"]] for k in KEYS}

    res = trial["resultsSection"]
    flow = res["participantFlowModule"]
    (a,) = [x for x in flow["periods"][0]["milestones"] if x["type"] == "STARTED"]
    ns = collect(flow["groups"], a["achievements"], "numSubjects")
    (m,) = [
        m
        for m in res["outcomeMeasuresModule"]["outcomeMeasures"]
        if "Complete or Partial Response" in m["title"]
        and "Cohorts 2 to 8" in m["title"]
    ]
    assert "consecutive" in m["description"]
    assert ns == collect(m["groups"], m["denoms"][0]["counts"], "value")
    pct = collect(
        m["groups"], m["classes"][0]["categories"][0]["measurements"], "value"
    )
    (tr,) = [tr for tr in web("sum").xpath("//tr") if text(tr).startswith("Started ")]
    eu = text(tr.getparent().getparent())
    assert text(tr).split()[-9:] == list(ns.values())
    assert " ".join(f"Cohort {k}: {names[k]}" for k in KEYS) in eu
    paper = xml("PMC7009782")
    rows = [
        [text(c) for c in tr] for tr in paper.findall(".//table-wrap")[0].xpath(".//tr")
    ]
    labels = [
        "Osteosarcoma",
        "Synovial sarcoma",
        "Rhabdomyosarcoma",
        "Other",
        "ASPS",
        "CCS",
        "DSRCT",
        "EMC/MLS",
    ]
    tab = {k: int(v.split()[0]) for k, v in rows if k in labels}
    assert "EMC/MLS" in tab
    assert "Partial response 2 0 1 1 4 (2) Stable disease 10 4 6 22" in text(
        paper.findall(".//table-wrap")[1]
    )
    body = text(paper.find("body"))
    assert "1 patient with an alveolar soft part sarcoma" in body
    assert "32% of those with extraskeletal myxoid chondrosarcoma" in body
    with zipfile.ZipFile(folder / "oncotarget-08-21770-s002.docx") as doc:
        history = " ".join(
            "".join(
                etree.fromstring(doc.read("word/document.xml")).xpath(
                    "//*[local-name()='t']/text()"
                )
            ).split()
        )
    assert (
        "R1507" in history
        and "on 3/5/09. The patient was taken off the study on 11/25/09 due to enlargement of 1 nodule"
        in history
    )
    for key, phrase in [
        ("PMC3236654html", "115 eligible"),
        ("PMC5065114html", "SARC011"),
        ("PMC5548359html", "115 patients"),
    ]:
        article = text(web(key).getroot())
        assert phrase in article and "chondrosarcoma" not in article.lower()
    return {
        "US_and_EU_started": {k: int(v) for k, v in ns.items()},
        "US_WHO_confirmed_percent": pct,
        "PMC_Table1": tab,
        "PMC_Table2_and_text_PR": {
            "4": 2,
            "5": 0,
            "6": 1,
            "7a": 1,
            "7b": 0,
            "7c": 0,
            "7d": 0,
            "7e": 0,
        },
    }


def check(data):
    assert 203 - sum((71, 43, 28, 25, 25)) == 11
    ns = data["US_and_EU_started"]
    tab = data["PMC_Table1"]
    paper = data["PMC_Table2_and_text_PR"]
    reg = {}
    for k, n in ns.items():
        rate = Decimal(data["US_WHO_confirmed_percent"][k])
        (reg[k],) = [
            r
            for r in range(n + 1)
            if (Decimal(100 * r) / n).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            == rate
        ]
    assert sum(reg.values()) == sum(paper.values()) == 4
    assert [k for k in KEYS if k in paper and paper[k] != reg[k]] == [
        "4",
        "5",
        "6",
        "7a",
    ]
    assert reg["7c"] == 0 and ns["7c"] == 11
    assert sum(ns.values()) == 186 and sum(tab.values()) == 163
    assert tab["CCS"] > ns["7d"] and tab["Other"] > ns["8"]
    by_group = ["7a", "7d", "7b", "7c", "7e"]
    pools = set(
        permutations([tab[k] for k in ["Other", "ASPS", "CCS", "DSRCT", "EMC/MLS"]])
    )
    allowed = [
        p for p in pools if all(n <= ns[k] for n, k in zip(p, by_group, strict=True))
    ]
    assert len(pools) == 60 and allowed == [(22, 9, 12, 11, 12)]
    assert sum(allowed[0]) == 66 and sum(ns[k] for k in by_group) == 69
    assert not any(
        31.5 <= 100 * r / 11 < 32.5 or 31 < 100 * r / 11 <= 32 for r in range(12)
    )
    assert (date(2009, 11, 25) - date(2009, 3, 5)).days == 265
    print(
        "Conditional allocations",
        len(allowed),
        "of",
        len(pools),
        dict(zip(by_group, allowed[0], strict=True)),
    )
    print("Reported PR", paper, "registry implied CR/PR", reg)


if __name__ == "__main__":
    data = json.loads((BASE / "counts.json").read_text())
    if len(sys.argv) > 1:
        folder = Path(sys.argv[1])
        sources = json.loads((BASE / "sources.json").read_text())
        for key, r in sources.items():
            content = (folder / key).read_bytes()
            assert (
                len(content) == r["bytes"]
                and hashlib.sha256(content).hexdigest() == r["sha256"]
            ), key
        assert extract(folder) == data
        print("Public snapshots checked", len(sources))
    check(data)
