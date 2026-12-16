"""Recalculate original GEIS-52 enrollment. Optionally check retained source bytes."""

import hashlib
import json
import sys
from pathlib import Path
from subprocess import check_output
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def normalize(words):
    return " ".join(" ".join(words).replace("‐", "-").split())


def verify(raw):
    sources = json.loads(Path(__file__).with_name("sources.json").read_text())
    for k, v in sources.items():
        if "sha256" in v:
            b = (raw / k).read_bytes()
            assert (
                len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"]
            ), k

    def article(k, phrases):
        s = normalize(ET.parse(raw / k).getroot().itertext())
        assert "NCT03277924" in s
        for t in phrases:
            assert t in s, t

    article(
        "PMC7674086",
        [
            "phase Ib, common to both cohorts",
            "May 31, 2017 to April 18, 2019, 91",
            "Twenty-three patients were excluded",
            "16 in phase Ib and 52 in the STS cohort of phase II",
            "3 patients had not ever received nivolumab",
            "phase Ib (n=14) and phase II (n=46)",
            "Extraskeletal myxoid chondrosarcoma 0 4 (7)",
            "Osteosarcoma* 2 (13) 0 Chondrosarcoma* 1 (6) 0",
            "extraskeletal myxoid chondrosarcoma (n=1)",
        ],
    )
    article(
        "PMC11694334.1.xml",
        [
            "phase 1b part, including both STS and BS cohorts",
            "November 27, 2017 to November 23, 2018, 46",
            "Six patients were excluded",
            "Forty patients of this cohort were eligible",
            "38 patients were included in the central",
            "Osteosarcoma 17 (42) Chondrosarcoma 10 (25)",
            "Ewing sarcoma 8 (20) Dedifferentiated chondrosarcoma 4 (10) Undifferentiated pleomorphic sarcoma 1 (2)",
        ],
    )
    with ZipFile(raw / "CNCR-131-0-s001.docx") as z:
        text = normalize(ET.fromstring(z.read("word/document.xml")).itertext())
        assert (
            "Previous anti-programmed death-1" in text
            and "extraskeletal myxoid chondrosarcoma" in text
        )
    for k, phrase in [
        ("sts-sup", "administration of anti-programmed death-1"),
        ("contract_8.pdf", "Previous anti-programmed death-1"),
    ]:
        text = normalize(
            [check_output(["pdftotext", "-layout", str(raw / k), "-"]).decode()]
        )
        assert phrase in text

    def doc(k):
        return json.loads((raw / k).read_bytes())

    d = next(x for x in doc("oai")["results"] if x["id"].endswith("/W2890515735"))
    words = d["abstract_inverted_index"]
    a = " ".join(
        w
        for _, w in sorted((p, w) for w, positions in words.items() for p in positions)
    )
    assert "May to October 2017, 16 pts" in a and "NCT03277924" in a
    assert (
        "Nov 2017 to Dec 2018, 40 eligible patients"
        in doc("bone1")["message"]["abstract"]
    )
    abstract = normalize(ET.parse(raw / "pubmed").getroot().itertext())
    assert (
        "correlative studies of the soft-tissue sarcoma cohort enrolled in this trial"
        in abstract
    )
    assert doc("pub")["esearchresult"]["count"] == "7"
    registry = doc("im")["protocolSection"]
    assert registry["statusModule"]["startDateStruct"]["date"] == "2017-05-31"
    assert registry["statusModule"]["completionDateStruct"]["date"] == "2024-06-30"
    assert registry["designModule"]["enrollmentInfo"] == {
        "count": 197,
        "type": "ACTUAL",
    }


if __name__ == "__main__":
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    # Fig 1 in each paper. STS paper Results also gives a combined count.
    soft = 72 - sum([6, 5, 2, 2, 5])
    lead = (91 - 23) - soft
    bone = 46 - sum([2, 1, 1, 1, 1])
    assert soft == 52 and lead == 6 + 10 == 16 and bone == 17 + 10 + 8 + 4 + 1 == 40
    assert soft - 3 == 49 and 46 + 14 == 60 and bone - 2 == 38
    total = lead + soft + bone
    cases = [total, total - (2 + 1), soft + bone]
    assert cases == [108, 105, 92]
    for n in cases:
        print(n, "counted, leaving", 197 - n, "of 197")
