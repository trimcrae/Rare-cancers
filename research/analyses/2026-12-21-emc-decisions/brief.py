"""Build the linked decision brief with ReportLab and verify page content with PyMuPDF."""

import csv
from fractions import Fraction
from pathlib import Path
from xml.sax.saxutils import escape

import fitz
from reportlab.lib.colors import HexColor as color
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

D = Path(__file__).resolve().parent
F = D / "EMC-brief.pdf"
for key, font in [
    ("Body", "open-sans/OpenSans-Regular"),
    ("Bold", "open-sans/OpenSans-Bold"),
    ("Title", "noto/NotoSerif-Bold"),
]:
    fm.registerFont(TTFont(key, "/usr/share/fonts/truetype/" + font + ".ttf"))
fm.registerFontFamily("Body", normal="Body", bold="Bold")
W, H = 465, 760
L = 31
A = W - 2 * L
INK = "#102F43"
TEXT = "#1A3545"
MUTED = "#476271"
TEAL = "#006F65"
PALE = "#E2F3EE"
LINK = "#125F89"
c = Canvas(str(F), pagesize=(W, H), invariant=1)
c.setTitle("Which EMC findings change a treatment or research decision?")
c.setAuthor("EMC evidence review")


def text(x, y, s, size=11, font="Body", fill=TEXT):
    c.setFillColor(color(fill))
    c.setFont(font, size)
    c.drawString(x, H - y, s)


def box(y, h, bg, x=L, w=A):
    c.setFillColor(color(bg))
    c.rect(x, H - y - h, w, h, fill=1, stroke=0)


def p(s, size=12, leading=17, after=9, font="Body", col=TEXT, pad=0, bg=None):
    global y
    t = Paragraph(
        s,
        ParagraphStyle(
            "P", fontName=font, fontSize=size, leading=leading, textColor=color(col)
        ),
    )
    _, h = t.wrap(A - 2 * pad, 900)
    if bg:
        box(y, h + 2 * pad, bg)
    t.drawOn(c, L + pad, H - y - pad - h)
    y += h + after + 2 * pad


def start(num, name, title):
    global y
    c.bookmarkPage(str(num))
    c.addOutlineEntry(title, str(num))
    box(0, 5, TEAL, 0, W)
    text(L, 31, "EMC     /     " + name.upper(), 9, "Bold", TEAL)
    text(W - 74, 31, f"{num:02}   /   06", 9, "Bold", MUTED)
    y = 45
    p(title, 21, 26, 14, "Title", INK)


def finish():
    print("Content ends", round(y), "of 720")
    assert y < 720
    box(H - 35, 1, "#B6CAD0")
    text(L, H - 16, "21 DEC 2026     /     AI EVIDENCE REVIEW", 8, "Bold", MUTED)
    text(281, H - 16, "Public sources linked in blue", 9, "Body", LINK)
    c.showPage()


def topic(t):
    global y
    y += 6
    p(t, 13.1, 17.5, 4, "Bold", INK)


def call(s):
    p(s, 11.5, 16.5, 10, "Body", INK, 11, PALE)


def links(*lst):
    s = "   ·   ".join(
        '<link href="'
        + escape(url)
        + '" color="'
        + LINK
        + '"><u>'
        + escape(label)
        + "</u></link>"
        for label, url in lst
    )
    p(s, 10.6, 15, 9, "Body", LINK)


def cite(k):
    return "https://pubmed.ncbi.nlm.nih.gov/" + str(k) + "/"


def pmc(k):
    return "https://pmc.ncbi.nlm.nih.gov/articles/PMC" + str(k) + "/"


def doi(k):
    return "https://doi.org/" + k


def ct(k):
    return "https://clinicaltrials.gov/study/NCT" + k


def table(cells, widths):
    global y
    assert sum(widths) == A
    for i, line in enumerate(cells):
        box(y, 25, INK if i == 0 else (PALE if i % 2 else "#F0F5F7"))
        x = L
        for j, v in enumerate(line):
            f = "Bold" if j == 0 or i == 0 else "Body"
            v = str(v)
            size = 10 if i == 0 else 11
            assert fm.stringWidth(v, f, size) < widths[j] - 10, v
            text(x + 7, y + 16.8, v, size, f, ("#FFFFFF" if i == 0 else INK))
            x += widths[j]
        y += 25
    y += 10


