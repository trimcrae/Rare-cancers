"""Check Parsai's mixed-cohort totals and what they can identify."""

import hashlib
import json
import sys
from itertools import combinations
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def norm(x):
    return " ".join(x.split())


def report(raw):
    from pymupdf import open as open_pdf

    paper = ET.parse(raw / "PMC7718495ep")
    abstract = norm(" ".join(paper.find(".//abstract").itertext()))
    body = norm(" ".join(paper.find(".//body").itertext()))
    table = [
        norm(" ".join(r.itertext()))
        for r in paper.findall(".//table-wrap")[1].findall(".//tr")
    ]
    assert table[4:8] == [
        "Extremity 14",
        "Upper extremity 4",
        "Lower extremity 10",
        "Trunk 2",
    ]
    assert [r for r in table if "chondrosarcoma" in r] == [
        "Extraskeletal myxoid chondrosarcoma 1"
    ]
    assert "Metastatic at diagnosis 4" in table
    assert (
        "lower extremity, 4 in the upper extremity" in abstract
        and "1.7-33.2" in abstract
    )
    assert "upper extremity, 4 lower extremity" in body and "1.7-32.0" in body
    for s in [
        "every 3 to 6 months",
        "2 out of 16 patients died",
        "Both of these patients had metastatic disease",
        "Local failure was assessed radiographically on surveillance MRI",
        "13 patients with >3 months",
        "within 7 days",
    ]:
        assert s in body, s
    with open_pdf(raw / "PMC7718495pdf", filetype="pdf") as pdf:
        for i, keys in [
            (
                0,
                [
                    "lower extremity, 4 in the upper extremity",
                    "1.7-33.2",
                    "shared upon request",
                ],
            ),
            (
                2,
                [
                    "upper extremity, 4 lower extremity",
                    "1.7-32.0",
                    "2 out of 16 patients died",
                ],
            ),
            (3, ["Upper extremity 4 Lower extremity 10 Trunk 2"]),
        ]:
            page = norm(pdf[i].get_text())
            for k in keys:
                assert k in page, k
    with ZipFile(raw / "mmc1.docx") as f:
        paragraphs = [
            norm("".join(t.text or "" for t in p.findall(".//{*}t")))
            for p in ET.fromstring(f.read("word/document.xml")).findall(".//{*}p")
        ]
    patients = [p for p in paragraphs if p.startswith("Patient #")]
    assert len(patients) == 4
    for p, words in zip(
        patients,
        [
            ["dedifferentiated liposarcoma", "Six weeks"],
            ["Ewing-like sarcoma", "Two weeks"],
            [
                "myxoid chondrosarcoma",
                "pulmonary metastases at the time of diagnosis",
                "until imaging-proven disease progression",
                "progression of pulmonary metastatic disease 8 months after local therapy",
            ],
            ["myxoid liposarcoma", "has not received systemic therapy"],
        ],
        strict=True,
    ):
        for w in words:
            assert w in p, w
    assert (
        patients[2].endswith("sunitinib.")
        and sum("sunitinib" in p for p in patients) == 1
    )


if __name__ == "__main__":
    info = json.loads(Path("sources.json").read_text())
    for group in ("abstract", "results", "table"):
        assert sum(info[group]) == 16
    assert info["abstract"] == info["table"] == [4, 10, 2]
    assert info["results"] == [10, 4, 2]
    assert info["maxima"] == [33.2, 32.0]
    pairs = list(combinations(range(1, 5), 2))
    assert len(pairs) == 6 and {3 in pair for pair in pairs} == {True, False}
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        for k, m in info["receipts"].items():
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"]
        report(raw)
    print(
        "Both vital statuses possible from totals alone. No patient-specific post-drug follow-up."
    )
