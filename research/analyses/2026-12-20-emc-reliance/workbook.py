"""Build and verify the static EMC evidence workbook using the local CSV snapshots."""

import argparse
import csv
from collections import Counter
from datetime import datetime
from pathlib import Path
from textwrap import wrap

import openpyxl
import xlsxwriter

HERE = Path(__file__).resolve().parent
SYNTHESIS = HERE.parent / "2026-12-20-emc-synthesis"
INK = "#173145"
TEAL = "#066D69"
RUST = "#923F1B"
SLATE = "#3C5565"

# Fields in reading order, with Excel column widths. Retain the CSV identifiers verbatim.
PAGES = {
    "Catalogue": (
        "Findings and documented use",
        "Filter by Use or Theme. Look up individual check IDs in Support. Full audits and indexed records count affected reports.",
        "finding 30 use 25 summary 38 passage 53 limit 47 theme 28 evidence 24 interpretation 62 affected_records 40 full_audits 17 indexed 16 max_citations 20 checks 44",
    ),
    "Series": (
        "Six-month outcomes and related measures",
        "Read the endpoint, population and starting time together. Clinical benefit and stable disease can differ from progression-free survival.",
        "series 33 role 21 measure 38 population 38 clock 40 interpretation 40 limit 42 checks 37",
    ),
    "Bounds": (
        "Testing the two trial thresholds",
        "Yes means every allocation under the stated assumption reaches both 13 of the first 20 and 15 of the first 22. No means some allocations miss a threshold.",
        "study 19 assumption 42 pool 14 known_successes 19 min20 18 min22 18 always_clears 21",
    ),
    "Survival": (
        "Where the 15-year survival figure appears",
        "Point means a single 58% estimate. Lower bound means 58% starts a reported range. Matching numbers alone cannot identify the citation path.",
        "record 33 form 21 reading 50 check 28 locator 47 source 45",
    ),
    "Notice": (
        "Corrections and publication history",
        "These are dated source checks. An indexed correction can establish a link even when its wording and implications remain unknown.",
        "record 33 review 35 result 48 limit 46 source 52",
    ),
    "Comparisons": (
        "Evidence behind each finding",
        "Match the finding ID to Catalogue. A single finding can have several checks, including evidence from the same report.",
        "finding 30 check 28 reported 41 test 111 guidance 54 second_reason 83 record 34 locator 52 source 53 root 32 stream 19 basis 26",
    ),
    "Passages": (
        "Selected passages and controls",
        "These examples include accurate quotations, changes and different endpoints. Use Catalogue for the full set of findings.",
        "finding 30 relationship 32 scope 42 reported 44 comparison 79 check_id 26 record 35 locator 49 source 50",
    ),
    "Support": (
        "Source checks and reading guidance",
        "Search for one check ID. The status applies to that check. A compatible passage may faithfully repeat a disputed estimate.",
        "check 30 record 33 reported 42 test 114 reader_guidance 56 locator 52 status 26 stream 23 source 52 folder 35",
    ),
    "Reach": (
        "Tier 1 and Tier 2 report inventory",
        "Filter by tier, coverage or eligibility. A blank citation count means missing information. Incoming links count other matched priority reports.",
        "record 33 title 57 tier 15 coverage 20 eligibility 18 major 18 focused 15 priority_rank 20 dec18_rank 17 dec18_citations 19 dec20_citations 19 priority_incoming 20 work 38 source 54",
    ),
    "Links": (
        "References between matched reports",
        "Each row connects two records in Reach. A bibliographic reference alone cannot establish which statement a report used.",
        "citing 56 cited 56",
    ),
}

