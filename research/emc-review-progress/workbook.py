"""Build the reader's Excel view from the same snapshot as the coverage ledger."""

from datetime import datetime
from textwrap import wrap

import xlsxwriter

INK = "#17384F"
TEAL = "#07695F"
COLUMNS = (
    ("record", "Record", 25),
    ("source", "Source", 13),
    ("year", "Year", 11),
    ("title", "Title", 58),
    ("status", "Audit status", 18),
    ("eligibility", "Eligibility", 16),
    ("human", "Human review", 16),
    ("paired", "Paired screen", 15),
    ("checks", "Checks", 12),
    ("conflicts", "Conflict checks", 14),
    ("any_check", "Any check", 14),
    ("evidence", "Evidence", 14),
    ("next_step", "Next step", 42),
    ("note", "Note", 48),
    ("named", "Named in title", 15),
    ("clinical", "Clinical lead", 15),
    ("initial_clinical", "Initial clinical lead", 17),
    ("clinical_table", "Clinical table lead", 17),
    ("archived", "Archived text", 16),
    ("origin", "Origin", 16),
)


def _formats(book):
    def style(**kwargs):
        return book.add_format(
            {
                "font_name": "Calibri",
                "font_size": 11,
                "font_color": INK,
                "valign": "vcenter",
                "text_wrap": True,
                **kwargs,
            }
        )

    centered = {"align": "center", "bold": True}
    formats = {
        "banner": style(
            bg_color=INK, bold=True, font_color="white", font_size=16, indent=1
        ),
        "note": style(bg_color="#E8F2F3", indent=1),
        "head": style(bg_color=TEAL, bold=True, font_color="white", indent=1),
        "url": style(underline=True, font_color=TEAL, align="center"),
        "count": style(num_format="#,##0", font_size=12, **centered),
        "share": style(num_format="0.0%", font_size=13, font_color=TEAL, **centered),
    }
    for i, bg in enumerate(("#FFFFFF", "#F3F7F9")):
        formats["text", i] = style(bg_color=bg, indent=1)
        formats["short", i] = style(bg_color=bg, align="center")
    for label, bg, fg in (
        ("Fully audited", "#D3F0E7", "#005448"),
        ("Verified", "#D3F0E7", "#005448"),
        ("Partial", "#DCEBF9", "#19476D"),
        ("Inaccessible", "#FBE8D7", "#853B17"),
        ("Excluded", "#EBEAF0", "#554C68"),
    ):
        formats[label] = style(bg_color=bg, font_color=fg, **centered)
    return formats


def _sheet(book, fmt, sheet, title, note, widths, headers):
    view = book.add_worksheet(sheet)
    view.hide_gridlines(2)
    view.set_zoom(85)
    view.set_tab_color(INK if sheet == "Overview" else TEAL)
    view.set_landscape()
    view.fit_to_pages(1, 0)
    view.repeat_rows(0, 2)
    view.freeze_panes(3, 1)
    view.set_row(0, 38)
    view.set_row(1, 43)
    view.set_row(2, 37)
    # Restrict the heading to the first viewport even on wide record sheets.
    end = min(len(widths) - 1, 5)
    view.merge_range(0, 0, 0, end, title, fmt["banner"])
    view.merge_range(1, 0, 1, end, note, fmt["note"])
    for j, (width, header) in enumerate(zip(widths, headers, strict=True)):
        view.set_column(j, j, width)
        view.write_string(2, j, header, fmt["head"])
    return view


