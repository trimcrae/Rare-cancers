"""Reconcile reported study entries without imputing individual overlap."""

import csv
import hashlib
import html
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())


def counts():
    with (here / "groups.csv").open() as f:
        rows = list(csv.DictReader(f))
    n = {r["group"]: int(r["reported_entries"]) for r in rows}
    assert list(n) == [
        "dose_finding",
        "soft_tissue",
        "bone",
        "DDCS",
        "CCS",
        "EMC",
        "UPS",
        "LMS",
    ]
    assert list(n.values()) == [16, 52, 40, 24, 26, 24, 16, 24]
    initial = sum(
        int(r["reported_entries"]) for r in rows if r["source_section"] == "initial"
    )
    assert initial == 108
    overall = sum(n.values())
    assert (overall, overall - initial, 197 - initial, overall - 197) == (
        222,
        114,
        89,
        25,
    )
    assert overall - n["EMC"] == 198
    assert overall - n["LMS"] - n["UPS"] == 182
    assert overall - n["LMS"] + 20 == 218
    assert overall - n["dose_finding"] == 206
    assert overall - n["dose_finding"] - 3 == 203
    assert overall - n["dose_finding"] - 3 - n["LMS"] + 20 == 199
    assert [int(r["alternative"]) for r in rows] == [0, 49, 40, 23, 23, 23, 16, 23]
    assert sum(int(r["alternative"]) for r in rows) == 197
    assert 24 * 7 == 168
    print(
        "Published entries",
        initial,
        overall - initial,
        overall,
        "vs 197. Mixed populations can reproduce 197.",
    )


def norm(s):
    return " ".join(s.split())


def verify(raw):
    def read(k):
        return json.loads((raw / k).read_bytes())

    for k, d in sources.items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == d["sha256"], k
    old = ET.fromstring(read("geisrow")["rows"][0]["row"]["xml"])
    us = read("im")
    eu = read("ctis")
    j = us["protocolSection"]
    assert (
        j["identificationModule"]["nctId"]
        == old.findtext("id_info/nct_id")
        == "NCT03277924"
    )
    assert old.findtext("last_update_posted") == "July 17, 2023"
    assert (
        old.findtext("enrollment") == "270"
        and old.find("enrollment").get("type") == "Anticipated"
    )
    assert j["designModule"]["enrollmentInfo"] == {"count": 197, "type": "ACTUAL"}
    assert j["statusModule"]["lastUpdatePostDateStruct"]["date"] == "2024-08-13"
    for k in ("primaryCompletionDateStruct", "completionDateStruct"):
        assert j["statusModule"][k] == {"date": "2024-06-30", "type": "ACTUAL"}
    assert "stage two has eight cohorts" in j["descriptionModule"]["briefSummary"]
    inclusion = "Previous therapy with antiangiogenics is allowed."
    rules = j["eligibilityModule"]["eligibilityCriteria"]
    assert inclusion in rules
    assert rules.count("Previous anti-programmed death-1 (PD-1)") >= 3
    assert not us["hasResults"] and not eu["results"]
    dates = {
        a["mscName"]: {e["notificationType"]: e["date"] for e in a["events"]}
        for a in eu["events"]["trialEvents"]
    }
    assert {
        (k, d["END_OF_RECRUITMENT"], d["END_OF_TRIAL"]) for k, d in dates.items()
    } == {("Spain", "2024-06-30", "2026-06-30"), ("Italy", "2024-02-07", "2025-09-30")}
    for i in (1, 13, 17, 19):
        record = sources["file" + str(i)]
        assert any(
            d["title"] == record["title"] and d["uuid"] in record["url"]
            for d in eu["documents"]
        )
    abstract = norm(re.sub("<[^>]+>", " ", read("source")["message"]["abstract"]))
    for passage in [
        "Twenty-four pts were accrued from May 2020 to July 2024",
        "23 evaluable pts",
        "6/23) previously treated with antiangiogenic",
        "NCT03277924",
    ]:
        assert passage in abstract, passage
    it = html.unescape((raw / "it").read_text())
    assert inclusion in it.split(">E.3<")[1].split(">E.4<")[0]
    blocks = {
        "file1": {
            2: [
                "condrosarcoma mixoide extrascheletrico",
                "non abbiano ricevuto più di due linee",
                "non siano stati precedentemente trattati con altri farmaci antitumorali antiangiogenici",
                "circa 160 pazienti",
                "4.0 del 15 Gennaio 2024",
            ],
            4: ["ogni 8 settimane"],
        },
        "file13": {
            2: ["condrosarcoma mixoide extraesquelético", "160 pacientes"],
            3: ["Después cada 8 semanas"],
        },
        "file17": {2: ["40 pacientes en total"]},
        "file19": {2: ["43 pacientes en total"]},
        "summary_8.pdf": {
            1: ["Versione 8: 03 Luglio 2020"],
            9: [
                "EMC o CS/DDCS",
                "permessa una precedente terapia con anti-angiogenici",
            ],
            10: ["Quattro o più linee di chemioterapia", "anti PD-1"],
        },
        "contract_11.pdf": {
            13: ["EMC or DDCS", inclusion, "Version 11 of 1 July 2021"]
        },
        "gpo": {
            3: ["Enroll or enrolled means", "are not considered enrolled"],
            4: [
                "Study completion date means",
                "data for the primary and secondary outcome measures and adverse events",
            ],
        },
    }
    for key, queries in blocks.items():
        cmd = ["pdftotext"] + (["-layout"] if key != "gpo" else [])
        pages = subprocess.check_output(cmd + [raw / key, "-"]).decode().split("\f")
        for p, phrases in queries.items():
            for phrase in phrases:
                assert phrase in norm(pages[p - 1]), (key, p, phrase)
    print("Verified registry fields, EMC abstract, public forms and definitions.")


if __name__ == "__main__":
    counts()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
