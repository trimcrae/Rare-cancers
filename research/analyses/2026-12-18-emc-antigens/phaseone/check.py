"""Offline CSV and arithmetic checks. Supply courses18/raw to verify primary files."""

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PMIDS = ["34180037", "32179633", "38483309"]
PMCS = ["8541972", "7073791", "11443219"]
NCTS = ["01462175", "02404441", "03792542"]


def rows(name, fields):
    with (HERE / name).open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == fields.split()
        items = list(reader)
        assert all(None not in x and all(x.values()) for x in items)
        return items


def interval(k, n, alpha=0.05):
    result = []
    for x, y in [(k, 1 - alpha / 2), (k + 1, alpha / 2)]:
        lo, hi = 0, 1
        for _ in range(65):
            p = (lo + hi) / 2
            if sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(x)) > y:
                lo = p
            else:
                hi = p
        result.append(round(p * 100, 1))
    return result


def arithmetic():
    checks = rows(
        "checks.csv",
        "id report stream domain locator reported test status reader_guidance root",
    )
    coverage = rows("coverage.csv", "record area locator assessment outcome")
    assert [x["id"] for x in checks] == [f"phaseone-{i:02}" for i in range(1, 37)]
    assert [x["report"] for x in checks] == [
        "pmid:" + p for p, n in zip(PMIDS, [13, 10, 13]) for _ in range(n)
    ]
    assert {x["status"] for x in checks} == {
        "conditional",
        "compatible",
        "conflict_as_printed",
        "unresolved",
    }
    assert {x["record"] for x in coverage} == {"PMID:" + p for p in PMIDS}
    for p in PMIDS:
        assert {x["area"] for x in coverage if x["record"] == "PMID:" + p} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "results",
            "linked sources",
        }
    assert all(x["outcome"] in ["Checked", "Unresolved"] for x in coverage)
    assert sum([1, 1, 2, 2, 3, 7, 6, 6, 7]) == 35 and 3 + 5 + 6 == 14
    assert sum([2, 2, 2, 4, 3, 3, 6, 4, 8]) == 34
    assert 800 * 5 * 26 - 87000 == 17000
    assert [
        round(k * 100 / n, 1)
        for k, n in [(26, 85), (2, 99), (11, 15), (25, 34), (68, 98), (6, 36), (16, 31)]
    ] == [30.6, 2.0, 73.3, 73.5, 69.4, 16.7, 51.6]
    assert 85 - (33 + 13 + 26) == 13 and 26 - (10 + 5 + 8) == 3
    assert 27 + 13 + 31 + 10 + 3 == 84
    assert (
        round(
            sum(
                x * y
                for x, y in zip([36, 15, 34, 10, 4], [13.4, 12.3, 19.1, 6.5, 10.8])
            )
            / 99,
            1,
        )
        == 14.4
    )
    assert 58 + 261 == 319 and 58 - 9 - 4 - 1 == 44
    assert interval(2, 58, 0.10) == [0.6, 10.5] and interval(24, 58, 0.10) == [
        30.4,
        53.0,
    ]
    assert [round(100 / n, 1) for n in [58, 15, 6]] == [1.7, 6.7, 16.7]
    assert 43 - 3 == 23 + 3 + 9 + 1 + 2 + 2 == 1 + 26 + 8 + 5 == 40
    assert 40 - 7 - 10 == 23 and 40 - 5 - 17 == 18
    assert round(4.6 * 1.4, 2) == 6.44
    assert interval(1, 40) == [0.1, 13.2] and interval(27, 40) == [50.9, 81.4]
    assert (
        interval(1, 30) == [0.1, 17.2]
        and interval(22, 30) == [54.1, 87.7]
        and interval(5, 10) == [18.7, 81.3]
    )
    # Axis calibration on PMC JPGs (read manually from tick and endpoint positions).
    assert (
        12 < (317 - 92) * 34 / (697 - 92) < 13
        and -4 < (707 - 713) * 20 / (707 - 662) < -2
    )
    assert 3.4 < (549 - 519) * 26 / (549 - 334) < 4
    print(
        len(checks), "checks,", len(coverage), "coverage rows and arithmetic verified"
    )


def pdf(path):
    return " ".join(
        subprocess.check_output(["pdftotext", "-layout", str(path), "-"])
        .decode()
        .split()
    )


