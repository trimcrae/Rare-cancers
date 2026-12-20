"""Typeset the interim synthesis brief using the frozen comparison tables."""

from pathlib import Path
from collections import Counter
from html import escape
import csv
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

p = Path(__file__).resolve().parent
fontdir = Path("/usr/share/fonts/truetype/liberation")
for f, name in [("S", "Sans-Regular"), ("B", "Sans-Bold"), ("E", "Serif-Regular")]:
    pdfmetrics.registerFont(TTFont(f, str(fontdir / f"Liberation{name}.ttf")))
pdfmetrics.registerFontFamily("S", normal="S", bold="B")


def rows(f):
    return list(csv.DictReader((p / f).open(encoding="utf-8")))


find = rows("findings.csv")
rs = rows("reports.csv")
rc = {r["record"]: r for r in rs}
assert len(find) == 111 and len(rs) == 85
pdf = canvas.Canvas(str(p / "EMC-brief.pdf"), pagesize=(612, 792), invariant=1)
pdf.setTitle("Which EMC numbers can readers use? | Interim synthesis")
pdf.setAuthor("EMC evidence review | AI-only synthesis")
navy = "#102E40"
teal = "#006963"
ink = "#203B48"
slate = "#445D68"
rust = "#A6422A"
faint = "#E9F4F0"
line = "#CFDFDC"
white = "#FFFFFF"


def rect(x, t, w, h, col):
    pdf.setFillColor(HexColor(col))
    pdf.rect(x, 792 - t - h, w, h, fill=1, stroke=0)


def tx(x, t, s, size=11, f="S", color=ink):
    pdf.setFont(f, size)
    pdf.setFillColor(HexColor(color))
    pdf.drawString(x, 792 - t, s)
    assert x + pdfmetrics.stringWidth(s, f, size) < 594, s


def para(x, t, w, h, s, sz=11.5, lead=15.5, col=ink):
    z = Paragraph(
        s,
        ParagraphStyle(
            "p",
            fontName="S",
            fontSize=sz,
            leading=lead,
            textColor=HexColor(col),
            splitLongWords=0,
        ),
    )
    _, height = z.wrap(w, h)
    if height > h + 0.3:
        raise ValueError((s[:52], height, h))
    z.drawOn(pdf, x, 792 - t - height)


def link(label, url):
    return f'<link href="{escape(url, quote=True)}" color="{teal}"><u>{escape(label)}</u></link>'


def pm(label, num):
    return link(label, f"https://pubmed.ncbi.nlm.nih.gov/{num}/")


def pmc(label, num):
    return link(label, f"https://pmc.ncbi.nlm.nih.gov/articles/PMC{num}/")


def head(n, k, title, sub):
    rect(0, 0, 612, 7, teal)
    tx(
        42,
        36,
        "EMC   /   EVIDENCE REVIEW                                      " + k.upper(),
        9.2,
        "B",
        teal,
    )
    tx(480, 36, "20 DEC 2026", 9.2, "B", slate)
    rect(42, 49, 528, 1, line)
    tx(42, 88, title, 30, "E", navy)
    para(42, 104, 526, 55, sub, 12.3, 16.3, slate)
    rect(42, 748, 528, 1, line)
    tx(
        42,
        767,
        "AI-only interim synthesis     /     Public evidence through 15 December 2026",
        9.6,
        "S",
        slate,
    )
    tx(518, 767, f"0{n}   /   04", 9.6, "B", teal)


def block(t, title, body, height=72):
    tx(42, t, title, 14, "B", navy)
    para(42, t + 10, 525, height, body)


def note(y, h, title, body):
    rect(42, y, 528, h, faint)
    rect(42, y, 3, h, teal)
    tx(56, y + 21, title, 11, "B", teal)
    para(56, y + 29, 501, h - 34, body, 10.9, 14.1)


def end():
    pdf.showPage()


head(
    1,
    "01   /   Central finding",
    "Which EMC numbers can readers use?",
    "In extraskeletal myxoid chondrosarcoma (EMC), two accurate percentages can answer different questions. One of them was used as the historical benchmark in the rationale for a prospective trial.",
)
rect(42, 167, 528, 153, faint)
tx(57, 189, "ONE RETROSPECTIVE SERIES    /    TWO SIX-MONTH OUTCOMES", 9.6, "B", teal)
for x, v, a, b in [
    (57, "25%", "Durable stable disease", "8 of 32 evaluable treatment courses"),
    (
        318,
        "40%",
        "Progression-free survival",
        "Kaplan–Meier estimate, 29 timed courses",
    ),
]:
    tx(x, 239, v, 40, "E", navy)
    tx(x, 263, a, 12.6, "B", navy)
    para(x, 273, 233, 36, b, 11, 14.5)