def _progress(book, fmt, rows, original, added, as_of):
    sheet = _sheet(
        book,
        fmt,
        "Progress",
        f"EMC review    /    Known records resolved    /    {as_of}",
        "Each record counts once. A completed AI audit or a documented exclusion resolves it. New discoveries can lower the percentage. The time required varies by report.",
        [33, 17, 17, 17, 66],
        ["Measure", "Original", "Additional", "All sources", "Meaning"],
    )

    def counts(index, label, predicate, description):
        values = [sum(predicate(r) for r in group) for group in (original, added, rows)]
        sheet.set_row(index, 44)
        sheet.write_string(index, 0, label, fmt["text", index % 2])
        sheet.write_row(index, 1, values, fmt["count"])
        sheet.write_string(index, 4, description, fmt["text", index % 2])

    sheet.set_row(3, 55)
    sheet.write_string(3, 0, "Resolved by AI", fmt["Fully audited"])
    percent = book.add_format(
        {
            "bg_color": "#D3F0E7",
            "bold": True,
            "font_size": 17,
            "font_color": "#005448",
            "align": "center",
            "valign": "vcenter",
            "num_format": "0.00%",
        }
    )
    for j, g in enumerate((original, added, rows), 1):
        if g:
            sheet.write_number(
                3,
                j,
                sum(r["status"] in ("Fully audited", "Excluded") for r in g) / len(g),
                percent,
            )
    sheet.write_string(
        3,
        4,
        "Use All sources for the headline. Divide resolved records by all tracked records. Human verification is separate.",
        fmt["note"],
    )
    counts(
        4,
        "Resolved records",
        lambda r: r["status"] in ("Fully audited", "Excluded"),
        "Fully audited plus excluded. An inaccessible source stays open.",
    )
    counts(
        5,
        "All tracked records",
        lambda r: True,
        "Every registered candidate, including controls and distinct publication versions. Duplicate identifiers are reconciled.",
    )
    counts(
        6,
        "Still open",
        lambda r: r["status"] not in ("Fully audited", "Excluded"),
        "Pending, partial or inaccessible. A title screen or a single claim check leaves the record open.",
    )
    counts(
        7,
        "Fully audited",
        lambda r: r["status"] == "Fully audited",
        "All applicable sections, results and associated materials assessed. Unresolved interpretations remain visible.",
    )
    counts(
        8,
        "Excluded",
        lambda r: r["status"] == "Excluded",
        "Documented decision after checking the full scope. No exclusion by title alone.",
    )
    counts(
        9,
        "Eligible and unfinished",
        lambda r: r["eligibility"] == "Eligible" and r["status"] != "Fully audited",
        "These reports need further work. Others may become eligible as screening continues.",
    )
    counts(
        10,
        "Eligibility still pending",
        lambda r: r["eligibility"] == "Pending",
        "The total needing full audits is unknown. Eligibility and audit coverage are separate decisions.",
    )
    counts(
        11,
        "Screened by two AI readers",
        lambda r: r["paired"] == "Yes",
        "An early step covering titles and available abstracts. It can include both open and resolved records.",
    )
    counts(
        12,
        "Human verification",
        lambda r: r["human"] == "Verified",
        "Independent human review must be documented. This count may overlap other rows.",
    )
    sheet.merge_range(
        "A15:E15",
        "The Overview tab contains screening and claim checks. The two record tabs list evidence and remaining tasks for individual reports.",
        fmt["note"],
    )
    sheet.set_row(14, 36)
    sheet.write_row(
        16,
        0,
        [
            "Current status",
            "Records with checks",
            "Claim checks",
            "Conflict checks",
            "What these counts include",
        ],
        fmt["head"],
    )
    sheet.set_row(16, 36)
    rows_checked = [r for r in rows if int(r["checks"])]
    for i, (s, detail) in enumerate(
        [
            (
                "Fully audited",
                "Reports with documented coverage of all applicable material.",
            ),
            (
                "Partial",
                "Includes single-claim checks and incomplete full-report audits.",
            ),
            ("Excluded", "These checks concern contextual studies or eligibility."),
            (
                "Inaccessible",
                "Retain earlier checks if access to the remaining material is blocked.",
            ),
            ("Total", "Count each checked record once under its current status."),
        ],
        17,
    ):
        g = [r for r in rows_checked if s == "Total" or r["status"] == s]
        sheet.set_row(i, 33)
        sheet.write_string(i, 0, s, fmt["text", i % 2])
        sheet.write_row(
            i,
            1,
            [
                len(g),
                sum(int(r["checks"]) for r in g),
                sum(int(r["conflicts"]) for r in g),
            ],
            fmt["count"],
        )
        sheet.write_string(i, 4, detail, fmt["text", i % 2])
    sheet.merge_range(
        "A23:E23",
        "A conflict check identifies statements that disagree as printed. Multiple checks may concern the same issue, versions or citation. No count here measures distinct errors or the percentage of papers containing errors.",
        fmt["note"],
    )
    sheet.set_row(22, 41)
    sheet.write_row(
        23,
        0,
        [
            "Inside partial audits",
            "Original",
            "Additional",
            "All sources",
            "Depth and eligibility overlap",
        ],
        fmt["head"],
    )
    sheet.set_row(23, 32)
    counts(
        24,
        "One check recorded",
        lambda r: r["status"] == "Partial" and int(r["checks"]) == 1,
        "Often a source lookup. One claim can be checked without beginning a full audit.",
    )
    counts(
        25,
        "Eligibility pending",
        lambda r: r["status"] == "Partial" and r["eligibility"] == "Pending",
        "A source has been checked, but its place in the review still needs a decision.",
    )
    counts(
        27,
        "At least ten checks",
        lambda r: r["status"] == "Partial" and int(r["checks"]) >= 10,
        "This identifies reports with substantial earlier work. Completion still requires a review of all applicable material.",
    )
    counts(
        26,
        "Eligible and unfinished",
        lambda r: r["status"] == "Partial" and r["eligibility"] == "Eligible",
        "These reports need full coverage. Their remaining work is listed by record.",
    )


