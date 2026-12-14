"""Check selected passages of Motsatsa Mosolino et al. and scan order."""

import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
rows = list(csv.DictReader((HERE / "timeline.csv").open()))
months = [r["month"] for r in rows]
assert sorted(set(months)) == months
assert [r["lung_or_chest_finding"] for r in rows if r["month"].startswith("2017-")] == [
    "Some larger and new nodules",
    "Stable pulmonary nodules",
    "Almost all pulmonary nodules larger",
]
assert all(
    r["qualification"] == "Overall statement only"
    for r in rows
    if r["lung_or_chest_finding"] == "Stable disease"
)
print("Chronology, 2017 scan contrast and later overall labels agree")
if len(sys.argv) > 1:
    pdf = Path(sys.argv[1])
    digest = json.loads((HERE / "sources.json").read_text())["regional031"]["sha256"]
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == digest
    pages = subprocess.check_output(
        ["pdftotext", "-raw", str(pdf), "-"], text=True
    ).split("\f")
    for page, needles in {
        1482: ["25% of patients [8]"],
        1483: [
            "9 nodules to 15",
            "June 2017 showed stability of the pulmonary nodules",
            "August 2017 after the 6 courses",
            "almost all pulmonary nodular lesions",
            "April 2018 and May 2019",
            "73% increase in the sum of target lesions",
        ],
        1485: ["October 2022, February 2023 and April 2023 reported stable disease"],
        1486: [
            "more than six months in 25% of patients [8]",
            "17.6 months",
            "7.9 months [33]",
        ],
        1487: ["8. Drilon"],
        1488: ["33. Chow"],
    }.items():
        text = " ".join(pages[page - 1482].split())
        for term in needles:
            assert term in text, term
    print(
        "PDF digest and selected site, time, benchmark and citation passages verified"
    )
