"""Build the reader workbook from the frozen December 20 tables, then reopen it."""

import csv
from collections import Counter
from pathlib import Path
import textwrap
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.hyperlink import Hyperlink

P = Path(__file__).resolve().parent
INK, TEAL, BLUE, PAPER = "122F43", "006D68", "185990", "F0F6F6"
OUT = P / "EMC-synthesis.xlsx"


def data(name):
    with (P / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cell(c, fill, color=INK, bold=False, size=11, center=False):
    c.fill = PatternFill("solid", fgColor=fill)
    c.font = Font(name="Calibri", size=size, bold=bold, color=color)
    c.alignment = Alignment(
        horizontal="center" if center else "left",
        vertical="center",
        wrap_text=True,
        indent=0 if center else 1,
    )


def banner(ws, n, title, caption):
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 85
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.tabColor = TEAL
    for i, (txt, fill, size) in enumerate([(title, INK, 16), (caption, TEAL, 11)], 1):
        ws.merge_cells(start_row=i, start_column=1, end_row=i, end_column=n)
        cell(ws.cell(i, 1, txt), fill, "FFFFFF", i == 1, size)
        ws.row_dimensions[i].height = 36 if i == 1 else 29


def panel(ws, i, x, y, z=""):
    ws.merge_cells(start_row=i, start_column=2, end_row=i, end_column=3)
    for col, val in [(1, x), (2, y), (4, z)]:
        cell(
            ws.cell(i, col, val),
            PAPER if i % 2 else "FFFFFF",
            TEAL if col != 2 else INK,
            col != 2,
            11,
            col == 4,
        )
    ws.row_dimensions[i].height = 40


def build():
    wb = Workbook()
    w = wb.active
    w.title = "Read first"
    for j, width in enumerate([30, 44, 44, 20], 1):
        w.column_dimensions[get_column_letter(j)].width = width
    banner(
        w,
        4,
        "EMC    /    Clinical evidence review     •     20 December 2026",
        "Interim AI-only synthesis   |   Literature through 15 December 2026   |   No independent human or laboratory verification",
    )
    w.freeze_panes = "A3"
    for i, row in enumerate(
        [
            (
                "Scope",
                "792 priority records. 405 full AI audits. The remaining evidence includes incomplete reports. No estimate of error prevalence or harm.",
                "",
            ),
            (
                "Findings",
                "One row per Major finding, with a single editorial theme. Filter any sheet by the stable finding ID.",
                111,
            ),
            (
                "Reports",
                "One row per affected eligible report. Citation counts measure reach. A blank count is unknown. Ranks use the earlier focused list.",
                85,
            ),
            (
                "Comparisons",
                "Original claim, source, locator, test, limitation and independent AI challenge. Several checks can support the same finding.",
                157,
            ),
            (
                "Passages",
                "Selected examples of reuse, altered interpretation and accurate controls. The same source can appear more than once.",
                21,
            ),
            (
                "Reading the grades",
                "Major means a materially misleading inference was demonstrated. A conditional reconstruction identifies incompatibility under stated assumptions.",
                "",
            ),
            (
                "What changed",
                "A credible alternative reading of two sunitinib passages removed one earlier Major. Both are now Not major. No new audit.",
                "",
            ),
            (
                "Where to start",
                "Filter for geis52-drilon-landmark, antecedents-drilon-stability, surgery-pfs and rec37-12-31. Review the source limitations before use.",
                "",
            ),
        ],
        3,
    ):
        panel(w, i, *row)
    w.merge_cells("A11:D11")
    cell(
        w.cell(11, 1, "Editorial themes    /    count of distinct findings"),
        INK,
        "FFFFFF",
        True,
    )
    w.row_dimensions[11].height = 28
    for i, (k, v) in enumerate(
        Counter(r["theme"] for r in data("findings")).most_common(), 12
    ):
        panel(
            w,
            i,
            k,
            "One primary theme per finding, assigned after reading the results.",
            v,
        )
        w.row_dimensions[i].height = 32
    for i, title in enumerate(["Findings", "Reports", "Comparisons", "Passages"], 4):
        c = w.cell(i, 1)
        c.hyperlink = Hyperlink(
            ref=c.coordinate, location=f"'{title}'!A1", display=title
        )
    specs = [
        (
            "Findings",
            "One row per finding   •   The same report may support several findings. Full counts refer to the reports in that row.",
            "finding:Finding ID:29,summary:What changes:48,theme:Theme:26,basis:Evidence:20,interpretation:Reason for the decision:73,reports:Reports:12,full:Full:10,records:Report IDs:42,checks:Check IDs:39",
        ),
        (
            "Reports",
            "OpenAlex citations as of 20 December 2026   •   Rank from 18 December   •   Blank means unavailable. Click the report and index links.",
            "record:Report ID:30,title:Report:57,citations:Citations:14,rank_dec18:Earlier rank:15,finding_count:Findings:13,coverage:Audit status:19,year:Year:11,tier:Tier:12,findings:Finding IDs:47,source:Report link:17,openalex:Index link:17",
        ),
        (
            "Comparisons",
            "Public-source comparisons   •   Evidence type describes the check. Preserve its assumptions, scope and uncertainty.",
            "finding:Finding ID:29,reported:Reported claim:43,test:Comparison with the evidence:98,guidance:What can be used:57,source:Source:16,locator:Location:42,record:Report ID:26,basis:Evidence:23,stream:Stream:16,second_reason:Independent AI review:66,check:Check ID:26,root:Original root:28",
        ),
        (
            "Passages",
            "Selected downstream uses and controls   •   Each row describes a passage. No claim about the frequency of reuse.",
            "finding:Finding ID:29,relationship:Relationship:28,scope:Interpretation:49,source:Source:16,locator:Location:40,reported:Passage summary:45,comparison:Source comparison:65,record:Report ID:29,check_id:Check ID:24",
        ),
    ]
    checks = []
    for title, caption, columns in specs:
        fields = [
            (k, name, int(wid))
            for k, name, wid in (c.split(":") for c in columns.split(","))
        ]
        ws = wb.create_sheet(title)
        d = data(title.lower())
        banner(ws, len(fields), f"{title}    /    {len(d)} entries", caption)
        ws.freeze_panes = "B4"
        ws.print_title_rows = "1:3"
        for j, (_, heading, width) in enumerate(fields, 1):
            ws.column_dimensions[get_column_letter(j)].width = width
            cell(ws.cell(3, j, heading), "DAE7E8", INK, True)
        ws.row_dimensions[3].height = 32
        for i, row in enumerate(d, 4):
            lines = 1
            for j, (k, _, width) in enumerate(fields, 1):
                value = row[k] or None
                num = k in (
                    "reports",
                    "full",
                    "citations",
                    "rank_dec18",
                    "finding_count",
                    "year",
                )
                if num and value and value.isdecimal():
                    value = int(value)
                url = row[k] if k in ("source", "openalex") else ""
                if url:
                    value = "Open source" if k == "source" else "OpenAlex"
                c = ws.cell(i, j, value)
                if url:
                    c.hyperlink = url
                cell(
                    c,
                    PAPER if i % 2 else "FFFFFF",
                    BLUE if url else TEAL if j == 1 else INK,
                    j == 1,
                    11,
                    num or bool(url),
                )
                assert c.data_type != "f"
                checks.append((ws.title, c.coordinate, value, url))
                lines = max(
                    lines,
                    len(
                        textwrap.wrap(str(value), width=max(5, int((width - 3) * 0.85)))
                    ),
                )
            ws.row_dimensions[i].height = min(405, max(39, 15.5 * lines + 13))
        ws.auto_filter.ref = f"A3:{get_column_letter(len(fields))}{3 + len(d)}"
    wb.save(OUT)
    wb = load_workbook(OUT)
    for title, coord, v, url in checks:
        c = wb[title][coord]
        assert c.value == v and c.data_type != "f", (title, coord)
        if url:
            assert c.hyperlink.target == url
    assert len(wb.sheetnames) == 5
    wb.close()
    print(len(checks), "cells and their links verified")


if __name__ == "__main__":
    build()