def verify(raw):
    from PIL import Image

    # Select receipts by original source file name, without accepting new files.
    paths = {}
    for group, folder, required in [
        ("courses18", raw, ["pm"]),
        (
            "additions",
            raw.parent.parent / "additions" / "raw",
            ["idapub", "idapdf", "idaupdates"],
        ),
    ]:
        receipt = json.loads((HERE.parent / group / "sources.json").read_text())[
            "items"
        ]
        if group == "courses18":
            for pm, pc, trial in zip(PMIDS, PMCS, NCTS):
                required.extend(
                    [
                        pm + "pub",
                        "PMC" + pc,
                        "PMC" + pc + ".1.pdf",
                        "list" + pc,
                        "NCT" + trial,
                    ]
                )
            required.extend(
                x
                for x in receipt
                if x.startswith(("10637_2021_1141", "ccr-23-3983", "jitc-2020-000530"))
            )
            assert len(required) == 31
        for name in required:
            file = folder / name
            assert (
                hashlib.sha256(file.read_bytes()).hexdigest() == receipt[name]["sha256"]
            ), name
            paths[name] = file
    pmdb = ET.parse(paths["pm"])
    for pm, pc, trial, n in zip(PMIDS, PMCS, NCTS, [99, 319, 44]):
        record = pmdb.find(f".//MedlineCitation[PMID='{pm}']")
        assert record is not None and all(
            x.get("RefType") == "CommentIn" for x in record.iter("CommentsCorrections")
        )
        assert not json.loads(paths[pm + "pub"].read_text())["message"].get("update-to")
        j = json.loads(paths["NCT" + trial].read_text())
        assert j["protocolSection"]["designModule"]["enrollmentInfo"]["count"] == n
        assert j["hasResults"] == (n == 319)
        body = " ".join(
            "".join(ET.parse(paths["PMC" + pc]).getroot().itertext()).split()
        )
        assert trial in body and "myxoid chondrosarcoma" in body
        for x in ET.parse(paths["list" + pc]).findall(".//{*}Key"):
            if x.text.endswith((".jpg", ".pdf", ".docx")):
                assert Path(x.text).name in paths
    assert json.loads(paths["idaupdates"].read_text())["message"]["total-results"] == 0
    for name in ["idapdf", "PMC8541972.1.pdf"]:
        article = pdf(paths[name])
        for term in ["11 (73.5)", "AE with fatal outcome", "2 (20.0)", "696 days"]:
            assert term in article, term
    with zipfile.ZipFile(paths["10637_2021_1141_MOESM2_ESM.docx"]) as z:
        tables = ET.fromstring(z.read("word/document.xml"))
        cells = ["".join(x.itertext()) for x in tables.findall(".//{*}tc")]
        for term in ["19 (100.0)", "19.2 (10.0)", "87000", "6 (5.6)"]:
            assert any(term in c for c in cells)
    sp = json.loads(paths["NCT02404441"].read_text())["resultsSection"]
    measures = sp["outcomeMeasuresModule"]["outcomeMeasures"]
    assert [
        m["classes"][0]["categories"][0]["measurements"][-1]["value"]
        for m in measures[11:13]
    ] == ["3.4", "41.4"]
    assert sp["adverseEventsModule"]["eventGroups"][7]["deathsNumAffected"] == 8
    assert "261 patients" in pdf(paths["jitc-2020-000530supp001.pdf"])
    s4 = (
        pdf(paths["jitc-2020-000530supp002.pdf"])
        .split("Table S4 Baseline")[-1]
        .split("13 ATC")[0]
    )
    assert Counter(
        re.findall(r"\b(?:NCRNPD|SD|PD|PR|UNK)\b", s4.replace("PD-L1", "marker"))
    ) == Counter(SD=19, NCRNPD=3, PD=25, PR=2, UNK=9)
    an = json.loads(paths["NCT03792542"].read_text())["protocolSection"]
    assert "first dose" in an["outcomesModule"]["primaryOutcomes"][0]["description"]
    assert "chondrosarcoma" in an["eligibilityModule"]["eligibilityCriteria"]
    s = pdf(paths["ccr-23-3983_supplementary_data_1_suppds1.pdf"])
    assert "chondrosarcoma" in s and "6 (15.0)" in s and "37 (92.5)" in s
    for name, coords in [
        ("ccr-23-3983_f3.jpg", [(300, 59), (490, 710)]),
        ("jitc-2020-000530f02.jpg", [(437, 525), (437, 545)]),
    ]:
        with Image.open(paths[name]) as im:
            for point in coords:
                r, g, b = im.getpixel(point)
                assert r > b > g if name.startswith("ccr") else b > g > r
    print(len(paths), "verified files. Read labels and symbols visually.")


if __name__ == "__main__":
    arithmetic()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
