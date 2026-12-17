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
tables = "../2026-12-16-emc-tables/"
second = data(tables + "evidence.csv")
secondids = {x["id"] for x in second}
previous = "../2026-12-16-emc-recurrence/"
third = data(previous + "evidence.csv")
thirdids = {x["id"] for x in third}
survival = "../2026-12-16-emc-survival/"
fourth = data(survival + "evidence.csv")
fourthids = {x["id"] for x in fourth}
diagnosis = "../2026-12-16-emc-diagnosis/"
fifth = data(diagnosis + "evidence.csv")
fifthids = {x["id"] for x in fifth}
safety = "../2026-12-16-emc-safety/"
sixth = data(safety + "evidence.csv")
sixthids = {x["id"] for x in sixth}
combination = "../2026-12-16-emc-combination/"
seventh = data(combination + "evidence.csv")
seventhids = {r["id"] for r in seventh}
landmarks = "../2026-12-16-emc-landmarks/"
eighth = data(landmarks + "evidence.csv")
eighthids = {r["id"] for r in eighth}
transfer = "../2026-12-17-emc-transfer/"
ninth = data(transfer + "evidence.csv")
ninthids = {r["id"] for r in ninth}
completion = "../2026-12-17-emc-completion/"
tenth = data(completion + "evidence.csv")
tenthids = {r["id"] for r in tenth}
registry = "../2026-12-17-emc-registry/"
eleventh = data(registry + "evidence.csv")
eleventhids = {r["id"] for r in eleventh}
eribulin = "../2026-12-17-emc-eribulin/"
twelfth = data(eribulin + "evidence.csv")
twelfthids = {r["id"] for r in twelfth}
local = "../2026-12-17-emc-local/"
thirteenth = data(local + "evidence.csv")
thirteenthids = {r["id"] for r in thirteenth}
treatment = "../2026-12-17-emc-treatment/"
fourteenth = data(treatment + "evidence.csv")
fourteenthids = {r["id"] for r in fourteenth}
panels = "../2026-12-17-emc-panels/"
fifteenth = data(panels + "evidence.csv")
fifteenthids = {r["id"] for r in fifteenth}
sunitinib = "../2026-12-17-emc-sunitinib/"
sixteenth = data(sunitinib + "evidence.csv")
sixteenthids = {r["id"] for r in sixteenth}
outcomes = "../2026-12-17-emc-outcomes/"
seventeenth = data(outcomes + "evidence.csv")
seventeenthids = {r["id"] for r in seventeenth}
guidance = "../2026-12-17-emc-guidance/"
eighteenth = data(guidance + "evidence.csv")
eighteenthids = {r["id"] for r in eighteenth}
checkpoint = "../2026-12-17-emc-checkpoint/"
nineteenth = data(checkpoint + "evidence.csv")
nineteenthids = {r["id"] for r in nineteenth}
comparisons = "../2026-12-17-emc-comparisons/"
twentieth = data(comparisons + "evidence.csv")
twentiethids = {r["id"] for r in twentieth}
reconciliation = "../2026-12-17-emc-reconciliation/"
twentyfirst = data(reconciliation + "evidence.csv")
twentyfirstids = {r["id"] for r in twentyfirst}
intervals = "../2026-12-17-emc-intervals/"
twentysecond = data(intervals + "evidence.csv")
twentysecondids = {r["id"] for r in twentysecond}
current = data("evidence.csv")
new = len(current)
reports = (
    current
    + twentysecond
    + twentyfirst
    + twentieth
    + nineteenth
    + eighteenth
    + seventeenth
    + sixteenth
    + fifteenth
    + fourteenth
    + thirteenth
    + twelfth
    + eleventh
    + tenth
    + ninth
    + eighth
    + seventh
    + sixth
    + fifth
    + fourth
    + third
    + second
    + data(prior + "evidence.csv")
)
newids = {x["id"] for x in current}
assert new > 0 and len(newids) == new
assert len({r["id"] for r in reports}) == len(reports) == 6056 + new
prompts = (
    data("priorities.csv")
    + data(intervals + "priorities.csv")
    + data(reconciliation + "priorities.csv")
    + data(comparisons + "priorities.csv")
    + data(checkpoint + "priorities.csv")
    + data(guidance + "priorities.csv")
    + data(outcomes + "priorities.csv")
    + data(sunitinib + "priorities.csv")
    + data(panels + "priorities.csv")
    + data(treatment + "priorities.csv")
    + data(local + "priorities.csv")
    + data(eribulin + "priorities.csv")
    + data(registry + "priorities.csv")
    + data(completion + "priorities.csv")
    + data(transfer + "priorities.csv")
    + data(landmarks + "priorities.csv")
    + data(combination + "priorities.csv")
    + data(safety + "priorities.csv")
    + data(diagnosis + "priorities.csv")
    + data(survival + "priorities.csv")
    + data(previous + "priorities.csv")
    + data(tables + "priorities.csv")
    + data(prior + "priorities.csv")
)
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
    "EMC     /     Independent verification     •     17 December 2026",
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
    # Preserve the old evidence packet but identify the superseded attribution.
    if x["id"] == "cranialaudit-15":
        x = dict(
            x,
            reported="Ref 77 female, temporal, headache and seizures, recurrence",
            test="Corrected extraction. The earlier audit misread sex and behavior. Site still differs from the source description of right frontoparietal disease. See images.",
            reader_guidance="Withdraw the earlier sex and behavior attribution. Verify anatomic coding before pooling.",
        )
    if x["id"] == "cranialaudit-13":
        x = dict(
            x,
            test="Updated by shiimages-01. The exact statistic reproduces on rounded percentages. The actual analysis remains uncertain. Earlier assessment follows. "
            + x["test"],
        )
    if x["id"] == "perifosine-04":
        x = dict(
            x,
            test="See survreg-01 for the internal survival constraint. The reason remains open. "
            + x["test"],
        )
    if x["id"] in ("paioli-03", "paioli-04"):
        x = dict(
            x,
            test="Publisher archive now recovered. See resection-01 for the original wording. "
            + x["test"],
        )
    if x["id"] in ("survreg-03", "survreg-06"):
        x = dict(
            x,
            test="See trialcut-01 for the additional median constraint in group 5. "
            + x["test"],
        )
    if x["id"] == "overview-53":
        x = dict(
            x,
            test="Adult enrollment question superseded by perifosine-01. Original registry reading follows. "
            + x["test"],
            reader_guidance="Two adult trial entries for EMC show stable disease in Figure 1C. Pediatric enrollment is still unresolved.",
        )
    if x["id"] == "dosecheck-13":
        x = dict(
            x,
            test="See lungcases for the upstream translocation comparison. "
            + x["test"],
        )
    if x["id"] == "notices-09":
        x = dict(x, test="See casejaw-36 for the recovered public notice. " + x["test"])
    if x["id"] == "edges-02":
        x = dict(
            x,
            test="Attribution superseded by INSMREV-01. Table 3 describes the authors’ hospital specimens. The subtype remains unspecified. Earlier entry follows. "
            + x["test"],
            reader_guidance="Use INSMREV-01 for the origin of the six cases. Keep them outside confirmed EMC counts.",
        )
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
                base.replace("2026-12-16-emc-systematic", "2026-12-17-emc-denominators")
                if x["id"] in newids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-intervals"
                )
                if x["id"] in twentysecondids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-reconciliation"
                )
                if x["id"] in twentyfirstids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-comparisons"
                )
                if x["id"] in twentiethids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-checkpoint"
                )
                if x["id"] in nineteenthids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-guidance"
                )
                if x["id"] in eighteenthids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-outcomes"
                )
                if x["id"] in seventeenthids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-sunitinib"
                )
                if x["id"] in sixteenthids
                else base.replace("2026-12-16-emc-systematic", "2026-12-17-emc-panels")
                if x["id"] in fifteenthids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-treatment"
                )
                if x["id"] in fourteenthids
                else base.replace("2026-12-16-emc-systematic", "2026-12-17-emc-local")
                if x["id"] in thirteenthids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-eribulin"
                )
                if x["id"] in twelfthids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-registry"
                )
                if x["id"] in eleventhids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-completion"
                )
                if x["id"] in tenthids
                else base.replace(
                    "2026-12-16-emc-systematic", "2026-12-17-emc-transfer"
                )
                if x["id"] in ninthids
                else base.replace("emc-systematic", "emc-landmarks")
                if x["id"] in eighthids
                else base.replace("emc-systematic", "emc-combination")
                if x["id"] in seventhids
                else base.replace("emc-systematic", "emc-safety")
                if x["id"] in sixthids
                else base.replace("emc-systematic", "emc-diagnosis")
                if x["id"] in fifthids
                else base.replace("emc-systematic", "emc-survival")
                if x["id"] in fourthids
                else base.replace("emc-systematic", "emc-recurrence")
                if x["id"] in thirdids
                else base.replace("emc-systematic", "emc-tables")
                if x["id"] in secondids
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


