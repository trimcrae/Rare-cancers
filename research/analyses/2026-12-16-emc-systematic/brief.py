"""Generate a three-page public-evidence briefing. Requires ReportLab and DejaVu fonts."""

import csv
import sys
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

here = Path(__file__).resolve().parent
with (here / "evidence.csv").open() as f:
    checks = {r["id"]: r for r in csv.DictReader(f)}
with (here / "bodies/locations.csv").open() as f:
    locations = list(csv.DictReader(f))
assert len(locations) == 1983 and sum(r["explicit"] == "T" for r in locations) == 159
assert (
    "9/22" in checks["additional-direction"]["test"]
    and "10/51" in checks["additional-direction"]["test"]
)
assert "0.0142" in checks["surgicalseries-threshold"]["test"]
assert "four deaths" in checks["biomarkers-labels"]["test"]
fonts = Path("/usr/share/fonts/truetype/dejavu")
for face, name in [
    ("D", "DejaVuSans"),
    ("B", "DejaVuSans-Bold"),
    ("H", "DejaVuSerif-Bold"),
]:
    pdfmetrics.registerFont(TTFont(face, str(fonts / (name + ".ttf"))))
doc = canvas.Canvas(sys.argv[1], pagesize=(612, 792))
doc.setTitle("Which EMC results need correcting?")
doc.setAuthor("Rare-cancers | EMC research")
ink = "#132F43"
muted = "#3B5465"
soft = "#E7F3F0"
accent = "#01685B"
rust = "#9D432C"
pale = "#F8F2E9"
line = "#CADBD9"


def text(x, y, s, size=11, face="D", color=ink, right=False):
    w = pdfmetrics.stringWidth(s, face, size)
    assert x - w >= 32 if right else x + w <= 574, (s, w)
    doc.setFillColor(HexColor(color))
    doc.setFont(face, size)
    doc.drawString(x - w if right else x, 792 - y, s)
    return w


def para(x, y, s, width=512, size=11.2, step=16.2, color=muted):
    words = s.split()
    row = ""
    for word in words:
        tmp = (row + " " + word).strip()
        if pdfmetrics.stringWidth(tmp, "D", size) > width:
            text(x, y, row, size, "D", color)
            row = word
            y += step
        else:
            row = tmp
    text(x, y, row, size, "D", color)
    return y


def box(x, y, w, h, fill):
    doc.setFillColor(HexColor(fill))
    doc.rect(x, 792 - y - h, w, h, fill=1, stroke=0)


def rule(y):
    box(48, y, 516, 0.8, line)


def link(x, y, label, key):
    url = checks[key]["source"] if key in checks else key
    w = text(x, y, label, 9, "B", accent)
    box(x, y + 2, w, 0.55, accent)
    doc.linkURL(url, (x, 792 - y - 4, x + w, 792 - y + 10), relative=0, thickness=0)


def page(n, title):
    text(48, 43, "RARE CANCERS     /     EMC RESEARCH", 9.1, "B", accent)
    text(564, 43, "16 DEC 2026      /      RESEARCH IN PROGRESS", 8.5, "B", muted, True)
    rule(56)
    text(48, 102, title, 24.6, "H")
    rule(749)
    text(
        48,
        766,
        "Public evidence   •   AI analysis awaiting human review   •   No clinical recommendations",
        8.3,
        "D",
        muted,
    )
    text(564, 766, f"{n}  /  3", 9, "B", ink, True)


def section(y, s):
    text(48, y, s, 14.3, "B")


def dot(x, y, fill):
    doc.setFillColor(HexColor(fill))
    doc.circle(x, 792 - y, 6.8, fill=1, stroke=0)


page(1, "Which EMC results need correcting?")
assert (
    para(
        48,
        133,
        "A systematic review in progress examines how studies of extraskeletal myxoid chondrosarcoma (EMC) describe their own patients, calculations and figures. These two examples show what changes when a reader follows the printed words.",
    )
    < 180
)
section(211, "01    Two patients sit exactly on the boundary")
assert (
    para(
        48,
        236,
        "The discussion of a 13-person surgery study says “above 11 cm.” Its analysis includes two tumors measuring exactly 11 cm. Only the inclusive wording reproduces the reported survival comparison.",
    )
    < 283
)
box(48, 294, 516, 112, soft)
for i, (label, count, prob) in enumerate(
    [("At least 11 cm", 6, "P = 0.0142"), ("Above 11 cm", 4, "P = 0.0803")]
):
    y = 324 + i * 32
    text(64, y, label, 11, "B", ink)
    for j in range(6):
        dot(
            206 + j * 21, y - 4, accent if j < 4 else (rust if j < count else "#C1D5D2")
        )
    text(351, y, f"{count} people", 10, "B")
    text(545, y, prob, 11, "B", ink, True)
