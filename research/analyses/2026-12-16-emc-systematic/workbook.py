"""Produce a sortable workbook and blank human review log from the frozen tables."""

import csv
import sys
import textwrap
from collections import Counter
from pathlib import Path

import xlsxwriter

root = Path(__file__).resolve().parent


def data(name):
    with (root / name).open() as f:
        return list(csv.DictReader(f))


reports = data("evidence.csv")
prompts = data("priorities.csv")
checks = {x["id"]: x for x in reports}
states = {
    "compatible": "Agrees",
    "conflict_as_printed": "Printed conflict",
    "conditional": "Conditional",
    "unresolved": "Unresolved",
    "publicly_corrected": "Public correction",
}
base = "https://github.com/trimcrae/Rare-cancers/tree/main/research/analyses/2026-12-16-emc-systematic"
book = xlsxwriter.Workbook(
    sys.argv[1], {"strings_to_formulas": False, "strings_to_urls": False}
)
book.set_properties(
    {"title": "EMC evidence and proposed corrections", "author": "Rare-cancers"}
)


def fmt(**kw):
    return book.add_format(
        {"font_name": "Calibri", "font_size": 11, "valign": "vcenter", **kw}
    )


title = fmt(bold=True, bg_color="#163346", font_color="#FFFFFF", font_size=16, indent=1)
info = fmt(bg_color="#E6F1ED", font_color="#144B45", text_wrap=True, indent=1)
head = fmt(bold=True, bg_color="#196657", font_color="white", text_wrap=True, indent=1)
links = fmt(font_color="#005988", underline=1, bold=True, align="center")
stripe = [
    fmt(bg_color=k, font_color="#173449", text_wrap=True, indent=1)
    for k in ["#FFFFFF", "#F1F6F7"]
]
status = {
    s: fmt(bold=True, text_wrap=True, align="center", font_color="#172E41", bg_color=c)
    for s, c in zip(
        states.values(),
        ["#D9F1E7", "#FFDACA", "#FFF0CB", "#E5EAF1", "#D9E8FA"],
        strict=True,
    )
}


def sheet(name, heading, note, cols, widths, rows, freeze=1):
    sh = book.add_worksheet(name)
    sh.hide_gridlines(2)
    sh.set_zoom(85)
    sh.freeze_panes(3, freeze)
    sh.set_tab_color("#146758")
    sh.set_landscape()
    sh.fit_to_pages(1, 0)
    sh.repeat_rows(0, 2)
    sh.set_row(0, 38)
    sh.set_row(1, 36)
    sh.set_row(2, 32)
    sh.merge_range(0, 0, 0, len(cols) - 1, heading, title)
    sh.merge_range(1, 0, 1, len(cols) - 1, note, info)
    for i, (col, width) in enumerate(zip(cols, widths, strict=True)):
        sh.set_column(i, i, width)
        sh.write_string(2, i, col, head)
    for j, row in enumerate(rows, 3):
        assert len(row) == len(cols)
        lines = 2
        for i, v in enumerate(row):
            if isinstance(v, tuple):
                sh.write_url(j, i, v[0], links, v[1])
            else:
                sh.write_string(j, i, v, status.get(v, stripe[j % 2]))
                lines = max(lines, len(textwrap.wrap(v, int((widths[i] - 3) * 0.92))))
        sh.set_row(j, 18 * lines + 15)
    sh.autofilter(2, 0, len(rows) + 2, len(cols) - 1)
    return sh


qrows = []
for q in prompts:
    x = checks[q["id"]]
    qrows.append(
        [
            q["topic"],
            (x["source"], "Open"),
            x["locator"],
            q["independent_question"],
            "",
            "",
            "",
            x["id"],
        ]
    )
q = sheet(
    "Verify first",
    "EMC     /     Independent verification     •     16 December 2026",
    "Start with the original source. Record your reading before opening the AI checks. Empty fields mean human review is pending. Keep completed reviewer notes private.",
    [
        "Question",
        "Paper",
        "Location",
        "What to verify",
        "Your reading",
        "Decision",
        "Evidence or limits",
        "Check ID",
    ],
    [32, 12, 31, 56, 42, 22, 35, 28],
    qrows,
)
q.data_validation(
    3,
    5,
    len(qrows) + 2,
    5,
    {"validate": "list", "source": ["Agree", "Revise", "Disagree", "Cannot assess"]},
)


