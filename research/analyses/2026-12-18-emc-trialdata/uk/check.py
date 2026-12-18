"""Recheck the GEIS-52 version comparison. Supply a source folder for byte and content checks."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
rows = list(csv.DictReader((here / "checks.csv").open()))
assert len(rows) == 16
assert [x["id"] for x in rows if x["status"] == "conflict_as_printed"] == [
    "uk33-11",
    "uk33-15",
]
assert rows[10]["stream"] == "mixed_context"
assert rows[8]["root"] == rows[12]["root"]
assert rows[11]["status"] == "compatible"
assert 91 - 23 == 16 + 52 and round(100 * 4 / 22) == 18
assert 2 + 18 + 2 == 22 and round(100 * 16 / 23, 1) == 69.6
assert 40 + 145 + 4 == 189
# Test the printed rules only. Never use for clinical dosing.
for w in (39.9, 40, 40.1):
    diagram = 240 if w > 40 else 3 * w
    text = 240 if w >= 40 else 3 * w
    assert (diagram != text) == (w == 40)
    if w == 40:
        assert text == 2 * diagram == 240
for size in (1.69, 1.7, 1.71):
    assert (25 if size <= 1.7 else 37.5) == (37.5 if size > 1.7 else 25)
if len(sys.argv) > 1:
    import fitz
    from bs4 import BeautifulSoup

    raw = Path(sys.argv[1])
    items = json.loads((here / "sources.json").read_text())["items"]
    for k, r in items.items():
        data = (raw / k).read_bytes()
        assert hashlib.sha256(data).hexdigest() == r["sha256"] and len(data) == int(
            r["bytes"]
        )
    ct = json.loads((raw / "ctis").read_text())
    assert (
        ct["ctNumber"] == "2024-514776-40-00"
        and ct["results"] == {}
        and len(ct["documents"]) == 23
    )
    assert (
        ct["publishDate"].startswith("2026-09-05") and ct["endDateEU"] == "2026-06-30"
    )
    a = ct["authorizedApplication"]
    assert a["eudraCt"]["eudraCtCode"] == "2016-004040-10"
    assert a["authorizedPartI"]["rowSubjectCount"] == 4
    assert sorted(r["recruitmentSubjectCount"] for r in a["authorizedPartsII"]) == [
        40,
        145,
    ]
    title = a["authorizedPartI"]["trialDetails"]["clinicalTrialIdentifiers"][
        "fullTitle"
    ]
    assert (
        title
        == next(csv.DictReader((here.parent / "screen/roster.csv").open()))["title"]
    )
    for k, v in [
        ("contract_8.pdf", "8"),
        ("contract_11.pdf", "11"),
        ("contract_12.pdf", "12"),
        ("minor.pdf", "4"),
    ]:
        (doc,) = [r for r in ct["documents"] if r["uuid"] in items[k]["url"]]
        assert doc["manualVersion"] == v
    s = json.loads((raw / "NCT03277924").read_text())["protocolSection"]
    assert s["designModule"]["enrollmentInfo"] == {"type": "ACTUAL", "count": 197}
    assert "≥40 kg" in s["descriptionModule"]["briefSummary"]

    def norm(t):
        return " ".join(t.split())

    text = norm(
        BeautifulSoup((raw / "hraproto").read_bytes(), "html.parser")
        .find("main")
        .get_text(" ", strip=True)
    )
    assert all(
        i in text
        for i in (
            title,
            "276789",
            "2016-004040-10",
            "NCT03277924",
            "20/LO/0978",
            "10 Dec 2020",
            "January 2025",
            "Paediatric patients - 25 mg/day orally continuously + nivolumab 240 mg",
        )
    )
    assert not re.search(r"40\s*kg", text)

    def pdf(k):
        return list(
            map(
                norm,
                subprocess.check_output(["pdftotext", "-layout", str(raw / k), "-"])
                .decode()
                .split("\f"),
            )
        )

    eight = pdf("contract_8.pdf")
    eleven = pdf("contract_11.pdf")
    sheet = pdf("minor.pdf")
    assert all(
        "240 mg" in eight[i - 1] and not re.search(r"40\s*kg", eight[i - 1])
        for i in (19, 35)
    )
    assert "Weight ≥40 kg" in eleven[9] and "Weight <40 kg" in eleven[9]
    assert "240 mg de nivolumab" in sheet[1] and "01/07/2021" in sheet[0]
    assert not re.search(r"40\s*kg|3\s*mg/kg", " ".join(sheet), re.IGNORECASE)
    with fitz.open(raw / "contract_12.pdf") as d:
        assert len(d) == 139
        for n in (5, 6, 27, 40, 54, 55):
            pix = d[n - 1].get_pixmap(colorspace=fitz.csGRAY)
            assert min(pix.samples) < 100 and max(pix.samples) > 200
    # The scanned comparison operators require visual review, not OCR.
    pilot = norm(
        BeautifulSoup((raw / "PMC7674086").read_bytes(), "xml").get_text(
            " ", strip=True
        )
    )
    assert all(
        t in pilot
        for t in (
            "three DLTs in six",
            "49",
            "48%",
            "51%",
            "Extraskeletal myxoid chondrosarcoma 0 4",
        )
    )
    assert (
        "four (18%"
        in json.loads((raw / "31331701").read_text())["resultList"]["result"][0][
            "abstractText"
        ]
    )
    assert "42-83" in json.loads((raw / "11513").read_text())["message"]["abstract"]
