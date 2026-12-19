"""Build the reader's Excel view from the same snapshot as the coverage ledger."""

from datetime import datetime
from textwrap import wrap

import xlsxwriter
from impact import counts as impact_counts
from tiers import outcome_counts, priority_counts, text_counts, top_texts

INK = "#17384F"
TEAL = "#07695F"
COLUMNS = (
    ("record", "Record", 25),
    ("source", "Source", 13),
    ("year", "Year", 11),
    ("title", "Title", 58),
    ("tier", "Tier", 17),
    ("status", "Audit status", 18),
    ("audit_outcome", "Audit outcome", 24),
    ("review_action", "Review action", 24),
    ("available_exhausted", "Available evidence exhausted", 23),
    ("available_basis", "Coverage basis", 28),
    ("text_on_hand", "Full text on hand", 18),
    ("text_link", "Text link", 13),
    ("text_basis", "Text evidence", 18),
    ("major_roots", "Major groups", 27),
    ("potential_roots", "Potentially major groups", 27),
    ("flagged", "Printed conflict (raw)", 17),
    ("eligibility", "Eligibility", 16),
    ("tier_review", "Tier review", 17),
    ("tier_basis", "Tier basis", 44),
    ("targeted", "Targeted verification", 18),
    ("citations", "Citations", 15),
    ("citation_rank", "Citation rank", 15),
    ("recent", "Recent", 14),
    ("human", "Human review", 16),
    ("paired", "Paired screen", 15),
    ("checks", "Checks", 12),
    ("conflicts", "Conflict checks", 14),
    ("flag_roots", "Printed conflict IDs (raw)", 38),
    ("any_check", "Any check", 14),
    ("evidence", "Evidence", 14),
    ("next_step", "Next step", 42),
    ("note", "Note", 48),
    ("named", "Named in title", 15),
    ("clinical", "Clinical lead", 15),
    ("initial_clinical", "Initial clinical lead", 17),
    ("clinical_table", "Clinical table lead", 17),
    ("archived", "Initial PMC archive", 16),
    ("origin", "Origin", 16),
)