dey = doi("10.5603/ocp.114539")
hindi = doi("10.1200/JCO.2025.43.16_suppl.11513")
geis = "https://euclinicaltrials.eu/ctis-public/view/2024-514776-40-00"
start(1, "Evidence synthesis", "Which EMC findings change a decision?")
p(
    "Extraskeletal myxoid chondrosarcoma  /  For sarcoma teams and investigators",
    10.5,
    14,
    12,
    "Bold",
    MUTED,
)
call(
    "<b>The clearest changes concern which evidence to use.</b> One trial excludes the relevant sarcoma class. Archived specimens can yield useful fusion results. A published trial rule needs recalculation before reuse."
)
topic("For physicians   /   pages 2–3")
p(
    "Check the trial population, specimen eligibility and original safety instructions. The evidence reviewed does not establish a different preferred drug, a wider operation or a preferred order for radiation and surgery."
)
topic("For researchers   /   pages 3–5")
p(
    "Before using a published result to select a population or advance a combination, check what the test actually measured. Prior exposure to one drug class can conceal previous treatment with other drugs."
)
topic("How much was used downstream?   /   page 6")
p(
    "The 15-year survival figure appears in 23 later reports. We found no verified instance in which correcting any of the 111 claims demonstrably changed treatment, enrollment or drug development. Tracing was incomplete."
)
topic("How to read the review")
p(
    "The 111 findings come from 85 eligible reports, 59 fully and 26 partly audited. The Major label concerns an inference in a source. It does not measure harm or adoption. We weighed the decision, size of the change, documented reuse and certainty separately.",
    11,
    15,
    7,
)
p(
    "Retrospective AI assessment of an existing multilingual catalogue through 15 December 2026. No prevalence estimate, individual treatment advice or new severity grading. See the workbook for every decision and source check.",
    10.5,
    14.5,
    2,
    "Body",
    MUTED,
)
finish()

start(2, "Clinical practice", "Which trial and treatment details can a team rely on?")
topic("Cabozantinib   /   correct the trial population")
p(
    "A review calls NCT04551430 EMC-focused. Its registry excludes translocation-driven sarcomas except alveolar soft part sarcoma. The review also describes a different study, NCT05836571, that explicitly allows EMC among four diagnoses."
)
call(
    "Remove the first study from EMC-specific comparisons. Check the second for actual enrollment and results before attributing an effect to EMC. Eligibility alone supplies neither."
)
links(
    ("Dey, pp. 8–9", dey),
    ("NCT04551430", ct("04551430")),
    ("NCT05836571", ct("05836571")),
)
topic("Safety   /   return to the original instructions")
p(
    "A case series says European guidance gives no repeat heart-scan interval for trabectedin. The 2020 decision already specified left ventricular ejection fraction at baseline and every two to three months until discontinuation. The stopping language also differs. Check the full applicable label."
)
links(
    ("Case series, Discussion", pmc(9830299)),
    (
        "European product information, §4.4",
        "https://www.ema.europa.eu/en/documents/product-information/yondelis-epar-product-information_en.pdf",
    ),
)
p(
    "A review gives two intra-arterial cisplatin doses in mg/m². Honda reports 120 then 100 mg total per course, with no body surface area for conversion. Do not use these case doses to prescribe."
)
links(("Review, §7", pmc(12504171)), ("Honda, treatment and Figure 5", cite(36720511)))
p(
    "A second review marks severe pazopanib toxicity unreported. The trial abstract reports grade 3 hypertension in 9/26 and two liver enzyme elevations in 6/26 and 5/26. Counts can overlap. The correction’s scope remains unresolved.",
    11,
    15,
    5,
)
links(
    ("Review, Table 5", pmc(12955024)),
    ("Trial abstract", cite(31331701)),
    ("Correction notice", cite(31579002)),
)
finish()

