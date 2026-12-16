"""Build a one-page summary on how readers should interpret EMC reports."""

import csv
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
base = "https://github.com/trimcrae/Rare-cancers/tree/main/research/analyses/2026-12-16-emc-safety"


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
with (s / "evidence.csv").open() as f:
    rows = {r["id"]: r for r in csv.DictReader(f)}
assert len(rows) == 320
original = rows["nodule-12"]["source"]
assert "34 of 139" in rows["nodule-12"]["test"]
box(0, 0, 612, 8, teal)
txt(
    42,
    39,
    "EMC    /    RESEARCH REVIEW",
    "B",
    10.7,
    teal,
)
txt(442, 39, "16 DECEMBER 2026", "B", 10.7, teal)
txt(42, 85, "What the lung scans actually show", "S", 26)
txt(
    42,
    116,
    "A surgery study included 71 people with soft tissue sarcomas. Five had extraskeletal myxoid chondrosarcoma (EMC). The researchers removed and examined 160 lung nodules. The paper gives us two ways to check what they found.",
    pt=11.3,
    width=520,
    leading=16,
    limit=4,
)
box(36, 175, 540, 204, "#EDF5F3")
txt(50, 201, "Which nodules had poorly defined edges?", "B", 14)
txt(
    50,
    224,
    "The discussion says 52.4% of cancerous nodules had this feature. Table 2 assigns that figure to benign nodules. Each bar shows the share within its own group.",
    width=493,
    limit=3,
)
for y, label, n, d, color in [
    (275, "Cancerous", 34, 139, teal),
    (309, "Benign", 11, 21, ink),
]:
    txt(50, y, label, "B", 10.2)
    box(149, y - 11, 245, 12, "#D5E4E1")
    box(149, y - 11, 245 * n / d, 12, color)
    txt(411, y, f"{n} of {d}", "R", 10.4)
    txt(498, y, f"{n / d:.1%}", "B", 11.6, color)
txt(
    50,
    340,
    "These percentages describe nodules selected for surgery in the full study. They cannot tell someone with EMC how likely a new lung spot is to be cancer.",
    pt=10.4,
    width=495,
    limit=2,
)
txt(42, 411, "Did every patient have a cancerous nodule?", "B", 14)
txt(
    42,
    435,
    "The text says yes. In Figure 2, one of 71 diagrams has only a blue dot, meaning a benign nodule. Look at the sixth drawing in row four. The dots add up to all 139 cancerous and 21 benign nodules, so this could be a placement error.",
    width=520,
    leading=15,
    limit=4,
)
txt(
    42,
    499,
    "The study does not link drawings to diagnoses. We can count five people with EMC. We cannot confirm how many had cancerous nodules.",
    "B",
    10.6,
    teal,
    width=527,
    limit=3,
)
txt(42, 549, "Open the study  ↗", "B", 9.8, teal, link=original)
txt(
    185,
    549,
    "View Figure 2  ↗",
    "B",
    9.8,
    teal,
    link="https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/#jcm-09-01209-f002",
)
txt(332, 549, "Check the counts  ↗", "B", 9.8, teal, link=base + "/nodules")
line(42, 568, 570, 568)
txt(42, 596, "A separate study of 13 people with EMC", "B", 14)
txt(
    42,
    620,
    "Nine had follow-up results. Four had a local recurrence. The paper gives two different time windows, 5–19 months and 2–4 years. Keep the count with its denominator. The timing needs verification before it can inform expectations about recurrence.",
    width=520,
    limit=4,
)
txt(42, 690, "Read the original  ↗", "B", 9.8, teal, link=rows["bleed-43"]["source"])
txt(205, 690, "See the comparison  ↗", "B", 9.8, teal, link=base + "/bleed")
box(0, 720, 612, 72, ink)
txt(
    42,
    744,
    "Working review    /    320 new checks, including results that agree",
    "B",
    10.4,
    white,
)
txt(
    42,
    764,
    "AI-assisted. Independent human review pending. No treatment guidance.",
    "R",
    9.2,
    white,
)
txt(438, 764, "Open the evidence  ↗", "B", 9.1, white, link=base)
c.showPage()
c.save()
with fitz.open(fn) as doc:
    assert len(doc) == 1 and len(doc[0].get_links()) == 6
    assert "24.5%" in doc[0].get_text() and "52.4%" in doc[0].get_text()
