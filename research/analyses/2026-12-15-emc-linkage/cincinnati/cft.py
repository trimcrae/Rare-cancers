"""Reconcile treated diagnoses. Keep published participant labels out of outputs."""

import json
import re
from collections import Counter
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def read_trial(raw):
    import openpyxl
    import pymupdf as pdf

    reg = json.loads((raw / "c4nct").read_text())
    info = reg["protocolSection"]
    emc = "Extraskeletal Myxoid Chondrosarcoma"
    assert (
        emc in info["conditionsModule"]["keywords"]
        and emc not in info["conditionsModule"]["conditions"]
    )
    assert info["designModule"]["enrollmentInfo"] == {"count": 49, "type": "ACTUAL"}
    assert (
        info["statusModule"]["overallStatus"] == "TERMINATED" and not reg["hasResults"]
    )
    assert json.loads((raw / "c4study").read_text())["message"]["published-online"][
        "date-parts"
    ] == [[2026, 8, 4]]
    assert json.loads((raw / "nativePM").read_text())["esearchresult"]["idlist"] == []
    assert json.loads((raw / "c4pm").read_text())["esearchresult"]["idlist"] == [
        "41285423"
    ]

    def pages(name):
        with pdf.open(raw / name, filetype="pdf") as doc:
            return [" ".join(p.get_text().split()) for p in doc]

    paper = pages("nativepdf")
    assert "NCT05355753" in " ".join(paper)
    assert (
        "49 patients were dosed" in paper[11]
        and "35 patients (71%) had synovial sarcoma" in paper[11]
    )
    assert (
        "Synovial sarcoma 35 (71)" in paper[22]
        and "Epithelioid sarcoma 10 (20)" in paper[22]
    )
    assert (
        "2 patients with poorly differentiated chordoma, 1 patient with yolk sac tumor, and 1 patient with metastatic renal medullary"
        in paper[23]
    )
    assert "7 patients (14%) achieving stable disease" in paper[3]
    assert "11 (22%) patients demonstrated a BOR of stable disease" in paper[14]
    assert (
        "epithelioid sarcoma in the 15-mg cohort demonstrated a confirmed partial response"
        in paper[14]
    )

    review = pages("sup1.pdf")
    assert "11 patients demonstrated a BOR of stable disease" in review[15]
    files = [" ".join(review), " ".join(pages("sup2.pdf"))]
    with ZipFile(raw / "sup3.docx") as doc:
        files.append(" ".join(ET.fromstring(doc.read("word/document.xml")).itertext()))
    workbooks = [openpyxl.load_workbook(raw / f"sup{i}.xlsx") for i in (4, 5, 6)]
    for wb in workbooks:
        files.append(
            " ".join(
                str(v)
                for sheet in wb
                for row in sheet.values
                for v in row
                if v is not None
            )
        )
    assert not any(
        re.search(r"myxoid|chondrosarcoma|\bEMC\b|NR4A3", t, re.IGNORECASE)
        for t in files
    )
    rows = list(workbooks[1]["in"].values)
    assert rows[0][:4] == ("SUBJECT", "DISTYPE", "SNCAT", "SNCATSP")
    participants = {}
    for row in rows[1:]:
        assert row[0] and participants.setdefault(row[0], row[1:4]) == row[1:4]
    cols = list(workbooks[2]["Raw Data"].values)
    assert cols[1][16:18] == ("Subject", "DHTERM")
    assert cols[1][10] == "Subject" and cols[1][14] == "RSTARGET"
    broad = {row[16]: row[17].upper() for row in cols[2:] if row[16]}
    assert {k: v[0] for k, v in participants.items()} == broad
    assert {row[0] for row in cols[2:] if row[0]} == set(broad)
    assert (
        len({row[10] for row in cols[2:] if row[10] and row[14] == "Partial Response"})
        == 2
    )
    return dict(
        Counter(
            spec or subtype or parent for parent, subtype, spec in participants.values()
        )
    )


def check_cft(summary):
    assert summary == {
        "SYNOVIAL SARCOMA": 35,
        "Epithelioid Sarcoma": 10,
        "CHORDOMA": 2,
        "YOLK SAC TUMOR": 1,
        "METASTATIC RENAL MEDULLARY CARCINOMA": 1,
    }
    assert sum(summary.values()) == 49
