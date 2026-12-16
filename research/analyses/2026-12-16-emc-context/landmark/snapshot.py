"""Compare the archived GEIS-52 primary endpoint with the US and EU records."""

import json
from xml.etree import ElementTree as ET


def compare(raw):
    def read(k):
        return json.loads((raw / k).read_text())

    def normalized(s):
        return " ".join(s.split())

    for key in ("geisqch3", "geislong"):
        q = read(key)
        assert q["partial"] and not q["rows"]
    assert len(read("geisfiles")["parquet_files"]) == 26
    rec = read("geisrow")["rows"][0]
    assert rec["row_idx"] == 193909
    assert rec["row"]["filename"] == "NCT0327xxxx/NCT03277924.xml"
    old = ET.fromstring(rec["row"]["xml"])
    us = read("im")
    current = us["protocolSection"]
    eu = read("ctis")
    assert (
        old.findtext("id_info/nct_id")
        == current["identificationModule"]["nctId"]
        == "NCT03277924"
    )
    assert (
        old.findtext("id_info/org_study_id")
        == current["identificationModule"]["orgStudyIdInfo"]["id"]
        == "GEIS-52"
    )
    assert '"shortTitle": "GEIS-52"' in json.dumps(eu)
    assert (
        old.findtext("last_update_posted") == "July 17, 2023"
        and old.findtext("overall_status") == "Recruiting"
    )
    assert (
        old.find("enrollment").get("type") == "Anticipated"
        and old.findtext("enrollment") == "270"
    )
    assert (
        old.findtext("completion_date") == "June 30, 2025"
        and old.find("completion_date").get("type") == "Anticipated"
    )
    assert current["designModule"]["enrollmentInfo"] == {"count": 197, "type": "ACTUAL"}
    assert (
        old.find("clinical_results") is None
        and not us["hasResults"]
        and not eu["results"]
    )
    assert current["statusModule"]["lastUpdatePostDateStruct"]["date"] == "2024-08-13"
    for k in ("primaryCompletionDateStruct", "completionDateStruct"):
        assert current["statusModule"][k] == {"date": "2024-06-30", "type": "ACTUAL"}
    assert eu["endDateEU"] == "2026-06-30"
    events = {
        item["mscName"]: {v["notificationType"]: v["date"] for v in item["events"]}
        for item in eu["events"]["trialEvents"]
    }
    assert {
        (country, v["END_OF_RECRUITMENT"], v["END_OF_TRIAL"])
        for country, v in events.items()
    } == {("Italy", "2024-02-07", "2025-09-30"), ("Spain", "2024-06-30", "2026-06-30")}
    assert (
        eu["authorizedApplication"]["authorizedPartI"]["rowCountriesInfo"][0]["name"]
        == "United Kingdom"
    )
    assert "accrued from May 2020 to July 2024" in read("source")["message"]["abstract"]
    om = current["outcomesModule"]
    primary = om["primaryOutcomes"][2]
    assert "Stage 2" in primary["measure"]
    assert normalized(old.findtext("primary_outcome/description")) == normalized(
        primary["description"]
    )
    assert old.findtext("primary_outcome/time_frame") == primary["timeFrame"]
    assert "6 months for CS/DDCS, EMC" in primary["timeFrame"]
    for v in [
        old.findtext("eligibility/criteria/textblock"),
        current["eligibilityModule"]["eligibilityCriteria"],
    ]:
        v = normalized(v)
        for t in [
            "extraskeletal myxoid chondrosarcoma",
            "last 6 months according to RECIST 1.1",
            "Patients with recent diagnosis of metastatic disease",
            "EMC or DDCS) are eligible even if not previously treated",
            "Previous therapy with antiangiogenics is allowed",
        ]:
            assert t in v, t

    def design(v):
        return (
            normalized(v).split("For EMC sample size")[1].split("COHORT 3")[0].strip()
        )

    p = design(old.findtext("detailed_description/textblock"))
    assert p == design(current["descriptionModule"]["detailedDescription"])
    assert (
        "at least 13 cases over the 20 first patients" in p
        and "at least 15 patients" in p
    )
    response = next(
        x for x in om["secondaryOutcomes"] if "Objective response rate" in x["measure"]
    )
    assert response["description"] == old.findall("secondary_outcome")[1].findtext(
        "description"
    )
    assert "Choi" not in " ".join(
        " ".join(v.itertext()) for v in old.findall("secondary_outcome")
    )
    assert [
        v["measure"] for v in om["secondaryOutcomes"] if "Choi" in v["description"]
    ] == ["Stage 1 (PHASE 2)"]
    print(
        "Identical EMC outcome language and design rules, distinct recruitment and completion dates."
    )
