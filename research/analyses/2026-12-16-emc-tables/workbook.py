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


prior = "../2026-12-16-emc-systematic/"
previous = (root / prior / "evidence.csv").is_file()
current = data("evidence.csv")
reports = current + (data(prior + "evidence.csv") if previous else [])
newids = {x["id"] for x in current}
assert len(newids) == 116
prompts = data("priorities.csv") + (data(prior + "priorities.csv") if previous else [])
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
        (
            (
                base.replace("emc-systematic", "emc-tables")
                if x["id"] in newids
                else base
            )
            + "/"
            + x["section"],
            "Notes",
        ),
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
    f"{len(reports)} checks on {len({r['record'] for r in reports})} report keys, newest checks first, including {summary['compatible']} compatible results. Multiple rows can concern one issue. All readings are AI checks. Printed conflicts and conditional findings require human review.",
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
decisions = data("screen/decisions.csv")
titles = {x["rank"]: x for x in data("rows/roster.csv")}
notes = {x["rank"]: x["question"] for x in data("next.csv")}
assert len(notes) == 20
label = {
    "P": "Clinical",
    "M": "Material or analysis",
    "S": "Secondary",
    "D": "Context",
    "U": "Pending",
    "Z": "Excluded in source",
}
sheet(
    "Table screen",
    "EMC     /     159 table-only records",
    "Provisional AI triage. A blank count means the total is unavailable or inapplicable. Counts refer to the displayed unit in one report. Never add them across studies.",
    [
        "Rank",
        "Source",
        "Route",
        "Count",
        "Unit",
        "Reading comparison",
        "Evidence or question",
        "Next check",
        "Title",
        "Record",
    ],
    [10, 13, 19, 11, 15, 18, 52, 55, 58, 22],
    [
        [
            r["rank"],
            (r["link"], "Open"),
            label[r["code"]],
            r["n"],
            r["unit"],
            r["review"],
            r["evidence"],
            notes.get(r["rank"], ""),
            titles[r["rank"]]["title"],
            r["record"],
        ]
        for r in decisions
    ],
)
sheet(
    "Model comparison",
    "Response estimates     /     Same eight study rows",
    "Mixed sarcomas only. The plot uses 50 in the first row. The alternatives are sensitivity analyses. The AGHQ fit integrates a mixed model numerically. DL uses the DerSimonian–Laird method.",
    [
        "First denominator",
        "Model",
        "Estimate",
        "Lower 95%",
        "Upper 95%",
        "Variance",
        "Q statistic",
        "Primary review",
    ],
    [22, 28, 17, 19, 19, 19, 21, 22],
    [
        [
            r["broto_n"],
            r["model"],
            *[f"{float(r[k]) * 100:.3f}%" for k in ("orr", "lower", "upper")],
            r["tau2"],
            r["Q"],
            ("https://doi.org/10.1093/oncolo/oyaf337", "Source"),
        ]
        for r in data("pool/fits.csv")
    ],
)
book.close()