sheet(
    "Key readings",
    "EMC     /     Selected findings for readers",
    "Read across each row. A printed conflict identifies incompatible statements. The proposed interpretation may still require verification. Only a public notice establishes a formal correction.",
    [
        "Topic",
        "Status",
        "Original",
        "What the paper says",
        "How to use it",
        "What was checked",
        "Where to look",
        "Check ID",
    ],
    [26, 20, 13, 43, 55, 52, 31, 24],
    [
        [
            q["topic"],
            states[x["status"]],
            (x["source"], "Open"),
            x["reported"],
            x["reader_guidance"],
            x["test"],
            x["locator"],
            x["id"],
        ]
        for q in data("priorities.csv")
        for x in [checks[q["id"]]]
    ],
    2,
)
summary = Counter(x["status"] for x in reports)
sheet(
    "Evidence",
    "EMC     /     What the original sources support",
    f"{len(reports)} checks on {len({r['record'] for r in reports})} report keys, newest checks first, including {summary['compatible']} compatible results. Multiple rows can concern one issue. All readings are AI checks. All proposed interpretations require human review.",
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


source_urls = {
    r["record"]: r["source"] for r in data("../../emc-review-progress/progress.csv")
}


def origin(text):
    if text.startswith("PMID:"):
        return "https://pubmed.ncbi.nlm.nih.gov/" + text[5:] + "/"
    text = text.removeprefix("DOI:")
    if text.startswith("10."):
        return "https://doi.org/" + text
    url = source_urls[text]
    assert url.startswith(("https://", "http://")), text
    return url


rs = data("screen/roster.csv")
routes = data("screen/decisions.csv")
assert len(rs) == len(routes) == 42 and [r["record"] for r in rs] == [
    r["record"] for r in routes
]
sheet(
    "Paired screen",
    "EMC     /     New title and abstract readings",
    "Provisional AI routing before full-text review. See screen/README for codes. Text hit counts were outside this metadata pass. See the report dossiers for subsequent source comparisons. Keep diagnosis changes and correction notices separate from patient counts.",
    [
        "Rank",
        "Source",
        "Group",
        "Language",
        "Abstract",
        "Text hits",
        "New pair",
        "Material",
        "Routing",
        "Reason or next check",
        "Title",
        "Record",
    ],
    [10, 12, 14, 12, 11, 11, 11, 12, 30, 55, 62, 28],
    [
        [
            r["rank"],
            (origin(r["record"]), "Open"),
            r["stratum"],
            r["language"],
            r["abstract"],
            x["hits"],
            x["code_pair"],
            x["material_pair"],
            x["route"].replace("_", " "),
            x["rationale"],
            r["title"],
            r["record"],
        ]
        for r, x in zip(rs, routes, strict=True)
    ],
    2,
)

audit = data("../../emc-review-progress/audits.csv")
sheet(
    "Coverage",
    "EMC     /     Documented decisions for the current reports",
    "AI assessment. A full audit requires documented report coverage. Independent human verification remains separate. Other records appear in the live progress tracker.",
    [
        "Report",
        "Source",
        "Eligibility",
        "Status",
        "Human",
        "Checks",
        "Reason",
        "Next step",
        "Dossier",
    ],
    [22, 13, 18, 20, 15, 12, 60, 58, 14],
    [
        [
            r["record"],
            (origin(r["record"]), "Open"),
            r["eligibility"],
            r["status"],
            r["human"],
            r["checks_at_review"],
            r["note"],
            r["next_step"],
            (
                "https://github.com/trimcrae/Rare-cancers/blob/main/research/"
                + r["dossier"],
                "Open",
            ),
        ]
        for r in audit
        if r["record"] in {q["record"] for q in current}
    ],
    2,
)
book.close()
