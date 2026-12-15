"""Check one counterexample, the two-stage decision and optional public inputs."""

import csv
import hashlib
import json
import shutil
import subprocess
import sys
from math import comb, isclose
from pathlib import Path
from zipfile import ZipFile

here = Path(__file__).resolve().parent


def csv_rows(filename):
    with (here / filename).open(encoding="utf-8") as f:
        return list(csv.reader(f))[1:]


# A feasible allocation of published margins, never actual patient assignments.
margins = csv_rows("feasibility.csv")
matrix = {label: list(map(int, numbers)) for label, *numbers in margins}
assert len(matrix) == len(margins) == 10
assert all(min(row) >= 0 and row[0] == sum(row[1:]) for row in matrix.values())
assert list(map(sum, zip(*matrix.values(), strict=True))) == [49, 16, 9, 6, 6, 12]
assert matrix["Extraskeletal myxoid chondrosarcoma"] == [2, 0, 0, 0, 0, 2]
assert matrix["Undifferentiated NOS/Other"][-2] == 2
assert matrix["Osteosarcoma"][-2] == 4

# Subset counts among the 49. None links response or follow-up to EMC.
for n in (47, 41, 12, 10, 2, 1):
    assert (max(0, n + 2 - 49), min(2, n)) == (0, min(2, n))
days, risk = [
    list(map(int, column)) for column in zip(*csv_rows("risk.csv"), strict=True)
]
assert days == list(range(0, 801, 100))
assert risk == [47, 24, 10, 3, 3, 2, 2, 1, 0]


def mass(n, k, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def pass_probability(p):
    # The second stage adds 23 independent binary observations only if x >= 3.
    return sum(
        mass(24, x, p) * mass(23, y, p)
        for x in range(3, 25)
        for y in range(24)
        if x + y >= 9
    )


assert isclose(pass_probability(0.1), 0.039277832048)
assert isclose(pass_probability(0.25), 0.852538868232)
success_count, evaluable = 10, 47
assert 9 <= success_count < evaluable * 0.25
print("Two disjoint pairs fit the margins. No EMC outcome is identified.")
print(
    f"Trial-wide rule met at 10/47. Null pass probability {pass_probability(0.1):.3%}, power {pass_probability(0.25):.3%}."
)


def check_sources(raw):
    from lxml import etree

    def load(name):
        return json.loads((raw / name).read_text())

    def parse(name):
        return etree.parse(str(raw / name))

    def text(node):
        return " ".join(" ".join(node.itertext()).split())

    for name, record in json.loads((here / "sources.json").read_text()).items():
        if "sha256" in record:
            assert (
                hashlib.sha256((raw / name).read_bytes()).hexdigest()
                == record["sha256"]
            ), name
    rows = parse("plasma").xpath("(//table-wrap)[2]//tr")[7:17]
    assert {text(r[0]): int(text(r[1])) for r in rows} == {
        label: row[0] for label, row in matrix.items()
    }
    assert "12 of 41 patients demonstrated stable disease after 4 cycles" in text(
        parse("plasma").getroot()
    )
    review = parse("PMC4131227")
    assert "Studies on extraskeletal myxoid CS were excluded" in text(review.getroot())
    line = text(review.xpath('(//table-wrap)[2]//tr[contains(., "Schuetze")]')[0])
    assert "49 advanced sarcoma (2 CS)" in line and line.endswith("1 SD")
    assert "22525224" in text(review.xpath("//ref")[30])
    comparison = text(parse("PMC5889565").xpath("(//table-wrap)[5]")[0])
    assert (
        comparison.index("osteosarcoma")
        < comparison.index(
            "Sirolimus Cyclophosphamide Schuetze 2012 Michigan University 5"
        )
        < comparison.index("Ewing sarcoma")
    )
    record = load("oa")
    assert record["doi"].lower() == "https://doi.org/10.1200/jco.2011.29.15_suppl.10003"
    indexed = record["abstract_inverted_index"]
    meeting = " ".join(
        w for _, w in sorted((i, w) for w, indices in indexed.items() for i in indices)
    )
    for fragment in [
        "Simon Minimax",
        "number of prior therapies was 2 (1-6)",
        "16 pts had leiomyosarcoma, 9 liposarcoma, 6 undifferentiated, 6 bone and 12 other",
        "10 of 47 evaluable pts were progression-free for ≥6 months",
        "2 completed >12 months of treatment",
    ]:
        assert fragment in meeting, fragment

    design = parse("bayes")
    application = text(design.xpath('//sec[p[contains(., "OCR")]]')[0])
    for phrase in [
        "24 patients",
        "3 or more",
        "additional 23 patients",
        "9 or more of the 47",
        "25% or greater",
        "10% or less",
        "85% power",
        "hypothetical enrollment schedule",
    ]:
        assert phrase in application, phrase
    series = [
        text(node).split(", ")
        for node in design.xpath('//table-wrap[@id="T9"]//tbody/tr/td[2]')
    ]
    assert list(map(len, series)) == [24, 47]
    durations = [int(x.rstrip(" +")) for x in series[1]]
    assert sum(x >= 180 for x in durations) == 9 and durations.count(360) == 2

    trial = load("trial")
    assert trial["protocolSection"]["identificationModule"]["nctId"] == "NCT00743509"
    result = trial["resultsSection"]
    assert (
        "Fifty-one patients were consented, 49 enrolled"
        in result["participantFlowModule"]["preAssignmentDetails"]
    )
    primary = result["outcomeMeasuresModule"]["outcomeMeasures"][0]
    assert (
        primary["timeFrame"] == "6 months"
        and "completed at least one 28 day cycle" in primary["populationDescription"]
    )
    assert primary["denoms"][0]["counts"][0]["value"] == str(evaluable)
    assert primary["classes"][0]["categories"][0]["measurements"][0]["value"] == str(
        success_count
    )
    abstract = text(
        parse("trialpuba").xpath('//PubmedArticle[.//PMID="22525224"]//Abstract')[0]
    )
    assert "One patient achieved partial tumour response" in abstract
    assert (
        "10 were progression-free for ≥ 24 weeks and two completed 12 cycles"
        in abstract
    )
    assert "Rapamycin × 55 months" in text(parse("PMC5400622").getroot())
    with ZipFile(raw / "oncotarget-08-21770-s002.docx") as f:
        history = "".join(etree.fromstring(f.read("word/document.xml")).itertext())
    assert "In November 2009" in history and "Imaging in June of 2014" in history
    assert "NCT00743509" not in history
    assert len(parse("citsa").xpath("//PubmedArticle")) == 37
    assert len(parse("cross2a").xpath("//PubmedArticle")) == 22
    assert load("um7")["_embedded"]["searchResult"]["page"]["totalElements"] == 1
    if shutil.which("tesseract"):
        ocr = subprocess.check_output(
            ["tesseract", str(raw / "high"), "stdout", "--psm", "6"], text=True
        )
        pfs = ocr.split("B. Overall survival")[0]
        assert " ".join(map(str, risk)) in pfs and "0 200 400 600 800" in pfs
        print("Tesseract reproduced the Figure 1A risk counts and axis labels.")
    else:
        print("Tesseract missing. Figure 1A checked by hash only.")
    print("Checked public source hashes, trial records and companion tables.")


if __name__ == "__main__" and len(sys.argv) > 1:
    check_sources(Path(sys.argv[1]))