rect(298, 204, 1, 96, "#BBD9D1")
trial = link(
    "GEIS-52 protocol", "https://euclinicaltrials.eu/ctis-public/view/2024-514776-40-00"
)
block(
    352,
    "The trial protocol quoted 25% for the second question.",
    f"{pmc('Drilon et al.', 2779719)} describe 39 courses in 21 people. Tables 4–5 support the course counts. Figure 3 and the results give the survival estimate. The {trial} uses 25% for six-month progression-free survival in two versions (v8, PDF p. 64 and v12, p. 106). The appropriate cited figure is 40%, a difference of 15 percentage points.",
    82,
)
block(
    463,
    "Why this is the first correction to pursue",
    "The paper had 189 OpenAlex citations. More important, a trial protocol used the disputed number, and at least three reports repeated patient wording for course outcomes. Multiple courses can belong to one person. The data do not give an individual’s chance of benefit.",
    70,
)
block(
    563,
    "Where the evidence stops",
    "The protocol also quotes the 5.2-month median correctly. The record does not show that 25% determined the trial’s separate 50% null hypothesis, changed enrollment or altered treatment. The activity signal survives this check.",
    63,
)
note(
    655,
    76,
    "Suggested correction",
    "In this series, 8 of 32 assessable courses yielded stable disease for at least six months. Six-month progression-free survival was estimated at 40%. Neither measure is a response rate.",
)
end()

head(
    2,
    "02   /   Clinical implications",
    "What changes for a reader?",
    "A single change of time point can reverse a published comparison. Other checks limit the conclusions that can be drawn while leaving the clinical observations intact.",
)
block(
    176,
    "01    The five-year comparison changes direction",
    f"{pm('Brown et al.', 35144048)} compared 43.8% five-year survival in metastatic disease with 71% from {pm('Wagner et al.', 32856598)}. Table 2 gives 71% at one year and 39% at five. The localized comparator also changes, from 96% to 82%.",
    61,
)
rect(42, 251, 528, 56, faint)
tx(56, 274, "43.8 − 71 = −27.2 points", 15, "B", rust)
tx(315, 274, "43.8 − 39 = +4.8 points", 15, "B", teal)
tx(56, 294, "As quoted, different landmarks", 10, "S", slate)
tx(315, 294, "At the same five-year landmark", 10, "S", slate)
para(
    42,
    318,
    522,
    42,
    "Overlapping registry years, different case selection and uncertainty rule out inferring a survival advantage. The claim that this particular comparator was higher falls away.",
    11,
    14.3,
)
block(
    376,
    "02    The response signal survives a contradictory curve",
    f"{pmc('The 2013 Italian series', 3879193)} reports four partial responses among ten evaluable patients. For six-month progression-free survival, the text says 50% and the graph reads near 52%. With 11 common starts, five still at risk and two earlier surgical withdrawals, ordinary Kaplan–Meier survival cannot fall below 5/9 (55.6%). Censoring at surgery retains earlier time. The bound cannot replace the estimate.",
    87,
)
block(
    495,
    "03    Local control and radiation timing are different questions",
    f"{pmc('Bishop et al.', 7771031)} compared eight surgery-only cases with 33 also receiving radiation, including 23 before and ten after surgery. The local-control association survives. The pooled result cannot by itself support the {link('later timing-specific claim', 'https://doi.org/10.52768/2379-1039/2159')} or establish a survival benefit.",
    73,
)
block(
    598,
    "04    Safety information was available",
    f"A {pm('later review', 41630035)} marks common severe toxicities as unreported. The {pm('pazopanib trial', 31331701)} reports grade 3 hypertension in 9/26 and elevations of ALT in 6/26 and AST in 5/26. Counts can overlap. The trial also documents four responses among 22 evaluable patients.",
    65,
)
para(
    42,
    688,
    526,
    45,
    f"The trial has a {pm('published correction', 31579002)}. The precise change remains unresolved. Verify the corrected version before proposing definitive replacement wording.",
    10.6,
    14,
    slate,
)
end()

