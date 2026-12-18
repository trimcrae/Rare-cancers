"""Build a reviewer workbook using this packet's frozen evidence and status changes."""

import csv
import sys
import textwrap
from pathlib import Path

import openpyxl
import xlsxwriter

root = Path(__file__).resolve().parent
out = Path(sys.argv[1])
assert out.suffix == ".xlsx"


def data(name):
    with (root / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


changes = {x["record"]: x for x in data("transitions")}
claims = data("evidence")
priority = data("priorities")
for item in priority + claims:
    change = changes[item["record"]]
    item.update(
        tier=change["tier"],
        audit=change["after"],
        new_flag="Yes" if change["flag_roots"] != change["old_roots"] else "",
    )

flags = []
for x in priority:
    if x["status"] != "conflict_as_printed" or x["scope"] not in {
        "primary",
        "secondary",
    }:
        continue
    ch = changes[x["record"]]
    flags.append(
        dict(
            x,
            basis="New AI flag. Verify independently.",
            group_ids=next(c["root"] for c in claims if c["id"] == x["id"]),
        )
    )
decisions = [dict(x, reviewer="", decision="", evidence_note="") for x in priority]
sheets = [
    (
        "Flag changes",
        "Changes in flagged records",
        "Each row is one printed comparison. Group IDs link repeated findings. Human review pending.",
        flags,
        "id record tier audit basis claim interpretation comparison group_ids locator source question",
    ),
    (
        "Review first",
        "Independent review questions",
        "Includes mixed cohorts and checks that agreed. Source links lead to the report or public index.",
        priority,
        "id record scope claim comparison interpretation importance question locator source status audit",
    ),
    (
        "Human log",
        "Independent assessment",
        "Record your own reading and the page or panel supporting it. Blank cells are intentional.",
        decisions,
        "id record source question reviewer decision evidence_note",
    ),
    (
        "All checks",
        "All comparisons in packet 35",
        "Rows count checks. Several checks can concern the same claim. Mixed context stays separate.",
        claims,
        "id record stream reported test reader_guidance locator source status domain root audit tier",
    ),
    (
        "Changes",
        "Records and changes in coverage",
        "Includes new full and partial AI reviews. Blank flag fields give no assurance of accuracy.",
        list(changes.values()),
        "record old_tier tier before after checks_before checks_after old_roots flag_roots reason source",
    ),
    (
        "Source access",
        "Originals and outstanding evidence",
        "Selected route checks. Verify all displays and supplements before closing any paper.",
        data("access"),
        "record route section source reason next_step",
    ),
    (
        "Retrieval",
        "Source collection before review",
        "One row per open record at entry. Counts are potential file matches. HTML includes landing pages. PDFs include previews.",
        data("intake"),
        "record tier prior routes pdf xml html source next_step",
    ),
    (
        "Challenge",
        "Additional AI review",
        "Routed marks selection by the batch script. Additional risk checks appear alongside those selections.",
        data("challenge"),
        "task record id rank locator reading resolution reader routed",
    ),
]
labels = {
    "next_step": "Next step",
    "pdf": "PDF links",
    "xml": "XML links",
    "html": "HTML links",
    "exact": "Clopper–Pearson",
    "binary_t": "Binary mean t",
    "stage": "Two-stage model",
    "printed": "Published 95% CI",
    "population": "Analysis set",
    "group_ids": "Group ID",
    "id": "Check ID",
    "record": "Record",
    "audit": "AI audit",
    "scope": "Scope",
    "claim": "Reported claim",
    "interpretation": "Supported reading",
    "comparison": "Source comparison",
    "source": "Public source",
    "locator": "Where to look",
    "question": "Question for review",
    "stream": "Scope",
    "test": "Source comparison",
    "reader_guidance": "Supported reading",
    "importance": "Why it matters",
    "cited": "Cited PMID",
    "reading": "Independent AI reading",
    "human": "Human status",
    "routed": "Routed",
    "flag_roots": "Current groups",
    "old_roots": "Prior groups",
}
widths = {
    "group_ids": 42,
    "population": 38,
    "basis": 30,
    "stage": 24,
    "exact": 25,
    "printed": 25,
    "reading": 75,
    "resolution": 53,
    "evidence_note": 58,
    "decision": 26,
    "question": 52,
    "interpretation": 46,
    "reader_guidance": 46,
    "reason": 64,
    "claim": 39,
    "comparison": 58,
    "test": 58,
    "reported": 39,
    "importance": 43,
    "record": 27,
    "locator": 37,
    "source": 17,
    "stream": 20,
    "id": 22,
    "domain": 23,
    "reader": 31,
    "root": 31,
    "reviewer": 25,
    "next_step": 60,
    "status": 26,
    "flag_roots": 34,
    "old_roots": 34,
}
with xlsxwriter.Workbook(
    str(out), {"strings_to_urls": False, "strings_to_formulas": False}
) as book:

    def style(fill, ink, **options):
        return book.add_format(
            {
                "font_name": "Calibri",
                "font_size": 11,
                "text_wrap": True,
                "valign": "vcenter",
                "bg_color": fill,
                "font_color": ink,
                **options,
            }
        )

    title = style("#132F46", "#FFFFFF", bold=True, font_size=16, indent=1)
    sub = style("#E4F2F2", "#184750", indent=1)
    hd = style("#10696C", "#FFFFFF", bold=True, indent=1)
    itemstyles = [style(c, "#1C3547", valign="top") for c in ("#FFFFFF", "#EDF4F8")]
    link = style("#E7F1FF", "#074F9E", underline=True, align="center")
    mark = style("#FFF1CB", "#804609", bold=True)
    for name, heading, note, rows, spec in sheets:
        ws = book.add_worksheet(name)
        ws.hide_gridlines(2)
        ws.set_zoom(85)
        ws.set_tab_color("#CB8533" if name == "Flag changes" else "#10696C")
        cols = spec.split()
        ws.set_row(0, 36)
        ws.set_row(1, 32)
        ws.set_row(2, 34)
        ws.merge_range(0, 0, 0, 5, "EMC   /   18 Dec 2026     •     " + heading, title)
        ws.merge_range(1, 0, 1, 5, note, sub)
        ws.freeze_panes(3, 2)
        ws.autofilter(2, 0, len(rows) + 2, len(cols) - 1)
        for j, key in enumerate(cols):
            ws.set_column(j, j, widths.get(key, 19))
            ws.write(2, j, labels.get(key, key.replace("_", " ").capitalize()), hd)
        for i, row in enumerate(rows, 3):
            lines = 3
            for j, key in enumerate(cols):
                val = row[key]
                if key == "source" and val.startswith("https://"):
                    assert ws.write_url(i, j, val, link, "Open source") == 0
                else:
                    lines = max(
                        lines,
                        len(
                            textwrap.wrap(val, max(8, int(widths.get(key, 19) * 0.86)))
                        ),
                    )
                    ws.write_string(
                        i,
                        j,
                        val,
                        mark if val == "conflict_as_printed" else itemstyles[i % 2],
                    )
            ws.set_row(i, min(409, 17 * lines + 8))
        ws.set_landscape()
        ws.repeat_rows(0, 2)
        ws.fit_to_pages(1, 0)
with out.open("rb") as f:
    wb = openpyxl.load_workbook(f)
    for name, _, _, rows, spec in sheets:
        ws = wb[name]
        assert ws.max_row == len(rows) + 3 and ws.freeze_panes == "C4"
        for i, row in enumerate(rows, 4):
            for j, key in enumerate(spec.split(), 1):
                cell = ws.cell(i, j)
                value = cell.hyperlink.target if cell.hyperlink else cell.value or ""
                if cell.hyperlink and cell.hyperlink.location:
                    value += "#" + cell.hyperlink.location
                assert value == row[key] and cell.data_type != "f", (name, i, key)
    wb.close()
print("Verified all workbook data and links", [(a, len(b)) for a, _, _, b, _ in sheets])