LABELS = {
    "finding": "Finding ID",
    "check": "Check ID",
    "check_id": "Check ID",
    "checks": "Check IDs",
    "passage": "What the passage shows",
    "test": "Evidence checked",
    "measure": "Reported measure",
    "clock": "Timing and method",
    "min20": "Minimum in first 20",
    "min22": "Minimum in first 22",
    "always_clears": "Always clears both?",
    "known_successes": "Successes assumed",
    "pool": "Pool size",
    "form": "Use of 58%",
    "second_reason": "Second assessment",
    "indexed": "Indexed reports",
    "full_audits": "Full audits",
    "max_citations": "Most citations • 20 Dec",
    "dec18_rank": "Rank • 18 Dec",
    "priority_rank": "Focused rank • 20 Dec",
    "priority_incoming": "Incoming links",
    "dec18_citations": "Citations • 18 Dec",
    "dec20_citations": "Citations • 20 Dec",
    "work": "OpenAlex work",
    "major": "Affected report",
    "record": "Record ID",
    "root": "Issue ID",
    "locator": "Where to look",
    "stream": "Evidence stream",
    "source": "Source URL",
    "folder": "Analysis folder",
    "citing": "Citing record",
    "cited": "Cited record",
}
NUMERIC = set(
    "full_audits indexed max_citations pool known_successes min20 min22 dec18_rank priority_rank dec18_citations dec20_citations priority_incoming".split()
)