def _overview(book, fmt, rows, original, added, as_of):
    sheet = _sheet(
        book,
        fmt,
        "Overview",
        f"EMC literature review    /    {as_of}",
        "The goal is to audit every eligible EMC paper. These groups overlap. A check can address just one statement. The total number of eligible papers remains open.",
        [33, 15, 15, 15, 65],
        [
            "Screening and checks",
            "Count",
            "Group size",
            "Share",
            "How to read the count",
        ],
    )
    checked = [r for r in rows if int(r["checks"])]
    named = [r for r in original if r["named"] == "Yes"]
    clinical = [r for r in original if r["clinical"] == "Yes"]
    paired = sum(r["paired"] == "Yes" for r in original)
    initial = sum(r["initial_clinical"] == "Yes" for r in original)
    table = sum(r["clinical_table"] == "Yes" for r in original)
    total = sum(int(r["checks"]) for r in checked)
    metrics = [
        (
            "Original screening only",
            paired,
            len(original),
            f"Two AI screening assignments on available metadata, including title-only records. {len(original) - paired:,} original records still need paired screening.",
        ),
        (
            "Named in title · any check",
            sum(int(r["checks"]) > 0 for r in named),
            len(named),
            "Original records with the English disease name in the title. Papers using other terms or listing EMC only in tables may fall outside this group.",
        ),
        (
            "Clinical leads · any check",
            sum(int(r["checks"]) > 0 for r in clinical),
            len(clinical),
            f"{initial:,} initial leads and {table:,} from clinical tables, with {initial + table - len(clinical):,} in both. These original records have provisional clinical signals.",
        ),
        (
            "Named in title · archived text",
            sum(r["archived"] == "Yes" for r in named),
            len(named),
            "Article text available in the original PMC XML collection. Other sources may provide full text as well.",
        ),
        (
            "Checked within original search",
            sum(r["origin"] == "Original" for r in checked),
            len(checked),
            "Of all records with a check, how many were in the original inventory? Additional sources can include comparisons and later citations.",
        ),
        (
            "One check recorded",
            sum(int(r["checks"]) == 1 for r in checked),
            len(checked),
            f"{total:,} claim checks across {len(checked):,} records, including results that agree. The count here covers records with exactly one check.",
        ),
    ]
    for i, (label, count, size, detail) in enumerate(metrics, 3):
        sheet.set_row(i, 55)
        sheet.write_string(i, 0, label, fmt["text", i % 2])
        sheet.write_number(i, 1, count, fmt["count"])
        sheet.write_number(i, 2, size, fmt["count"])
        sheet.write(i, 3, count / size if size else "—", fmt["share"])
        sheet.write_string(i, 4, detail, fmt["text", i % 2])

    sheet.set_row(10, 32)
    sheet.write_row(
        10,
        0,
        [
            "Report status",
            "Original",
            "Additional",
            "Combined",
            "What the status covers",
        ],
        fmt["head"],
    )
    statuses = [
        (
            "Pending",
            "Awaiting a report assessment. Screening alone cannot establish eligibility.",
        ),
        (
            "Partial",
            "Some work is recorded. See the individual record for remaining checks.",
        ),
        (
            "Fully audited",
            "A documented review covers the report. Human verification is tracked separately.",
        ),
        (
            "Inaccessible",
            "A documented access gap prevents review. Check the note and next step for another route.",
        ),
        (
            "Excluded",
            "An exclusion reason is recorded. Keep the decision available for rechecking.",
        ),
        (
            "All tracked records",
            "Includes unresolved candidates, linked sources and contextual comparisons.",
        ),
        (
            "Human review verified",
            "An independent human check is documented. This row overlaps the report status counts.",
        ),
    ]
    for i, (status, detail) in enumerate(statuses, 11):
        counts = []
        for group in (original, added):
            if status == "All tracked records":
                counts.append(len(group))
            elif status == "Human review verified":
                counts.append(sum(r["human"] == "Verified" for r in group))
            else:
                counts.append(sum(r["status"] == status for r in group))
        sheet.set_row(i, 39)
        sheet.write_string(i, 0, status, fmt.get(status, fmt["text", i % 2]))
        sheet.write_row(i, 1, [*counts, sum(counts)], fmt["count"])
        sheet.write_string(i, 4, detail, fmt["text", i % 2])
    sheet.set_row(19, 38)
    sheet.merge_range(
        19,
        0,
        19,
        4,
        "Open Original inventory or Additional records and filter by Audit status. Use Source to read the paper and Evidence to inspect the review. Empty links mean the tracker has no recorded URL.",
        fmt["note"],
    )


