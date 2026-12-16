"""Check aggregate endpoints and their wording. No personal data are used."""

import hashlib
import json
import sys
from datetime import date
from pathlib import Path

base = Path(__file__).resolve().parent
sources = json.loads((base / "sources.json").read_text())
symptom = "Patients who have reached CR, PR or SD during 6 months or more, presenting clinical improvement of symptoms, will be considered as having experienced clinical benefit."
spanish = "durante 6 meses o más, presentando mejora clínica de síntomas"
french = "une RC, RP ou MS durant au moins 6 mois, ou ayant présenté une améioration clinique de leurs symptomes"
entered = {"es": "2014-02-27", "it": "2014-06-09", "fr": "2014-07-11"}
refresh = {"es": "12 May 2014", "it": "14 October 2024", "fr": "16 September 2024"}


def check(raw, fields_only):
    import fitz
    from lxml import etree, html

    if not fields_only:
        for key, r in sources.items():
            if "sha256" in r:
                assert (
                    hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
                ), key

    def parsed(k):
        return json.loads((raw / k).read_bytes())

    def website(k):
        page = html.parse(str(raw / k))
        return " ".join(
            " ".join(page.xpath("//body//text()[not(parent::script)]")).split()
        )

    for c, stamp in entered.items():
        page = html.parse(str(raw / (c + "x")))
        fields = {}
        for row in page.xpath("//tr"):
            cells = [
                " ".join(" ".join(t.itertext()).split()) for t in row.xpath("./td")
            ]
            if cells:
                fields[cells[0]] = cells[-1]
        assert (
            fields[
                "Date on which this record was first entered in the EudraCT database:"
            ]
            == stamp
        )
        for code in ("E.5.2", "E.5.2.1"):
            assert symptom in fields[code]
            if c != "fr":
                assert spanish in fields[code]
        if c == "fr":
            assert "Une amélioration clinique des symptômes" in fields["E.5.2"]
            assert french in fields["E.5.2.1"]
            assert "ECOG PS <2" in fields["E.3"]
        else:
            assert "performance status of 0-2" in fields["E.3"]
            assert "suitable for complete resection" in fields["E.3"]
        assert "antiangiogenic agents" in fields["E.4"]
        who = website("wh" + c)
        assert "Last refreshed on: " + refresh[c] in who
        assert "EUCTR2013-005456-15-" + c.upper() in who
        assert who.split("Secondary Outcome(s)")[-1].count(symptom) == 2
    us = parsed("usx")["protocolSection"]
    assert us["statusModule"]["lastUpdatePostDateStruct"]["date"] == "2023-03-27"
    (cbr,) = [
        x for x in us["outcomesModule"]["secondaryOutcomes"] if "CBR" in x["measure"]
    ]
    assert symptom in cbr["description"] and cbr["timeFrame"] == "48 weeks"
    w = website("who")
    assert (
        "3 April 2023" in w and "Clinical benefit rate (CBR)" in w and symptom not in w
    )
    interim = parsed("interim")["message"]["abstract"]
    assert (
        "RECIST CR+PR+SD≥6mos" in interim
        and "65% CBR" in interim
        and "symptom" not in interim.lower()
    )
    pub = " ".join(etree.parse(str(raw / "PAZ")).xpath("//AbstractText/text()"))
    for s in [
        "June 24, 2014",
        "progression in the previous 6 months",
        "26 patients entered",
        "23 met the eligibility",
        "22 patients (one patient died",
    ]:
        assert s in pub, s
    for k, by_page in {
        "paz.pdf": {
            2: [
                "suitable for complete resection",
                "performance status of 0-2",
                "previous anticancer treatments",
                "at least 6 months",
            ],
            3: ["previous antiangiogenic agents"],
        },
        "v8.pdf": {
            30: ["recent diagnosis of metastatic disease"],
            31: [
                "Previous therapy with antiangiogenics is allowed",
                "Performance Status of 0-1",
            ],
            62: ["of enrollment until month 6 after enrollment"],
            65: ["at least one dose of nivolumab"],
            66: ["every 8 weeks", "censoring will occur at last tumor assessment"],
        },
    }.items():
        with fitz.open(raw / k) as doc:
            for p, anchors in by_page.items():
                for s in anchors:
                    assert s in " ".join(doc[p - 1].get_text().split()), s
    assert (
        "Previous therapy with antiangiogenics is allowed"
        in parsed("im")["protocolSection"]["eligibilityModule"]["eligibilityCriteria"]
    )
    abstract = parsed("source")["message"]["abstract"]
    for s in [
        "progressing, measurable",
        "6/23) previously treated with antiangiogenic",
        "every 8 weeks",
        "23 evaluable pts",
    ]:
        assert s in abstract, s
    print(
        "Checked registry wording in three languages, WHO refresh labels, published records and protocol."
    )


if __name__ == "__main__":
    assert (date(2014, 6, 24) - date(2014, 5, 12)).days == 43
    assert set(entered) == set(refresh) == {"es", "it", "fr"}
    assert all(
        "EUCTR2013-005456-15-" + c.upper() in sources["wh" + c]["url"] for c in entered
    )
    assert 24 * 7 == 168
    print("Spanish WHO refresh label precedes first reported accrual by 43 days.")
    if len(sys.argv) > 1:
        check(Path(sys.argv[1]), "--fields-only" in sys.argv)