def inputs():
    for name, (_, _, spec) in PAGES.items():
        tokens = spec.split()
        widths = dict(zip(tokens[::2], map(int, tokens[1::2]), strict=True))
        folder = SYNTHESIS if name in ("Comparisons", "Passages") else HERE
        with (folder / f"{name.lower()}.csv").open(encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            if widths.keys() != set(reader.fieldnames):
                raise ValueError(f"Column mismatch in {name}")
            data = [
                [int(r[k]) if k in NUMERIC and r[k] else r[k] or None for k in widths]
                for r in reader
            ]
        yield name, (widths, data)


def setup(ws, color):
    ws.hide_gridlines(2)
    ws.set_tab_color(color)
    ws.set_zoom(85)
    ws.set_landscape()
    ws.fit_to_pages(1, 0)
    ws.set_footer("&L EMC   /   Evidence review   •   December 2026&R&A    &P / &N")


def page_guide(ws, tables, fmt):
    setup(ws, TEAL)
    ws.set_column(0, 0, 35)
    ws.set_column(1, 1, 13)
    ws.set_column(2, 2, 89)
    ws.freeze_panes(2, 0)
    band = fmt(INK, "white", 12, True)

    def line(i, text, style, h):
        ws.merge_range(i, 0, i, 2, text, style)
        ws.set_row(i, h)

    line(0, "EMC    /    Where the evidence is used", fmt(INK, "white", 20, True), 43)
    line(
        1,
        "Extraskeletal myxoid chondrosarcoma     •     Tier 1 and 2     /     20 December 2026     /     AI-only review",
        fmt(TEAL, "white", 11, True),
        28,
    )
    line(
        2,
        "Start with Catalogue. Filter a column or use Find to search this workbook. Select an underlined sheet name to open it. Use Guide at the top left to return. Source URLs are plain text for copying.",
        fmt("#EAF2F4", INK, 11),
        42,
    )
    i = 3

    def section(text):
        nonlocal i
        line(i, text, band, 27)
        i += 1

    def item(label, value, text, link=False):
        nonlocal i
        bg = "#F0F5F6" if i % 2 else "#FFFFFF"
        key = fmt(bg, TEAL, 11, True, link)
        if link:
            ws.write_url(i, 0, f"internal:{label}!A1", key, label)
        else:
            ws.write_string(i, 0, label, key)
        ws.write(i, 1, value, fmt(bg, SLATE, 11, True))
        ws.write_string(i, 2, text, fmt(bg, INK, 11))
        ws.set_row(i, max(32, 12 + 16 * len(wrap(text, 78))))
        i += 1

    section("01    /    What changes the interpretation?")
    item(
        "Six months",
        "PFS",
        "Drilon reported 40% progression-free survival at six months. GEIS-52 cites 25%, the fraction of assessable courses with stable disease lasting at least six months.",
    )
    item(
        "Trial thresholds",
        "GEIS-52",
        "The rule uses 13 of 20 then 15 of 22. Whether 16 successes guarantee both thresholds depends on who enters the analysis. The actual decisions remain unknown.",
    )
    forms = Counter(row[1] for row in tables["Survival"][1])
    item(
        "Fifteen years",
        "58%",
        f"Drilon’s text gives 58% overall survival. The plot reads near 52%. Later reports use 58% as a point estimate ({forms['Point']}) or range limit ({forms['Lower bound']}). Repetition cannot resolve the difference.",
    )
    section(
        "02    /    Open a sheet                                                  Rows and purpose"
    )
    for name, (title, _, _) in PAGES.items():
        item(name, len(tables[name][1]), title, True)
    section(
        "03    /    What the Use column means                                         Findings"
    )
    uses = Counter(r[1] for r in tables["Catalogue"][1])
    meanings = {
        "Protocol citation": "The protocol quotes a disputed historical estimate. The reason for selecting the design target remains unknown.",
        "Protocol rule": "The concern is in the written decision rule itself. The actual analysis and interim decisions remain unresolved.",
        "Printed advice": "A report prints a recommendation. No checked patient decision is tied to the disputed thresholds.",
        "Citation-linked recurrence": "Another report cites the relevant source and repeats the claim. It may describe the same underlying patients.",
        "Grouped citation": "The claim recurs beside multiple references, leaving the exact source uncertain.",
        "Parallel assertion": "Another report makes a similar categorical claim. Direct borrowing is unverified.",
        "Likely overlapping versions": "Reports likely describe the same cohort. Treat the estimates as dependent.",
        "Same case in two tables": "The same historical patient appears twice across reports. Count one clinical observation.",
        "Comparison": "The issue arises in a source comparison or interpretation within the report. Further exact use is unverified.",
        "Source only": "The checks establish the issue in its source. They establish no additional use of the precise claim.",
    }
    if meanings.keys() != uses.keys():
        raise ValueError("Update the guide for changed use categories")
    for key, desc in meanings.items():
        item(key, uses[key], desc)
    section("04    /    Reading limits")
    item(
        "Evidence",
        "",
        "Printed conflict identifies discordant statements or values. Conditional means the assessment depends on assumptions. Both combines these forms of evidence.",
    )
    item(
        "Scope",
        "",
        "Counts refer to findings, checks or reports. Some describe the same patients. Coverage varies, and the findings cannot estimate the prevalence of reporting problems.",
    )
    item(
        "Citation counts",
        "",
        "Reach compares two snapshots. Links show references within the matched priority set. Citation volume does not measure reliance, patient impact or clinical benefit.",
    )
    line(
        i,
        "Research review only    /    No treatment ranking or individual care recommendation follows from these comparisons.",
        fmt("#F9EEE6", RUST, 11, True),
        33,
    )


def build(output, tables):
    with xlsxwriter.Workbook(
        output,
        {"strings_to_formulas": False, "strings_to_urls": False, "in_memory": True},
    ) as book:
        book.set_properties(
            {
                "title": "EMC • Documented use of evidence",
                "created": datetime(2026, 12, 20),
            }
        )
        formats = {}

        def fmt(bg, fg, size=10, bold=False, link=False):
            key = (bg, fg, size, bold, link)
            if key not in formats:
                formats[key] = book.add_format(
                    {
                        "font_name": "Calibri",
                        "font_size": size,
                        "font_color": fg,
                        "bg_color": bg,
                        "bold": bold,
                        "underline": link,
                        "text_wrap": True,
                        "valign": "vcenter",
                        "align": "left",
                        "indent": 1,
                    }
                )
            return formats[key]

        page_guide(book.add_worksheet("Guide"), tables, fmt)
        for n, (name, (widths, rows)) in enumerate(tables.items(), 1):
            title, hint, _ = PAGES[name]
            ws = book.add_worksheet(name)
            accent = TEAL if n < 6 else SLATE
            setup(ws, accent)
            ws.freeze_panes(3, 1)
            ws.repeat_rows(0, 2)
            ws.set_row(0, 32)
            ws.set_row(1, 39)
            ws.set_row(2, 43)
            ws.write_url(
                0, 0, "internal:Guide!A1", fmt(accent, "white", 11, True, True), "Guide"
            )
            heading = f"{n:02}    /    {title}     •     {len(rows):,} rows"
            if len(widths) == 2:
                ws.write_string(0, 1, heading, fmt(INK, "white", 11, True))
            else:
                end = next(
                    j
                    for j in range(2, len(widths))
                    if sum(list(widths.values())[1 : j + 1]) >= 80
                )
                ws.merge_range(0, 1, 0, end, heading, fmt(INK, "white", 14, True))
            end = next(
                (
                    j
                    for j in range(1, len(widths))
                    if sum(list(widths.values())[: j + 1]) >= 110
                ),
                len(widths) - 1,
            )
            ws.merge_range(1, 0, 1, end, hint, fmt("#E7EFF2", SLATE, 10))
            for j, (k, width) in enumerate(widths.items()):
                ws.set_column(j, j, width)
                ws.write_string(
                    2,
                    j,
                    LABELS.get(k, k.replace("_", " ").capitalize()),
                    fmt(accent, "white", 10, True),
                )
            ws.autofilter(2, 0, 2 + len(rows), len(widths) - 1)
            for r, row in enumerate(rows, 3):
                lines = 1
                for j, ((k, width), v) in enumerate(
                    zip(widths.items(), row, strict=True)
                ):
                    bg = "#F0F5F7" if r % 2 == 0 else "#FFFFFF"
                    fg = TEAL if j == 0 else INK
                    bold = j == 0
                    if k in {
                        "role",
                        "use",
                        "form",
                        "always_clears",
                        "status",
                        "evidence",
                    }:
                        bg, fg, bold = "#E1F2ED", TEAL, True
                        if v in {
                            "No",
                            "Printed conflict",
                            "conflict_as_printed",
                            "Protocol rule",
                            "Protocol citation",
                            "Printed advice",
                        }:
                            bg, fg = "#FAEDE3", RUST
                    style = fmt(bg, fg, 10, bold)
                    if isinstance(v, str):
                        chars = int((width - 4) * (0.80 if bold else 0.86))
                        lines = max(
                            lines,
                            sum(max(1, len(wrap(s, chars))) for s in v.splitlines()),
                        )
                        if ws.write_string(r, j, v, style) != 0:
                            raise ValueError(f"Truncated {name} {k} {r}")
                    else:
                        ws.write(r, j, v, style)
                height = lines * 15 + 11
                if height > 408:
                    raise ValueError(
                        f"Widen columns in {name} row {r + 1} for {lines} lines"
                    )
                ws.set_row(r, height)


def verify(output, tables):
    book = openpyxl.load_workbook(output)
    assert book.sheetnames == ["Guide", *tables]
    assert {c.hyperlink.location for c in book["Guide"]["A"] if c.hyperlink} == {
        f"{n}!A1" for n in tables
    }
    for name, (widths, rows) in tables.items():
        ws = book[name]
        assert ws.freeze_panes == "B4" and ws["A1"].hyperlink.location == "Guide!A1"
        assert (
            ws.auto_filter.ref == f"A3:{ws.cell(len(rows) + 3, len(widths)).coordinate}"
        )
        assert ws.max_row == len(rows) + 3 and ws.max_column == len(widths)
        for data, ref in zip(ws.iter_rows(min_row=4), rows, strict=True):
            assert [c.value for c in data] == ref, (name, data[0].row)
            assert all(c.data_type != "f" and not c.hyperlink for c in data)
        print(f"{name} verified {len(rows)} rows, {len(widths)} fields")
    book.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "EMC-reliance.xlsx")
    args = parser.parse_args()
    tables = dict(inputs())
    build(args.output, tables)
    verify(args.output, tables)


if __name__ == "__main__":
    main()