start(
    3,
    "Clinical and research eligibility",
    "Which specimens and models count as evidence?",
)
topic("Keep the archive open")
p(
    "One review restricts fusion transcript testing to fresh or frozen tissue. Okamoto reported positives in 15 of 18 archival paraffin specimens. Benini found a lower yield in fixed tissue."
)
table(
    [
        ["Benini, Table 1", "Positive", "Negative", "Failed", "Insufficient"],
        ["Fixed, n = 12", "5", "2", "4", "1"],
        ["Frozen, n = 30", "29", "1", "0", "0"],
    ],
    [120, 69, 70, 57, 87],
)
p(
    "Of eight cases described as negative, five lacked interpretable results. Report 34/42 overall and 34/37 among interpretable tests. Neither ratio is a general sensitivity estimate. The study already encourages complementary testing.",
    11.4,
    16,
    7,
)
links(
    ("Review, §4", pmc(12504171)),
    ("Okamoto", cite(11679947)),
    ("Benini", cite(24508382)),
)
call(
    "Check whether the laboratory has validated its assay for the specimen. Keep failure separate from a negative result. Require evidence for the specific partner if study entry depends on that fusion."
)
topic("A gene break leaves its partner uncertain")
p(
    "Benini reports 23 EWSR1–NR4A3 transcripts. Counting eight more cases with EWSR1 breaks as the same transcript would overstate confirmation. Flucke’s case 11 had an EWSR1 break and a TAF15–NR4A3 transcript."
)
links(("Flucke, Table 4", pmc(3371325)), ("Benini, pp. 321–322", cite(24508382)))
topic("Check the supposed external validation group")
p(
    "A biomarker paper uses 19 presumed EMC samples. GSE6481 lists 19 myxoid liposarcomas and no EMC. A wrong accession remains possible. Withhold that comparison pending sample IDs. The authors already acknowledge overfitting.",
    11.4,
    16,
    6,
)
links(
    ("Biomarkers, Figure S6B", pmc(13374579)),
    (
        "GSE6481 sample list",
        "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6481",
    ),
)
finish()

start(4, "Trial design", "Which result would change the trial decision?")
p(
    "GEIS-52 tested sunitinib plus nivolumab in advanced EMC. The trial asked whether activity warranted further study. Its six-month endpoint was survival without progression."
)
topic("A one-person difference at the interim review")
p(
    "The written rule continues at 13 successes among 20 and passes at 15 among 22. With only two places left, reaching 15 already requires at least 13 in the first 20. The interim rule can save enrollment but removes no final successes."
)
with (D / "thresholds.csv").open() as f:
    rules = list(csv.DictReader(f))
table(
    [["Rule", "Interim", "Final", "At 50%", "At 80%"]]
    + [
        [
            a["rule"],
            a["interim_required"] + "/20",
            "15/22",
            f"{float(a['null_pct']):.2f}%",
            f"{float(a['power_pct']):.2f}%",
        ]
        for a in [rules[0], rules[7]]
    ],
    [115, 74, 63, 75, 76],
)
p(
    "Last columns give the chance of passing at a true success rate of 50% or 80%. Assume independent, fully classified binary outcomes and binding stopping. The stated targets are at most 5% and at least 90%, respectively.",
    10.6,
    15,
    9,
    "Body",
    MUTED,
)
call(
    "<b>Ask for the actual interim count and the analysis plan.</b> The only passing path removed by the hypothetical rule is 13 of 20 followed by two successes. The abstract reports 16 of 23 evaluable among 24 enrolled. It does not identify the two decision sets."
)
links(
    ("EU protocol v8, p. 64", geis),
    ("US registry", ct("03277924")),
    ("Hindi, abstract 11513", hindi),
)
topic("The stricter rule still cannot rank therapies")
p(
    "In the pazopanib appendix, 17 of the plotted 23 remained at risk at month ten. With continuous observation and matching definitions, any 20 include at least 14 six-month successes and any 22 at least 16. Both rules would pass. Counting three unplotted starters as failures can break that guarantee. Eligibility differs and the correction’s scope is open.",
    11.3,
    15.8,
    7,
)
links(
    (
        "Pazopanib, Figure 1C",
        "https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf#page=6",
    ),
    ("Trial", cite(31331701)),
    ("Correction", cite(31579002)),
)
finish()

start(5, "Treatment sequencing", "Does the comparison support first-line use?")
p(
    "The investigators suggested an advantage in earlier lines. A later review says the data support upfront use. The observed comparison separates previous antiangiogenic therapy from no previous antiangiogenic therapy."
)
links(("Hindi, Results and Conclusions", hindi), ("Dey, p. 8, ref. 61", dey))
call(
    "Six of 23 evaluable participants had received an antiangiogenic. That leaves 17 who had not. Only 13 of all 24 enrollees had received no prior treatment. With consistent definitions, at least four of the 17 had received other treatment."
)
topic("Synthetic example   /   no patient records")
p(
    "Keep event times, withdrawals and the antiangiogenic groups fixed. Suppose 12 of the 23 evaluable participants had no prior treatment. Exchange which of two people in the group of 17 had received another therapy. The first-line comparison changes direction."
)
with (D / "synthetic.csv").open() as f:
    syn = list(csv.DictReader(f))


