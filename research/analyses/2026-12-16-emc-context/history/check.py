"""Replay the archived NCT01755195 contrast. Optional argument: raw cache path."""

import hashlib
import json
import subprocess
import sys
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

P = Path(__file__).resolve().parent
S = json.loads((P / "sources.json").read_text())
D = json.loads((P / "reported.json").read_text())
assert len(D) == 7
assert [r[3] for r in D] == ["54", "54", "42", "42", "42", "42", "54"]
assert [r[4][0][0] for r in D][:2] == ["11.1", "49.3"]
assert not any("duration" in row[0].lower() for row in D)
assert (
    D[0][1]
    == D[-1][1]
    == "Date treatment consent signed to date off study, approximately 86 months and 3 days."
)
assert (date(2020, 10, 1) - date(2013, 1, 15)).days == 2816
assert 2816 - 99 * 28 == 44
assert 86 * 31 + 3 < 99 * 28
assert (date(2023, 9, 11) - date(2020, 9, 30)).days == 1076


def digest(b):
    return hashlib.sha256(b).hexdigest()


def replay(raw):
    def load(k):
        b = (raw / k).read_bytes()
        assert digest(b) == S[k]["sha256"], k
        return json.loads(b)

    def page(k, n):
        f = raw / k
        assert digest(f.read_bytes()) == S[k]["sha256"]
        return " ".join(
            subprocess.check_output(
                ["pdftotext", "-f", str(n), "-l", str(n), str(f), "-"]
            )
            .decode()
            .split()
        )

    def xml(k):
        q = load(k)
        assert (
            q["num_rows_total"] == 1
            and q["rows"][0]["row"]["filename"] == "NCT0175xxxx/NCT01755195.xml"
        )
        return q["rows"][0]["row"]["xml"].encode()

    b = xml("qmar2")
    assert b == xml("qch3") and digest(b) == S["xml_sha256"]
    a = ET.fromstring(b)
    c = load("current")
    p = c["protocolSection"]
    r = c["resultsSection"]
    assert (
        a.findtext("id_info/nct_id")
        == p["identificationModule"]["nctId"]
        == "NCT01755195"
    )
    st = p["statusModule"]
    assert (
        a.findtext("last_update_posted") == "December 29, 2022"
        and st["lastUpdatePostDateStruct"]["date"] == "2024-01-03"
    )
    assert (
        a.findtext("results_first_posted") == "September 16, 2021"
        and st["resultsFirstPostDateStruct"]["date"] == "2021-09-16"
    )
    assert (
        a.findtext("overall_status") == "Active, not recruiting"
        and st["overallStatus"] == "COMPLETED"
    )
    assert (
        a.findtext("primary_completion_date") == "September 30, 2020"
        and st["primaryCompletionDateStruct"]["date"] == "2020-09-30"
    )
    assert (
        a.findtext("completion_date") == "October 16, 2023"
        and a.find("completion_date").get("type") == "Anticipated"
    )
    assert st["completionDateStruct"] == {"date": "2023-09-11", "type": "ACTUAL"}
    assert (
        a.findtext("start_date") == "January 15, 2013"
        and st["startDateStruct"]["date"] == "2013-01-15"
    )
    assert (
        a.findtext("provided_document_section/provided_document/document_url")
        == S["orig"]["url"]
    )
    assert S["orig"]["sha256"] == S["doc"]["sha256"]
    assert (
        a.findtext("clinical_results/reported_events/time_frame")
        == r["adverseEventsModule"]["timeFrame"]
        == D[0][1]
    )
    vals = [
        s.get("count")
        for s in a.findall("clinical_results/participant_flow//milestone//participants")
    ]
    assert (
        vals
        == [
            s["achievements"][0]["numSubjects"]
            for s in r["participantFlowModule"]["periods"][0]["milestones"]
        ]
        == ["55", "42", "13"]
    )
    for x, y, row in zip(
        a.findall("clinical_results/outcome_list/outcome"),
        r["outcomeMeasuresModule"]["outcomeMeasures"],
        D,
        strict=True,
    ):
        assert row == [
            x.findtext("title"),
            x.findtext("time_frame"),
            x.findtext("measure/units"),
            x.find("measure//count").get("value"),
            [
                [m.get("value"), m.get("lower_limit"), m.get("upper_limit")]
                for m in x.findall("measure//measurement")
            ],
        ]
        assert row == [
            y["title"],
            y["timeFrame"],
            y["unitOfMeasure"],
            y["denoms"][0]["counts"][0]["value"],
            [
                [v.get("value"), v.get("lowerLimit"), v.get("upperLimit")]
                for cl in y["classes"]
                for cat in cl["categories"]
                for v in cat["measurements"]
            ],
        ]
    for k, n, t in [("doc", 3, "March 18, 2021"), ("protocol", 2, "July 12, 2023")]:
        assert t in page(k, n)
        assert "up to 1 week later" in page(k, 57)
        assert "every 4 cycles for patients on study more than 3 years" in page(k, 59)
        assert "4 weeks following initial documentation of objective response" in page(
            k, 59
        )
        assert "CR or PR (whichever is first recorded)" in page(k, 65)
    assert "every 16 weeks if on study for more than 3 years" in page("icf", 4)
    assert "October 1, 2020" in page("paper", 5)
    assert "PR after 10 cycles of therapy and remains on study after 99 cycles" in page(
        "paper", 6
    )
    print(
        "Matched archived XML, registry results, protocol versions, consent and article."
    )


if len(sys.argv) > 1:
    replay(Path(sys.argv[1]))
print(
    "Seven outcome rows, 44 days of nominal calendar slack. No individual duration result."
)