def checkrow(x):
    return [
        x["id"],
        states[x["status"]],
        (x["source"], "Paper"),
        x["reported"],
        x["reader_guidance"],
        x["test"],
        x["locator"],
        (base + "/" + x["section"], "Notes"),
        x["domain"],
        x["stream"].replace("_", " "),
        x["context"],
        x["root"],
        x["report"],
    ]


summary = Counter(x["status"] for x in reports)
sheet(
    "Evidence",
    "EMC     /     What the original sources support",
    f"{len(reports)} checks on {len({r['record'] for r in reports})} report keys, including {summary['compatible']} compatible results. Multiple rows can concern one issue. All readings are AI checks. Printed conflicts and conditional findings require human review.",
    [
        "Check ID",
        "Status",
        "Source",
        "What was reported",
        "What a reader can use",
        "How it was checked",
        "Where to look",
        "Analysis",
        "Topic",
        "Stream",
        "Context",
        "Root key",
        "Report identifier",
    ],
    [28, 19, 12, 40, 54, 54, 36, 14, 24, 21, 25, 27, 38],
    [checkrow(x) for x in reports],
    2,
)
loc = {x["record"]: x for x in data("bodies/locations.csv")}
extra = {x["record"]: x for x in data("screening/titles.csv")}
rows = []
for x in data("inventory.csv"):
    k = x["record"]
    hits = loc.get(k, {})
    ext = extra.get(k, {})
    url = (
        "https://pubmed.ncbi.nlm.nih.gov/" + x["pmid"] + "/"
        if x["pmid"]
        else hits.get("link", "")
    )
    if not url and x["doi"]:
        url = "https://doi.org/" + x["doi"]
    rows.append(
        [
            k,
            (url, "Open") if url else "",
            x["year"],
            x["title"],
            x["screen"].replace("_", " "),
            hits.get("signal", "").replace("_", " "),
            x["route"].replace("|", ", "),
            ext.get("first", ""),
            ext.get("second", ""),
            x["doi"],
        ]
    )
sheet(
    "Candidates",
    "EMC     /     Inventory before eligibility decisions",
    "Candidate records may be unrelated, duplicated or overlapping. Screening shows only the original PubMed arm. The final two vote columns are additional title-only readings. No automatic exclusions.",
    [
        "Record",
        "Source",
        "Year",
        "Title or lead",
        "First screen",
        "XML location",
        "Routes",
        "Vote A",
        "Vote B",
        "DOI",
    ],
    [33, 12, 10, 70, 25, 23, 34, 11, 11, 38],
    rows,
)
guide = [
    [
        "Read the protocol",
        "Who was eligible, what was checked and which rules changed.",
        (base + "/protocol.md", "Methods"),
    ],
    [
        "Public corrections",
        "Check what each published notice changed. Several concern metadata or attribution.",
        (base + "/notices", "Notices"),
    ],
    [
        "Status",
        "Agrees means the named check works. Printed conflict records inconsistent statements. Conditional requires assumptions. Unresolved means a key fact is missing.",
        (base, "Summary"),
    ],
    [
        "Votes",
        "P primary, S secondary, H hybrid, U uncertain, C possible notice, D different disease or incidental mention, L laboratory or nonclinical. Laboratory papers are now in scope.",
        (base + "/screening", "Votes"),
    ],
    [
        "Locations",
        "A table, figure or body match is a retrieval lead only. No match is insufficient to rule out a relevant case.",
        (base + "/bodies", "Locations"),
    ],
    [
        "Continue",
        "Prioritize consequences for patients, test alternative explanations and preserve any reversals.",
        (base + "/handoff.txt", "Next work"),
    ],
]
sheet(
    "Guide",
    "EMC     /     How to use these sheets",
    "Review in progress. The workbook contains public evidence only. All study-wide rates and conclusions remain open.",
    ["Topic", "Interpretation", "Reference"],
    [28, 92, 19],
    guide,
)
book.close()