head(
    3,
    "03   /   Breadth and reach",
    "The cases behind the counts",
    "111 distinct Major findings involve 85 eligible reports. The same report may support several findings. A single finding can span more than one report.",
)
tx(42, 174, "PRIMARY THEME ASSIGNED AFTER REVIEW", 9.5, "B", teal)
for i, (label, n) in enumerate(Counter(x["theme"] for x in find).most_common()):
    y = 202 + i * 24
    tx(42, y, label, 11.3, "S", ink)
    rect(236, y - 8, 275, 8, "#E7EFEE")
    rect(236, y - 8, n * 11, 8, teal if i < 2 else "#759E9C")
    tx(534, y, str(n), 11.5, "B", navy)
para(
    42,
    346,
    525,
    51,
    "The first two themes account for 46 of 111 findings. For example, 26/44 ever metastatic includes people who already had metastases at diagnosis. The same 59% cannot be used as a patient’s postoperative risk.",
    11,
    14.5,
    slate,
)
tx(42, 422, "The four affected reports with at least 100 citations", 14, "B", navy)
for i, (k, label, desc) in enumerate(
    [
        (
            "9781944",
            "Antonescu et al.",
            "Grade and metastatic potential had P = .065. The P = .045 result concerns survival, whose event count also needs clarification.",
        ),
        (
            "18951519",
            "Drilon et al.",
            "The course-versus-patient mix-up reached later reports. The six-month benchmark in a protocol is the clearest actionable use.",
        ),
        (
            "10955458",
            "Oliveira et al.",
            "The survival curve for tumors ≥10 cm extends beyond its last listed death. Avoid extracting that tail. Earlier associations may stand.",
        ),
        (
            "24746215",
            "Agaram et al.",
            "The cited ten-year survival was 88%, versus 69% in this discussion. The source uses 69% for lower-extremity location.",
        ),
    ]
):
    y = 440 + 53 * i
    row = rc["PMID:" + k]
    rect(42, y, 528, 0.65, line)
    para(42, y + 8, 128, 17, pm(label, k), 11, 14)
    tx(42, y + 37, row["citations"] + " citations", 10, "B", slate)
    para(178, y + 6, 390, 46, desc, 10.8, 13.6)
note(
    663,
    69,
    "Citations are a measure of visibility",
    "OpenAlex counts were verified for 77 of 85 affected reports on 20 December. The accompanying workbook separates observed reuse, faithful reporting and unresolved influence.",
)
end()

head(
    4,
    "04   /   Publication plan",
    "One paper and a reusable dataset",
    "Which treatment benchmarks can be used in extraskeletal myxoid chondrosarcoma? A reconstruction of published outcomes and their reuse.",
)
block(
    179,
    "Lead with three comparisons and one control",
    "Start with Drilon and GEIS-52. Show a survival comparison that changes direction, then a chemotherapy curve that cannot be repaired from public evidence. Close with accurate reporting of the course denominator or pazopanib safety data. Keep one takeaway per example.",
    68,
)
block(
    281,
    "Build for the next evidence review",
    "Aim for 3,000–3,500 words, two figures and one practical extraction table. Account for every relevant result, including unchanged findings. Put the complete set of comparisons, assumptions, stable identifiers and reversals in a versioned supplement. Keep laboratory and diagnostic findings searchable without forcing them into a treatment narrative.",
    78,
)
block(
    395,
    "Send the correction to the person who can act on it",
    "Prioritize a protocol clarification for the trial team, a table correction for the survival comparison and a request for aggregate event and censor counts for the Italian curve. Check earlier correspondence first. Use formal journal channels for unresolved, consequential published claims. Avoid mass outreach.",
    73,
)
front = link(
    "Frontiers in Oncology",
    "https://www.frontiersin.org/journals/oncology/sections/bone-and-soft-tissue-cancers/about",
)
bmc = link(
    "BMC Cancer",
    "https://link.springer.com/journal/12885/submission-guidelines/systematic-review",
)
block(
    505,
    "Test fit before investing in a submission",
    f"Consider {front} (Bone and Soft Tissue Cancers) or {bmc} for a clinical scoping review. Confirm AI-only appraisal eligibility, accountable authorship and fees first. A public, versioned correction table with source links can be useful even without journal acceptance.",
    65,
)
note(
    606,
    122,
    "Scope and safeguards",
    "405 of 792 assigned reports had full AI audits. Available-only and access decisions do not constitute full audits. Coverage and citation tracing remain incomplete. No estimate of an error rate, patient harm or treatment superiority follows. Selection and grading evolved after examples were known. Independent AI review shares some failure modes. Before release, finish the priority refresh, check cohort overlap, reconcile notices and document AI use.",
)
end()
pdf.save()
