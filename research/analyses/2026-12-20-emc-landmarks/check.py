"""Verify preselected source links, bounds and workbook at this synthesis revision."""

import argparse
import csv
import io
import sys
from datetime import datetime
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from pathlib import Path

import xlsxwriter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TRACKER = ROOT.parent / "emc-review-progress"
sys.path.insert(0, str(TRACKER))
import track


def rows(path):
    with path.open(encoding="utf-8", newline="") as src:
        yield from csv.DictReader(src)


def crosswalk():
    table = list(rows(HERE / "benchmarks.csv"))
    keys = list(dict.fromkeys(x for row in table for x in row["Evidence IDs"].split()))
    selected = {}
    catalog = track.Catalogue()
    data, _ = track.collect(TRACKER, catalogue=catalog)
    assert data == list(rows(TRACKER / "progress.csv"))
    priority = {r["record"] for r in data if r["tier"] in {"Tier 1", "Tier 2"}}
    for path in sorted(ROOT.glob("2026-12-*-emc-*/evidence.csv")):
        if path.parent.name < track.BASE:
            continue
        for r in rows(path):
            key = r["id"]
            if key not in keys:
                continue
            assert key not in selected and key not in track.WITHDRAWN, key
            report = catalog.resolve(r["record"], r["report"])
            assert report in priority and r["source"].startswith("https://"), key
            selected[key] = [
                key,
                report,
                r["locator"],
                r["reported"],
                path.parent.name,
                r["source"],
            ]
    assert set(keys) == set(selected), set(keys) - set(selected)
    assert all(x["Public source"].startswith("https://") for x in table)
    return table, [selected[k] for k in keys]


def survival(n, exits):
    # E removes an event, C withdraws a participant after contributing prior time.
    assert n > len(exits) and set(exits) <= set("EC")
    return prod(
        (F(n - i - 1, n - i) for i, c in enumerate(exits) if c == "E"), start=F(1)
    )


def checks():
    drilon = list(rows(ROOT / "2026-12-13-emc-audit/drilon/table4.csv"))
    assert [
        sum(int(r[k]) for r in drilon)
        for k in ("stable_ge6mo", "stable_lt6mo", "progressive")
    ] == [8, 13, 11]
    assert 40 - 100 * F(8, 32) == 15
    italian = list(rows(ROOT / "2026-12-16-emc-systematic/surgery/data.csv"))
    early = [r for r in italian if int(r["months"]) <= 6]
    assert (len(italian), len(early), sum(int(r["surgery"]) for r in early)) == (
        11,
        6,
        2,
    )
    assert min(
        survival(11, exits)
        for exits in product("EC", repeat=6)
        if exits.count("C") >= 2
    ) == F(5, 9)
    japan = list(rows(ROOT / "2026-12-16-emc-safety/trab/rows.csv"))
    assert len(japan) == 8 and all(r["disease"] == "MCS" for r in japan[5:])
    assert min(float(r["pfs"].rstrip("*")) for r in japan[:5]) == 7.4
    assert [(r["pfs"], r["response"]) for r in japan if r["disease"] == "EMCS"] == [
        ("13.0", "SD"),
        ("7.4", "SD"),
    ]
    assert (17 + 1 + 2, 100 * F(17, 20), round(100 * F(4, 22))) == (20, 85, 18)
    mixed = survival(49, "E" * 20 + "CEC" + "E" * 4)
    assert mixed == F(29, 49) * F(27, 28) * F(22, 26) and round(100 * mixed, 2) == F(
        4829, 100
    )
    assert 2 + 18 + 2 == 22 and round(100 * F(16, 23), 1) == F(696, 10)
    assert all(round(100 * F(k, 23)) != 77 for k in range(24))
    # Same 23 starters, seven exits by six months. Half-up rounding.
    compatible = {}
    for seq in product("EC", repeat=7):
        s = survival(23, seq)
        if F(765, 1000) <= s < F(775, 1000):
            compatible["".join(seq)] = s
    assert len(compatible) == 13 and {k.count("E") for k in compatible} == {5}
    assert {k for k in compatible if k.endswith("C")} == {"ECEEEEC", "CEEEEEC"}
    assert compatible["CEEEEEC"] == F(17, 22) and compatible["ECEEEEC"] == F(374, 483)
    assert all(16 + k.count("E") == 21 for k in compatible)
    # Enumerate successes by position, allowing unknown outcomes to be failures.
    for n, lower in [(23, (13, 15)), (24, (12, 14))]:
        possible = {
            (a, a + b) for a in range(21) for b in range(3) if 0 <= 16 - a - b <= n - 22
        }
        assert lower in possible and all(
            a >= lower[0] and b >= lower[1] for a, b in possible
        )
    both = sum(
        comb(20, a) * comb(2, b) for a in range(13, 21) for b in range(3) if a + b >= 15
    )
    assert both == sum(comb(22, a) for a in range(15, 23)) == 280600
    assert round(100 * F(both, 2**22), 2) == F(669, 100)
    return [
        [
            k,
            str(v),
            f"{float(v):.3%}",
            5,
            2,
            21,
            (
                "22 if status verified at month six"
                if k.endswith("C")
                else "21 with earlier withdrawals"
            ),
        ]
        for k, v in compatible.items()
    ]


