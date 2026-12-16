"""Build a one-page summary with the 12 Table 1 intervals in ascending order."""

import csv
import statistics
import sys
from pathlib import Path

import fitz
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics as ft
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

for k, x in [("B", "Sans-Bold"), ("R", "Sans"), ("S", "Serif")]:
    ft.registerFont(TTFont(k, "/usr/share/fonts/truetype/dejavu/DejaVu" + x + ".ttf"))
fn = sys.argv[1]
c = canvas.Canvas(fn, pagesize=(612, 792))
c.setTitle("Checking EMC evidence | Evidence update, 16 December 2026")
c.setAuthor("Rare-cancers • Working research note")
ink = "#132F41"
teal = "#006C65"
grey = "#445966"
orange = "#8F401D"
white = "#FFFFFF"
base = "https://github.com/trimcrae/Rare-cancers/tree/main/research/analyses/2026-12-16-emc-survival"


def line(x, y, u, v, col="#C4D2D2", w=1):
    c.setStrokeColor(HexColor(col))
    c.setLineWidth(w)
    c.line(x, 792 - y, u, 792 - v)


def box(x, y, w, h, col):
    c.setFillColor(HexColor(col))
    c.rect(x, 792 - y - h, w, h, stroke=0, fill=1)


def txt(x, y, s, f="R", pt=10.5, col=ink, width=526, leading=15, limit=1, link=None):
    a = simpleSplit(s, f, pt, width)
    assert len(a) <= limit, (s, a)
    c.setFont(f, pt)
    c.setFillColor(HexColor(col))
    for i, r in enumerate(a):
        h = 792 - y - leading * i
        c.drawString(x, h, r)
        assert x + ft.stringWidth(r, f, pt) < 579, r
        if link:
            c.linkURL(
                link,
                (x, h - 2, x + ft.stringWidth(r, f, pt), h + pt),
                relative=0,
                thickness=0,
            )


s = Path(__file__).resolve().parent
with (s / "imaging/series.csv").open() as f:
    months = sorted(
        int(x["distant_month"]) for x in csv.DictReader(f) if x["distant_month"]
    )
assert (
    len(months) == 12
    and statistics.median(months) == 7
    and round(statistics.mean(months), 1) == 22.7
    and statistics.median(months[5:]) == 40
)
box(0, 0, 612, 7, teal)
txt(43, 33, "EMC    /    SYSTEMATIC REVIEW IN PROGRESS", "B", 9, teal)
txt(500, 33, "16 DEC 2026", "B", 9, grey)
txt(43, 76, "How to read three EMC studies", "S", 25)
txt(
    43,
    100,
    "Research on extraskeletal myxoid chondrosarcoma   •   Independent human review pending",
    "R",
    10.3,
    grey,
)
box(43, 119, 526, 139, "#FAEEE5")
txt(57, 144, "01    Does apatinib work especially well in EMC?", "B", 13, orange)
txt(
    57,
    166,
    "The study cannot establish this. Only three of the 33 people analyzed had EMC. All 33 received apatinib. A difference between types of cancer could reflect how fast each one typically grows.",
    pt=10.5,
    width=498,
    leading=14,
    limit=3,
)
txt(
    57,
    201,
    "The text calls the finding significant, yet its p-value of 0.08 misses the study’s 0.05 cutoff for selecting factors to analyze further. The graph also allows for no difference.",
    pt=10.4,
    width=498,
    leading=14,
    limit=2,
)
txt(
    57,
    242,
    "Xie, methods and Figure 4    ↗",
    "B",
    9,
    orange,
    link="https://doi.org/10.2147/CMAR.S253201",
)
txt(332, 242, "What the appendix adds    ↗", "B", 9, orange, link=base + "/apatinib")
txt(43, 291, "02    What does “seven months to spread” mean?", "B", 13)
txt(
    43,
    314,
    "Of 13 people in an imaging study, 12 had a recorded time from diagnosis to spread anywhere in the body. Five already had spread at diagnosis. The table leaves one person’s interval blank.",
    pt=10.5,
    limit=2,
)
txt(43, 359, "Months from diagnosis to documented spread, in order", "B", 9.6, grey)
for j, value in enumerate(months):
    x = 43 + j * 44
    box(x, 370, 42, 37, "#E7ECEF" if j < 5 else teal if j in [5, 6] else "#E1F2EF")
    txt(
        x + 21 - ft.stringWidth(str(value), "B", 13) / 2,
        394,
        str(value),
        "B",
        13,
        white if j in [5, 6] else ink,
    )
line(265, 411, 345, 411, teal, 1.6)
line(305, 411, 305, 418, teal, 1.6)
txt(221, 432, "The middle two values are 4 and 10.", "B", 9, teal)
txt(
    43,
    462,
    "The median is halfway between 4 and 10, or seven months. The mean is 22.7 months. Among the seven people whose spread was detected later, the median is 40 months. None of these numbers predicts when lung disease will appear after surgery.",
    pt=10.4,
    leading=14,
    limit=3,
)
txt(
    43,
    519,
    "Kapoor, Table 1    ↗",
    "B",
    9,
    teal,
    link="https://pmc.ncbi.nlm.nih.gov/articles/PMC4110079/",
)
txt(305, 519, "Check all 13 rows    ↗", "B", 9, teal, link=base + "/imaging")
line(43, 535, 569, 535)
txt(43, 562, "03    What happened during cabozantinib treatment?", "B", 13)
txt(
    43,
    585,
    "One person with EMC had a confirmed partial response after ten cycles. Chest scans show improvement. There is no separate score for lung tumors, and 99 cycles on treatment include time before the response began.",
    pt=10.5,
    leading=14,
    limit=3,
)
txt(
    43,
    636,
    "The overall response rate checks out. The trial lists 48 outcomes across several cancers. Six more people had no scan, bringing the total to 54 treated. Six of those 54 responded. Three people with EMC enrolled, but we cannot tell whether all three started treatment.",
    pt=10.4,
    leading=14,
    limit=3,
)
txt(
    43,
    688,
    "O’Sullivan Coyne, Figures 1 and 2    ↗",
    "B",
    9,
    teal,
    link="https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/",
)
txt(
    305,
    688,
    "Trial record and results    ↗",
    "B",
    9,
    teal,
    link="https://clinicaltrials.gov/study/NCT01755195?tab=results",
)
box(43, 704, 526, 41, "#EDF2F5")
txt(
    55,
    721,
    "These are selected AI-assisted readings of public reports. They cannot establish which treatment is best or how often published findings are wrong.",
    pt=9.6,
    width=503,
    leading=13,
    limit=2,
)
txt(43, 768, "Open evidence, sources and limitations    ↗", "B", 9, teal, link=base)
txt(426, 768, "Working note   /   1 of 1", "R", 9, grey)
c.save()
d = fitz.open(fn)
assert len(d) == 1 and len(d[0].get_links()) == 7