text(
    64,
    389,
    "Each dot represents one person in the larger group. The two rust dots mark the boundary.",
    9,
    "D",
    muted,
)
assert (
    para(
        48,
        432,
        "Use “at least 11 cm” to describe this analysis. The researchers chose the cutoff using this same small group. The finding cannot establish an individual treatment threshold.",
    )
    < 477
)
link(
    48,
    486,
    "Ulucaköy et al.  /  Tables 1 and 3, Figure 2 and Discussion",
    "surgicalseries-threshold",
)
section(533, "02    The two risk labels point in opposite directions")
assert (
    para(
        48,
        559,
        "A 12-person study derived a molecular risk score. The supplement places four of the five deaths in the higher-scoring half. The main survival figure labels the worse curve “low risk.” The data supplied with the paper reproduce the two score groups.",
    )
    < 606
)
box(48, 613, 516, 64, pale)
assert (
    para(
        62,
        636,
        "Swapping group names leaves the statistical test unchanged. Two calculations reproduced the test. Neither can tell us which published label to replace.",
        480,
        10.6,
        15.6,
        ink,
    )
    < 672
)
link(
    48,
    708,
    "Chaiboonchoe et al.  /  Figure 3B and supplementary Figure S3C",
    "biomarkers-labels",
)
doc.showPage()
page(2, "What can we say about treatment?")
assert (
    para(
        48,
        133,
        "Some findings support a specific correction. Others tell us which statement readers should withhold until more data become public.",
    )
    < 180
)
section(195, "03    Follow-up at surgery")
assert (
    para(
        48,
        220,
        "A chemotherapy study reports four partial responses in ten evaluable patients. Its estimate of how many were alive without progression at six months needs a separate check. Two patients had surgery at month five. Their prior time under observation counts. Stopping follow-up at surgery cannot by itself cause the drop shown then in the curve.",
    )
    < 280
)
assert (
    para(
        48,
        310,
        "Deleting both patients entirely also fails to reproduce the published results. Withhold a revised rate until the event dates and analysis rules can be reconciled.",
    )
    < 358
)
link(48, 363, "Stacchiotti et al.  /  Methods, Table 2 and Figure 2", "surgery-pfs")
rule(383)
section(414, "04    One scan, two drug descriptions")
assert (
    para(
        48,
        439,
        "The same paper describes Figure 1 as doxorubicin alone in the text and epirubicin plus ifosfamide in the caption. The submitted scan confirms timing only. Do not use this image to credit either regimen. The overall responses also cannot tell us how much lung tumors shrank.",
    )
    < 508
)
link(48, 513, "Stacchiotti et al.  /  Figure 1, text and caption", "surgery-image")
rule(532)
section(564, "05    A treatment comparison changes direction")
assert (
    para(
        48,
        587,
        "A later paper says postoperative radiation was associated with fewer distant recurrences. Its source pooled radiation before, during and after surgery. It observed distant recurrence in 9 of 22 with surgery and radiation versus 10 of 51 with surgery alone.",
    )
    < 643
)
assert (
    para(
        48,
        666,
        "The original authors suspected that people with more aggressive tumors were selected for radiation. This comparison cannot show whether radiation helped or harmed patients.",
    )
    < 712
)
link(48, 728, "Gao et al.  /  Discussion, reference 20", "additional-direction")
link(315, 728, "Drilon et al.  /  Table 2, distant recurrence", "additional-total")
doc.showPage()
page(3, "What belongs in the review?")
assert (
    para(
        48,
        133,
        "The review covers original clinical and laboratory research, then checks what later papers actually said about those findings. Published corrections, archive defects and unanswered questions are tracked separately.",
    )
    < 178
)
section(208, "06    Keep the denominator and the outcome together")
assert (
    para(
        48,
        233,
        "An apatinib study prints 11 of 33 alongside 39.3%. The percentage matches 11 of the 28 people who stopped treatment. The authors attributed those stops to severe toxicity or deterioration. The study included five diagnoses and cannot establish a severe side-effect rate for the three people labeled as having EMC.",
    )
    < 307
)
link(48, 325, "Xie et al.  /  Abstract and Results before Table 1", "pairs-03")
section(368, "07    Watching a patient and measuring progression differ")
assert (
    para(
        48,
        393,
        "One paper treats 8.5 months as the median time without progression on sunitinib. The original paper gives 8.5 months of follow-up. Its median time without progression had yet to be reached.",
    )
    < 439
)
link(48, 465, "Masunaga et al.  /  Discussion", "registry-ref36")
link(
    304,
    465,
    "Stacchiotti et al.  /  Original sunitinib results",
    "https://pubmed.ncbi.nlm.nih.gov/24703573/",
)
box(48, 497, 516, 181, soft)
text(64, 524, "Where the search stands", 14, "B", ink)
assert (
    para(
        64,
        550,
        "The initial inventory contains 2,930 candidate records after matching identifiers. Of 1,625 articles with usable machine-readable bodies in the PMC search, 159 named the disease only in a table or its accompanying text.",
        475,
        10.65,
        15.9,
    )
    < 590
)
assert (
    para(
        64,
        616,
        "Many records will prove unrelated or overlapping. The examples were chosen for checking and cannot tell us how common errors are. The next steps are full-text screening, review of the underlying studies and independent human verification.",
        475,
        10.65,
        15.9,
    )
    < 675
)
link(
    48,
    715,
    "Open the review, evidence table, screening files and verification scripts",
    "https://github.com/trimcrae/Rare-cancers/tree/main/research/analyses/2026-12-16-emc-systematic",
)
doc.showPage()
doc.save()