DECISIONS = (
    ("record", "Record", 24),
    ("tier", "Tier", 12),
    ("audit_outcome", "Audit outcome", 24),
    ("review_action", "Review action", 22),
    ("available_basis", "Coverage basis", 29),
    ("available_coverage", "Evidence checked", 65),
    ("gap", "What remains uncertain", 43),
    ("materiality", "Effect on interpretation", 56),
    ("next_step", "Next action or reopening condition", 48),
    ("review_locator", "Source comparison", 38),
    ("title", "Report", 46),
    ("source", "Source", 13),
    ("evidence", "Dossier", 14),
    ("review_basis", "Decision basis", 20),
    ("challenge", "Independent AI check", 31),
    ("major_roots", "Major groups", 27),
    ("potential_roots", "Potentially major groups", 27),
    ("flagged", "Printed conflict (raw)", 17),
    ("human", "Human review", 16),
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
    total = {"bg_color": INK, "font_color": "white", **centered}
    rate = {"num_format": "0.00%", "font_size": 15, **centered}
    formats = {
        "banner": style(
            bg_color=INK, bold=True, font_color="white", font_size=16, indent=1
        ),
        "note": style(bg_color="#E8F2F3", indent=1),
        "head": style(bg_color=TEAL, bold=True, font_color="white", indent=1),
        "url": style(underline=True, font_color=TEAL, align="center"),
        "count": style(num_format="#,##0", font_size=12, **centered),
        "share": style(num_format="0.0%", font_size=13, font_color=TEAL, **centered),
        "full_rate": style(bg_color="#D3F0E7", font_color="#005448", **rate),
        "target_rate": style(bg_color="#DCEBF9", font_color="#19476D", **rate),
        "total": style(bg_color=INK, font_color="white", bold=True, indent=1),
        "total_count": style(num_format="#,##0", font_size=12, **total),
        "total_rate": style(num_format="0.00%", font_size=15, **total),
    }
    for i, bg in enumerate(("#FFFFFF", "#F3F7F9")):
        formats["text", i] = style(bg_color=bg, indent=1)
        formats["short", i] = style(bg_color=bg, align="center")
    for label, bg, fg in (
        ("Fully audited", "#D3F0E7", "#005448"),
        ("Verified", "#D3F0E7", "#005448"),
        ("Partial", "#DCEBF9", "#19476D"),
        ("Complete", "#D3F0E7", "#005448"),
        ("Complete with limitations", "#DCEBF9", "#19476D"),
        ("Blocked", "#FBE8D7", "#853B17"),
        ("Inaccessible", "#FBE8D7", "#853B17"),
        ("Excluded", "#EBEAF0", "#554C68"),
    ):
        formats[label] = style(bg_color=bg, font_color=fg, **centered)
    return formats


def _sheet(book, fmt, sheet, title, note, widths, headers):
    view = book.add_worksheet(sheet)
    view.hide_gridlines(2)
    view.set_zoom(85)
    view.set_tab_color(INK if sheet == "Tiers" else TEAL)
    view.set_landscape()
    view.fit_to_pages(1, 0)
    view.repeat_rows(0, 2)
    view.freeze_panes(3, 1)
    view.set_row(0, 38)
    view.set_row(1, 43)
    view.set_row(2, 37)
    # Restrict the heading to the first viewport even on wide record sheets.
    end = len(widths) - 1 if sheet == "Tiers" else min(len(widths) - 1, 5)
    view.merge_range(0, 0, 0, end, title, fmt["banner"])
    view.merge_range(1, 0, 1, end, note, fmt["note"])
    for j, (width, header) in enumerate(zip(widths, headers, strict=True)):
        view.set_column(j, j, width)
        view.write_string(2, j, header, fmt["head"])
    return view


def _tiers(book, fmt, rows, as_of):
    major = impact_counts(rows, "major_roots")
    potential = impact_counts(rows, "potential_roots")
    sheet = _sheet(
        book,
        fmt,
        "Tiers",
        f"EMC literature review    /    Audit coverage by tier    /    {as_of}",
        f"{major[0]} Major groups and {potential[0]} Potentially major groups. Columns E and F count affected records separately. Records can occur in both. See Findings for evidence and uncertainty. AI review only.",
        [21, 12, 15, 17, 15, 18, 19, 17, 15, 23, 16, 17, 35],
        [
            "Review tier",
            "Records",
            "Fully audited",
            "% fully audited",
            "Major records",
            "Potentially major records",
            "Provisional assignments",
            "Full text on hand",
            "Open with text",
            "Available evidence exhausted",
            "% exhausted",
            "Available only",
            "Review plan",
        ],
    )
    sheet.set_row(2, 48)
    sheet.fit_to_pages(1, 1)
    groups = {
        name: [r for r in rows if r["tier"] == name]
        for name in ("Tier 1", "Tier 2", "Tier 3", "Unassigned", "Excluded")
    }
    if sum(map(len, groups.values())) != len(rows) or any(
        (r["tier"] == "Excluded") != (r["status"] == "Excluded") for r in rows
    ):
        raise ValueError("Check tier assignments and exclusions")

    def coverage(i, label, size, count, extra, detail, rate, metrics):
        total = rate == "total_rate"
        text = fmt["total"] if total else fmt["text", i % 2]
        number = fmt["total_count" if total else "count"]
        sheet.set_row(i, 41)
        sheet.write_string(i, 0, label, text)
        sheet.write_row(i, 1, [size, count], number)
        sheet.write(i, 3, count / size if size else "—", fmt[rate])
        sheet.write_row(
            i,
            4,
            [
                impact_counts(metrics, "major_roots")[2],
                impact_counts(metrics, "potential_roots")[2],
                extra,
                *text_counts(metrics),
            ],
            number,
        )
        exhausted = sum(r["available_exhausted"] == "Yes" for r in metrics)
        sheet.write_number(i, 9, exhausted, number)
        sheet.write(i, 10, exhausted / size if size else "—", fmt[rate])
        sheet.write_number(i, 11, priority_counts(metrics)[3], number)
        sheet.write_string(i, 12, detail, text)

    for i, (label, group, detail) in enumerate(
        [
            ("Tier 1", groups["Tier 1"], "Mandatory full audit of clinical reports."),
            ("Tier 2", groups["Tier 2"], "Full audit of priority reports."),
            (
                "Tiers 1 + 2",
                groups["Tier 1"] + groups["Tier 2"],
                "Both priority tiers combined.",
            ),
        ],
        3,
    ):
        coverage(
            i,
            label,
            len(group),
            sum(r["status"] == "Fully audited" for r in group),
            sum(r["tier_review"] == "Provisional" for r in group),
            detail,
            "total_rate" if label == "Tiers 1 + 2" else "full_rate",
            group,
        )

    sheet.set_row(7, 42)
    sheet.write_row(
        7,
        0,
        [
            "Priority work",
            "Unfinished",
            "With text",
            "Text unconfirmed",
            "Available only",
            "Access exhausted",
        ],
        fmt["head"],
    )
    sheet.merge_range("G8:M8", "How to count the remaining work", fmt["head"])
    for i, (label, group, detail) in enumerate(
        [
            (
                "Tier 1",
                groups["Tier 1"],
                "Unfinished includes reports still needing a copy or an access assessment. Work on actionable Tier 1 reports first.",
            ),
            (
                "Tier 2",
                groups["Tier 2"],
                "Available only means the accessible material was audited and a material gap remains. Access exhausted means reviewers found no free full text after documented checks.",
            ),
            (
                "Tiers 1 + 2",
                groups["Tier 1"] + groups["Tier 2"],
                "Exhausted counts full audits and both stopping decisions once each. Reopen when new evidence appears. A missing file alone earns no credit.",
            ),
        ],
        8,
    ):
        sheet.set_row(i, 37)
        sheet.write_string(i, 0, label, fmt["total"] if i == 10 else fmt["text", i % 2])
        sheet.write_row(
            i, 1, priority_counts(group), fmt["total_count" if i == 10 else "count"]
        )
        sheet.merge_range(i, 6, i, 12, detail, fmt["text", i % 2])

    sheet.set_row(11, 37)
    sheet.write_row(11, 0, ["Inventory", "Records"], fmt["head"])
    sheet.write_string(11, 2, "Full text on hand", fmt["head"])
    sheet.merge_range("D12:J12", "How the totals relate", fmt["head"])
    for i, (label, size, detail) in enumerate(
        [
            (
                "Unassigned",
                len(groups["Unassigned"]),
                "Unassigned records fall outside the priority counts.",
            ),
            (
                "Excluded",
                len(groups["Excluded"]),
                "Exclusions count toward resolution on Progress. They earn no audit or verification credit.",
            ),
            (
                "All tracked records",
                len(rows),
                "Historical inventory including peripheral, unassigned and excluded records.",
            ),
        ],
        12,
    ):
        sheet.set_row(i, 35)
        sheet.write_string(i, 0, label, fmt["text", i % 2])
        sheet.write_number(i, 1, size, fmt["count"])
        sheet.write_number(i, 2, text_counts(groups.get(label, rows))[0], fmt["count"])
        sheet.merge_range(i, 3, i, 9, detail, fmt["text", i % 2])
    sheet.set_row(15, 42)
    documented = sum(r["text_basis"] == "Audit dossier" for r in rows)
    linked = sum(bool(r["text_link"]) for r in rows)
    sheet.merge_range(
        "A16:J16",
        f"Full text on hand includes {linked:,} archive or file receipts and {documented:,} records documented only by full audit dossiers. Open with text omits all exhausted records. Figures, supplements or cited articles may still be missing.",
        fmt["note"],
    )
    sheet.set_row(16, 40)
    sheet.merge_range(
        "A17:J17",
        "Each group counts once. The table below separates affected reports from shared findings. Open Findings for the source comparisons and Impact review for the full decision history at this checkpoint.",
        fmt["note"],
    )

    sheet.set_row(18, 44)
    sheet.write_row(
        18,
        0,
        [
            "Review tier",
            "Earlier full audits",
            "Complete",
            "Complete with limitations",
            "Blocked",
            "Check available evidence",
            "Await new evidence",
        ],
        fmt["head"],
    )
    sheet.merge_range("H19:J19", "How to read these decisions", fmt["head"])
    decisions = [
        (
            "Tier 1",
            groups["Tier 1"],
            "Earlier full audits retain their original assessment.",
        ),
        (
            "Tier 2",
            groups["Tier 2"],
            "Both completion categories count toward full AI coverage.",
        ),
        (
            "Tiers 1 + 2",
            groups["Tier 1"] + groups["Tier 2"],
            "Blocked describes a material gap. Use the unfinished count above for remaining work.",
        ),
    ]
    for i, (name, group, note) in enumerate(decisions, 19):
        total = name == "Tiers 1 + 2"
        sheet.set_row(i, 36)
        style = fmt["total"] if total else fmt["text", i % 2]
        sheet.write_string(i, 0, name, style)
        counts = outcome_counts(group) + [
            sum(r.get("review_action") == action for r in group)
            for action in ("Check available evidence", "Await new evidence")
        ]
        sheet.write_row(i, 1, counts, fmt["total_count" if total else "count"])
        sheet.merge_range(i, 7, i, 9, note, style)

    sheet.set_row(23, 48)
    sheet.write_row(
        23,
        0,
        [
            "OpenAlex top 100",
            "Ranked",
            "Full text on hand",
            "Text unconfirmed",
            "Of those, access exhausted",
            "Fully audited",
        ],
        fmt["head"],
    )
    sheet.merge_range("G24:M24", "Full text retrieval", fmt["head"])
    for i, (name, group, _) in enumerate(decisions, 24):
        style = fmt["total"] if i == 26 else fmt["text", i % 2]
        sheet.set_row(i, 34)
        sheet.write_string(i, 0, name, style)
        sheet.write_row(
            i, 1, top_texts(group), fmt["total_count" if i == 26 else "count"]
        )
    sheet.merge_range(
        "G25:M27",
        "Use Citation top 100 to find individual reports. Filter Full text on hand to Unconfirmed and Available evidence exhausted to No. Check prior attempts and reopening conditions. Start with Tier 1.",
        fmt["note"],
    )

    sheet.set_row(28, 55)
    sheet.write_row(
        28,
        0,
        [
            "Impact by tier",
            "Major groups",
            "In full audits",
            "Major records",
            "Of those, fully audited",
            "Potentially major groups",
            "In full audits",
            "Affected records",
            "Of those, fully audited",
            "Records at both levels",
            "Distinct records",
        ],
        fmt["head"],
    )
    sheet.merge_range("L29:M29", "Interpretation", fmt["head"])
    for i, (name, group, _) in enumerate(decisions, 29):
        sheet.set_row(i, 36)
        sheet.write_string(i, 0, name, fmt["total"] if i == 31 else fmt["text", i % 2])
        overlap = sum(
            bool(r.get("major_roots") and r.get("potential_roots")) for r in group
        )
        first = impact_counts(group, "major_roots")
        second = impact_counts(group, "potential_roots")
        sheet.write_row(
            i,
            1,
            [*first, *second, overlap, first[2] + second[2] - overlap],
            fmt["total_count" if i == 31 else "count"],
        )
    sheet.merge_range(
        "L30:M32",
        "A group may affect several records. The combined row counts each group once. Potentially major concerns need additional evidence or assumptions.",
        fmt["note"],
    )


def _progress(book, fmt, rows, original, added, as_of):
    sheet = _sheet(
        book,
        fmt,
        "Progress",
        f"EMC review    /    Inventory history    /    {as_of}",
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
        "Resolution includes exclusions. See Tiers for priority coverage and unfinished work.",
        fmt["note"],
    )
    counts(
        4,
        "Resolved records",
        lambda r: r["status"] in ("Fully audited", "Excluded"),
        "Historical totals include full audits and exclusions. See Tiers for current workload.",
    )
    counts(
        5,
        "All tracked records",
        lambda r: True,
        "Every registered candidate, including controls and distinct publication versions. Duplicate identifiers are reconciled.",
    )
    counts(
        6,
        "Other records",
        lambda r: r["status"] not in ("Fully audited", "Excluded"),
        "Pending, partial or inaccessible, including exhausted records. See Tiers for unfinished work.",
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
        "These reports lack a full audit. Check the tier to see which work is required.",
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
        "See each record for the review tier and remaining work.",
    )


def _overview(book, fmt, rows, original, added, as_of):
    sheet = _sheet(
        book,
        fmt,
        "Overview",
        f"EMC literature review    /    {as_of}",
        "These screening and claim checks overlap. A check can address just one statement. See Tiers for priority coverage and unfinished work. The total number of eligible papers remains open.",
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


def _records(book, fmt, name, rows, note, columns=COLUMNS):
    sheet = _sheet(
        book,
        fmt,
        name,
        f"{name}    /    {len(rows):,} records",
        note,
        [c[2] for c in columns],
        [c[1] for c in columns],
    )
    for i, row in enumerate(rows, 3):
        lines = 2
        for col, (key, _, width) in enumerate(columns):
            if key in ("checks", "conflicts", "citations", "citation_rank"):
                if row[key]:
                    sheet.write_number(i, col, int(row[key]), fmt["short", i % 2])
                continue
            if key in ("source", "evidence", "text_link"):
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
                        "Review" if key == "evidence" else "Open",
                    )
                    if result:
                        raise ValueError(f"Cannot write {key} for {row['record']}")
                continue
            if key == "any_check":
                value = "Yes" if int(row["checks"]) else "No"
            else:
                value = (
                    row.get(key, "")
                    if key in ("major_roots", "potential_roots")
                    else row[key]
                )
            style = fmt["short", i % 2]
            if key in (
                "record",
                "title",
                "tier_basis",
                "next_step",
                "note",
                "flag_roots",
                "major_roots",
                "potential_roots",
                "gap",
                "materiality",
                "available_coverage",
                "available_basis",
                "review_locator",
                "challenge",
            ):
                style = fmt["text", i % 2]
                lines = max(
                    lines,
                    sum(
                        max(1, len(wrap(line, int(width * 0.78))))
                        for line in value.splitlines()
                    ),
                )
            elif key in ("tier", "status", "human", "audit_outcome"):
                style = fmt.get(value, style)
            if value:
                sheet.write_string(i, col, value, style)
        sheet.set_row(i, min(405, 17 * lines + 10))
    if rows:
        sheet.autofilter(2, 0, len(rows) + 2, len(columns) - 1)


def _findings(book, fmt, impacts):
    # Keep the interpretation, the original claim and its evidence on the same row.
    for name, items, note in [
        (
            "Findings",
            [r for r in impacts if r["headline"] == "Yes"],
            "Each row links a supporting check. Filter by grade and finding ID. Repeated IDs count once. Potentially major concerns depend on the stated assumptions or missing evidence.",
        ),
        (
            "Impact review",
            impacts,
            "All assessed roots, including ordinary limitations. Material rows show each decisive check. Other roots show a representative check. Filter Headline to Yes for the priority findings.",
        ),
    ]:
        columns = [
            ("grade", "Consequence", 22),
            ("finding", "Finding ID", 28),
            ("reason", "Why it matters or why set aside", 53),
            ("reported", "Reported claim", 46),
            ("test", "Evidence and alternative readings", 66),
            ("guidance", "Interpretation and limits", 50),
            ("source", "Source", 13),
            ("locator", "Where to check", 35),
            ("basis", "Evidence status", 21),
            ("record", "Record", 25),
            ("tier", "Tier", 11),
            ("stream", "Stream", 19),
            ("check", "Check ID", 24),
            ("root", "Original root", 25),
            ("headline", "Headline", 14),
            ("second_reason", "Independent AI assessment", 46),
        ]
        sheet = _sheet(
            book,
            fmt,
            name,
            f"EMC    /    {name}    /    AI assessments awaiting human verification",
            note,
            [c[2] for c in columns],
            [c[1] for c in columns],
        )
        sheet.freeze_panes(3, 2)
        for i, r in enumerate(items, 3):
            lines = 2
            for j, (key, _, w) in enumerate(columns):
                value = r[key]
                if key == "source":
                    if not value.startswith(("https://", "http://")) or sheet.write_url(
                        i, j, value, fmt["url"], "Open"
                    ):
                        raise ValueError("Invalid source link for " + r["check"])
                elif value:
                    style = fmt["text", i % 2]
                    if key == "grade" and value in ("Major", "Potentially major"):
                        style = fmt["Blocked" if value == "Major" else "Partial"]
                    sheet.write_string(i, j, value, style)
                    lines = max(lines, len(wrap(value, int(w * 0.8))))
            sheet.set_row(i, min(407, lines * 17 + 9))
        if items:
            sheet.autofilter(2, 0, len(items) + 2, len(columns) - 1)


def write_workbook(path, rows, as_of, impacts=()):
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
        _tiers(book, fmt, rows, as_of)
        _findings(book, fmt, impacts)
        _progress(book, fmt, rows, original, added, as_of)
        graded = sorted(
            (r for r in rows if r.get("review_basis")),
            key=lambda r: (
                r["review_action"] != "Check available evidence",
                r["tier"],
                r["review_action"],
                r["record"],
            ),
        )
        _records(
            book,
            fmt,
            "Audit decisions",
            graded,
            "Audit and access decisions. Use Tiers for unfinished work. Reopen retired reports only on new evidence or material use.",
            DECISIONS,
        )
        _overview(book, fmt, rows, original, added, as_of)
        priorities = sorted(
            (r for r in rows if r["tier"] in ("Tier 1", "Tier 2")),
            key=lambda r: (
                r["tier"],
                r["available_exhausted"] == "Yes",
                r["status"] == "Fully audited",
                int(r["citation_rank"] or 10**9),
                r["record"],
            ),
        )
        _records(
            book,
            fmt,
            "Full audit list",
            priorities,
            "Unfinished reports come first within each tier. Filter Available evidence exhausted to No for work remaining. A main text alone cannot close an audit.",
        )
        ranked = sorted(
            (r for r in rows if r["citation_rank"] and int(r["citation_rank"]) <= 100),
            key=lambda r: int(r["citation_rank"]),
        )
        _records(
            book,
            fmt,
            "Citation top 100",
            ranked,
            "Provisional OpenAlex ranking among matched EMC-focused reports. Ties use the stable record ID. Tier 1 takes precedence. Citation counts do not establish quality.",
        )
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