def workbook(table, trail, orders):
    buf = io.BytesIO()
    with xlsxwriter.Workbook(
        buf, {"in_memory": True, "strings_to_formulas": False, "strings_to_urls": False}
    ) as book:
        book.set_properties(
            {
                "created": datetime(2026, 12, 20),
                "title": "EMC six-month outcomes • AI-only evidence synthesis",
            }
        )

        def fmt(**kw):
            return book.add_format(
                {
                    "font_name": "Calibri",
                    "font_size": 11,
                    "valign": "vcenter",
                    "text_wrap": True,
                    **kw,
                }
            )

        title = fmt(
            bg_color="#173450", font_color="white", font_size=16, bold=True, indent=1
        )
        note = fmt(bg_color="#DCEDEA", font_color="#184845", indent=1)
        head = fmt(bg_color="#126A68", font_color="white", bold=True, indent=1)

        def body(bg):
            return [
                fmt(bg_color=bg, font_color=c, bold=i == 1, underline=i == 2, indent=1)
                for i, c in enumerate(("#24384A", "#123E56", "#145897"))
            ]

        colors = [body("#F0F5F8"), body("#FFFFFF")]

        def sheet(name, caption, sub, headers, data, widths, height):
            ws = book.add_worksheet(name)
            ws.hide_gridlines(2)
            ws.set_landscape()
            ws.set_paper(8)
            ws.fit_to_pages(1, 0)
            ws.set_zoom(80)
            ws.freeze_panes(4, 1)
            ws.repeat_rows(0, 3)
            ws.set_footer(
                "&LEMC    /    AI-only synthesis    /    20 December 2026&R&P"
            )
            for i, w in enumerate(widths):
                ws.set_column(i, i, w)
            for i, (line, style, h) in enumerate(
                [(caption, title, 36), (sub, note, 40)]
            ):
                ws.merge_range(i, 0, i, len(headers) - 1, line, style)
                ws.set_row(i, h)
            ws.set_row(2, 6)
            ws.set_row(3, 33)
            ws.write_row(3, 0, headers, head)
            ws.autofilter(3, 0, 3 + len(data), len(headers) - 1)
            for i, row in enumerate(data, 4):
                assert len(row) == len(headers)
                ws.set_row(i, height)
                styles = colors[i % 2]
                for j, v in enumerate(row):
                    if str(v).startswith("https://"):
                        ws.write_url(i, j, v, styles[2], "Open source")
                    else:
                        ws.write(i, j, v, styles[int(j == 0)])

        sheet(
            "Benchmarks",
            "01    Six-month outcomes in extraskeletal myxoid chondrosarcoma",
            "AI-only synthesis   /   20 December 2026     •     Rows describe endpoints, versions or uses of evidence. Several refer to the same people. PFS means progression-free survival. Compare definitions before comparing percentages.",
            list(table[0]),
            [list(x.values()) for x in table],
            [29, 24, 39, 42, 47, 26, 19],
            111,
        )
        sheet(
            "Sensitivity",
            "02    Can 16 of 23 and 77% coexist?",
            "Illustrations only. E means progression or death and C means censoring. All 23 enter together on the analysis clock. Seven exits leave 16 still observed. These 13 orders out of 128 fit the rounded estimate under ordinary Kaplan–Meier. They have no assigned probabilities.",
            [
                "Exit order",
                "Exact estimate",
                "Kaplan–Meier",
                "Events",
                "Censors",
                "Known outcomes if all exits precede six months",
                "If only the final exit can be a censor exactly at six months",
            ],
            orders,
            [21, 23, 23, 16, 16, 35, 46],
            43,
        )
        sheet(
            "Evidence",
            "03    Public sources and stable evidence IDs",
            "Look up each ID in the named analysis folder’s evidence.csv. Source wording is summarized. The Benchmarks sheet gives the synthesis judgment. A quoted value may have been challenged or may only describe a different endpoint.",
            [
                "Evidence ID",
                "Canonical record",
                "Locator",
                "Claim under review",
                "Analysis folder",
                "Public link",
            ],
            trail,
            [24, 33, 48, 54, 37, 20],
            99,
        )
    return buf.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    table, trail = crosswalk()
    orders = checks()
    content = workbook(table, trail, orders)
    path = HERE / "EMC-six-month-benchmarks.xlsx"
    if args.write:
        path.write_bytes(content)
    assert content == path.read_bytes()
    print(
        len(table),
        "rows,",
        len(trail),
        "linked checks,",
        len(orders),
        "compatible orders. Workbook verified.",
    )