def _records(book, fmt, name, rows, note):
    sheet = _sheet(
        book,
        fmt,
        name,
        f"{name}    /    {len(rows):,} records",
        note,
        [c[2] for c in COLUMNS],
        [c[1] for c in COLUMNS],
    )
    for i, row in enumerate(rows, 3):
        lines = 2
        for col, (key, _, width) in enumerate(COLUMNS):
            if key in ("checks", "conflicts"):
                sheet.write_number(i, col, int(row[key]), fmt["short", i % 2])
                continue
            if key in ("source", "evidence"):
                if row[key]:
                    if not row[key].startswith(("https://", "http://")):
                        raise ValueError(
                            f"Expected a web URL for {row['record']} ({key})"
                        )
                    result = sheet.write_url(
                        i,
                        col,
                        row[key],
                        fmt["url"],
                        "Open" if key == "source" else "Review",
                    )
                    if result:
                        raise ValueError(f"Cannot write {key} for {row['record']}")
                continue
            if key == "any_check":
                value = "Yes" if int(row["checks"]) else "No"
            else:
                value = row[key]
            style = fmt["short", i % 2]
            if key in ("record", "title", "next_step", "note"):
                style = fmt["text", i % 2]
                lines = max(
                    lines,
                    sum(
                        max(1, len(wrap(line, int(width * 0.78))))
                        for line in value.splitlines()
                    ),
                )
            elif key in ("status", "human"):
                style = fmt.get(value, style)
            if value:
                sheet.write_string(i, col, value, style)
        sheet.set_row(i, min(405, 17 * lines + 10))
    if rows:
        sheet.autofilter(2, 0, len(rows) + 2, len(COLUMNS) - 1)


def write_workbook(path, rows, as_of):
    """Render an immutable view. Use the supplied date for deterministic file metadata."""
    original = [r for r in rows if r["origin"] == "Original"]
    added = [r for r in rows if r["origin"] == "Additional"]
    if len(original) + len(added) != len(rows):
        raise ValueError("Unknown record origin")
    options = {"strings_to_urls": False, "strings_to_formulas": False}
    with xlsxwriter.Workbook(path, options) as book:
        book.set_properties(
            {
                "title": "EMC literature review progress",
                "author": "Rare-cancers",
                "created": datetime.strptime(as_of, "%Y-%m-%d"),
            }
        )
        fmt = _formats(book)
        _progress(book, fmt, rows, original, added, as_of)
        _overview(book, fmt, rows, original, added, as_of)
        _records(
            book,
            fmt,
            "Original inventory",
            original,
            "Filter by Named in title or Clinical lead to reproduce the original benchmarks. Archived text refers to the initial PMC collection. A partial audit can include citation or context checks.",
        )
        _records(
            book,
            fmt,
            "Additional records",
            added,
            "Later discoveries and linked sources, including mixed studies and other diagnoses. Clinical leads and archived text are benchmarks for the original inventory only.",
        )
