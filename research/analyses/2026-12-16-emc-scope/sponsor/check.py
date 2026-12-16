"""Check the GEIS-52 calendars. Supply a directory for original files."""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sources = json.loads(Path(__file__).with_name("sources.json").read_text())


def month(offset):
    y, m = divmod(2019 * 12 + 8 + offset, 12)
    return f"{y}-{m + 1:02d}"


assert [month(x) for x in (24, 36, 69, 81)] == [
    "2021-09",
    "2022-09",
    "2025-06",
    "2026-06",
]
print("Stage 2 estimated ends", month(24 + 12), month(69 + 12), "months apart", 69 - 24)
if len(sys.argv) == 1:
    sys.exit(0)

import pymupdf
from lxml import html

root = Path(sys.argv[1])
for name, source in sources.items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == source["sha256"], (
        name
    )


def page(name, number):
    with pymupdf.open(stream=(root / name).read_bytes(), filetype="pdf") as doc:
        return " ".join(doc[number - 1].get_text().split())


def tree(name):
    return html.fromstring((root / name).read_bytes())


def check(s, *phrases):
    for phrase in phrases:
        assert phrase in s, phrase


check(
    page("contract_11.pdf", 2),
    "Stage 2:",
    "September 2019",
    "recruitment period duration: 24 months",
    "Follow-up period: 12 months",
    "Estimated end of study date: September 2022",
)
check(
    page("summary_12.pdf", 1),
    "Etapa 2:",
    "Septiembre 2019",
    "Periodo total de reclutamiento: 69 meses",
    "Periodo de seguimiento: 12 meses",
    "Fecha de fin de estudio estimada: Junio 2026",
)
check(
    page("isg1", 61),
    "Stage 2 of the trial began in September 2019",
    "Spain, Italy, and the United Kingdom",
)
check(
    page("isg1", 66),
    "interim efficacy analyses will be performed for each cohort",
    "final analysis will be performed at the end of the study",
)
check(page("isg1", 67), "last patient completes the last follow-up visit")
(card,) = tree("isg2").xpath("//details[.//a[contains(@href,'NCT03277924')]]")
check(
    " ".join(card.text_content().split()),
    "ImmunoSARC2",
    "Arruolamento: chiuso",
    "23/11/2026",
)
for name, local, phrase in [
    ("it", 24, "LVLS"),
    ("edsp", 40, "prepared for its initial publication"),
]:
    s = " ".join(" ".join(tree(name).xpath("//body//text()")).split())
    check(s[s.index("E.8.8") : s.index("E.8.9")], phrase)
    check(
        s,
        "F.4 Planned number",
        "In the member state " + str(local),
        "In the whole clinical trial 75",
    )


def scan(n):
    with pymupdf.open(root / "v12.pdf") as doc:
        pix = doc[n - 1].get_pixmap(dpi=120, colorspace=pymupdf.csGRAY)
        out = subprocess.run(
            ["tesseract", "stdin", "stdout", "-l", "eng"],
            input=pix.tobytes("png"),
            check=True,
            env=dict(os.environ, OMP_THREAD_LIMIT="1"),
            capture_output=True,
        )
        return " ".join(out.stdout.decode().split())


check(
    scan(19),
    "September 2019",
    "recruitment period duration: 69 months",
    "Estimated end of study date: June 2026",
)
check(
    scan(101),
    "Stage 2 of the trial began in September 2019",
    "estimated recruitment period of 24 months",
    "Version 11",
)
check(
    scan(109),
    "interim efficacy analyses will be performed for each cohort",
    "final analysis will be performed at the end of the study",
    "last patient completes the last follow-up visit",
    "Version 11",
)
print("Verified", len(sources), "hashes, extracted text and scanned passages.")
