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
base = "https://github.com/trimcrae/Rare-cancers/tree/main/research/analyses/2026-12-16-emc-diagnosis"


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
with (s / "eleven/mayo.csv").open() as f:
    cases = list(csv.DictReader(f))
with (s / "eleven/tests.csv").open() as f:
    tests = {r["factor"]: r for r in csv.DictReader(f)}
with (s / "reports.csv").open() as f:
    sources = {r["key"]: r["link"] for r in csv.DictReader(f)}
with (s / "evidence.csv").open() as f:
    assert len(list(csv.DictReader(f))) == 254
assert len(cases) == 23
boundary = [r for r in cases if float(r["size_cm"]) == 10]
assert len(boundary) == 4 and sum(int(r["death"]) for r in boundary) == 2

box(0, 0, 612, 8, teal)
txt(42, 39, "EMC   /   RESEARCH NOTE    •    16 DECEMBER 2026", "B", 10, teal)
txt(41, 79, "Four patients on the dividing line", "S", 26)
txt(
    42,
    106,
    "A small change in wording moves four of 23 people between groups in a study of extraskeletal myxoid chondrosarcoma (EMC). Two of the four died of disease. Several later papers changed the threshold.",
    pt=11,
    leading=16,
    limit=3,
)
box(42, 161, 528, 27, ink)
for x, h in zip(
    [54, 211, 314, 429],
    ["Size threshold", "Patients", "Deaths", "Survival test (p)"],
    strict=True,
):
    txt(x, 179, h, "B", 10, white)
for i, (key, name) in enumerate(
    [("large", "At least 10 cm"), ("strict", "Over 10 cm")]
):
    group = [r for r in cases if float(r["size_cm"]) > 10 or (i == 0 and r in boundary)]
    box(42, 188 + i * 31, 528, 31, ["#E2F2EE", "#F5F7F7"][i])
    for x, item in zip(
        [54, 211, 314, 429],
        [
            name,
            str(len(group)),
            str(sum(int(r["death"]) for r in group)),
            f"{float(tests[key]['os']):.3f}",
        ],
        strict=True,
    ):
        txt(x, 208 + 31 * i, item, "B" if x == 54 else "R", 11)
txt(
    42,
    268,
    "Recalculated from Oliveira et al., Table 2. The test compares overall survival between size groups.",
    "R",
    9.1,
    grey,
)
txt(
    42,
    291,
    "The paper includes tumors exactly 10 cm and reports p = 0.033. We get a different result from its table. Its graph follows a large-tumor patient for about 23½ years, yet the table’s only person followed that long had a 9 cm tumor. The records need checking before anyone uses this cutoff to predict survival.",
    pt=10.6,
    limit=4,
    leading=15,
)
txt(
    42,
    357,
    "Check Table 2, Table 4 and Figure 6A  ↗",
    "B",
    9.8,
    teal,
    link=sources["10.1038/modpathol.3880161"],
)
txt(351, 357, "See the reconstruction  ↗", "B", 9.8, teal, link=base + "/figures")
line(42, 376, 570, 376)
for i, (head, body, doi, label) in enumerate(
    [
        (
            "When did radiation happen?",
            "A review of rare tumors in the head reports one recurrence in four people given radiation after surgery. The table puts radiation before surgery for the only recurrence that fits the count. Older sources disagree. The table cannot establish that one treatment worked better.",
            "10.12998/wjcc.v10.i13.4301",
            "Zhu et al.   /   Table 1",
        ),
        (
            "What does the registry actually count?",
            "Of 164 EMC records assessed for distant spread at diagnosis, 25 showed spread and 23 involved the lungs. In a separate analysis of 99, seven had cancer in their lymph nodes. These numbers cannot predict the chance of future spread.",
            "10.3389/fonc.2022.890040",
            "Liu et al.   /   Table 1 and supplements",
        ),
        (
            "Which samples belong to the study?",
            "The journal link leads to 363 salivary gland tumors. The author manuscript points to GSE279837, matching all 30 study samples. The paper’s table and genetic results support case 21 for EMC. One supplement instead names case 16.",
            "10.1007/s00428-024-03977-4",
            "Malik et al.   /   Table 1 and data statement",
        ),
    ]
):
    y = 401 + 109 * i
    txt(42, y, head, "B", 13, ink)
    txt(42, y + 21, body, limit=4, leading=14)
    txt(42, y + 81, label + "  ↗", "B", 9.2, teal, link=sources[doi])
    if i < 2:
        line(42, y + 92, 570, y + 92)
box(0, 720, 612, 72, ink)
txt(
    42,
    744,
    "Working review    /    254 new checks, including results that agree",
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
    assert "GSE279837" in doc[0].get_text()