def pair(a):
    return " vs ".join(
        f"{float(Fraction(a[k]) * 100):.1f}%" for k in ("no_prior_KM", "any_prior_KM")
    )


table(
    [["Illustration", "6-month PFS", "12-month overall survival"]]
    + [[syn[i]["illustration"], pair(syn[i]), pair(syn[i + 2])] for i in [4, 5]],
    [104, 125, 174],
)
p(
    "Each cell shows no prior treatment versus any prior treatment. PFS means progression-free survival. These Kaplan–Meier examples reproduce selected aggregate results, including 77% at six months. The crude fractions do not reverse in this example. The workbook also checks 13 untreated among 23.",
    10.7,
    15.3,
    10,
    "Body",
    MUTED,
)
topic("What to request before drawing a conclusion")
p(
    "Separate no prior treatment, prior treatment of other classes only, and prior antiangiogenic therapy. Report follow-up, withdrawals, outcomes and baseline risk in each. “Upfront” may simply mean before another antiangiogenic. Even a confirmed association would leave treatment selection and the added effect of nivolumab unresolved.",
    11.5,
    16.3,
    5,
)
finish()

start(6, "Clinical inference and development", "Which conclusions survive correction?")
topic("Chemotherapy   /   occasional responses survive")
p(
    "Drilon observed no objective responses in 32 assessable courses. The Italian anthracycline series recorded four partial responses in ten assessable patients. That rules out absolute nonresponse. It supplies no reliable general response rate or evidence of routine benefit after surgery.",
    11.6,
    16.3,
    6,
)
links(
    ("Drilon, Tables 4–5", pmc(2779719)),
    ("Anthracycline series, Table 2", pmc(3879193)),
)
topic("Local therapy   /   preserve the right comparison")
p(
    "Brown found an association for surgery versus none. Operation categories gave P = .303 and margins were unavailable. Bishop reports favorable local control in both radiation timing groups. The pooled comparison involves only five local failures. Neither result establishes the best width or timing.",
    11.6,
    16.3,
    6,
)
links(
    ("Brown", cite(35144048)),
    ("Later surgical claim", cite(40831041)),
    ("Bishop, Table 2", pmc(7771031)),
)
topic("Combinations   /   keep the evidence separate")
p(
    "A later study repeats an interpretation of synergy after trabectedin and radiation in one case. Radiation alone could explain the local response. Separately, carfilzomib combinations scored as synergistic in one EMC model and additive in the other. One donor per fusion partner leaves the cause unresolved. The detailed results already show this distinction.",
    11.6,
    16.3,
    6,
)
links(
    ("Clinical case", doi("10.4172/clinical-practice.1000433")),
    ("Later interpretation, ref. 24", pmc(7308468)),
    ("Cell models, Fig. 6", pmc(9813045)),
)
topic("Reach   /   what to do with the original shortlist")
p(
    "GEIS-52 cites 25% for six-month progression-free survival. Drilon gives 40%. We found no link to the trial’s 50% design assumption. Brown’s historical survival comparison reverses after matching years. Drilon’s disputed 58% at 15 years remains unresolved despite its wide reuse. Keep these as focused source corrections.",
    11.5,
    16,
    6,
)
links(
    ("GEIS-52", geis),
    ("Drilon, Figures 2D and 3", pmc(2779719)),
    ("Wagner, Table 2", cite(32856598)),
)
call(
    "Hold the broad paper. The most useful next evidence is the actual cohort decision record, followed by the treatment-line breakdown."
)
finish()
c.save()
with fitz.open(F) as pdf:
    assert len(pdf) == 6 and all(len(pg.get_links()) >= 2 for pg in list(pdf)[1:])
    for pg in pdf:
        assert all(w[0] >= 0 and w[2] <= W for w in pg.get_text("words"))
    print(
        "Verified",
        len(pdf),
        "pages and",
        sum(len(pg.get_links()) for pg in pdf),
        "link annotations",
    )
