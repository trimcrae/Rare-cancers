"""Reopen the reader workbook and exercise a hypothetical next packet in isolation."""

import csv
import tempfile
from pathlib import Path

import openpyxl
from track import (
    BOOK,
    HERE,
    LEDGER,
    STATES,
    Catalogue,
    apply_decision,
    collect,
    paired_batch,
    read,
)
from workbook import COLUMNS


def require_failure(action):
    try:
        action()
    except ValueError:
        return
    raise AssertionError("Invalid example was accepted")


def check_book():
    rows, _ = collect(HERE)
    assert rows == read(HERE / LEDGER)
    assert len({r["record"] for r in rows}) == len(rows)
    book = openpyxl.load_workbook(HERE / BOOK)
    original, added = [
        [r for r in rows if r["origin"] == label]
        for label in ("Original", "Additional")
    ]
    assert len(original) == 2930 and len(original) + len(added) == len(rows)
    assert sum(r["named"] == "Yes" for r in original) == 481
    assert sum(r["clinical"] == "Yes" for r in original) == 629
    assert sum(r["paired"] == "Yes" for r in original) >= 2121
    assert sum(int(r["checks"]) for r in rows) >= 1479
    assert sum(int(r["checks"]) > 0 for r in rows) >= 236
    for name, group in [
        ("Original inventory", original),
        ("Additional records", added),
    ]:
        sheet = book[name]
        assert (
            sheet.auto_filter.ref
            and sheet.freeze_panes
            and sheet.max_row == len(group) + 3
        )
        for cells, r in zip(sheet.iter_rows(min_row=4), group, strict=True):
            for cell, (key, _, _) in zip(cells, COLUMNS, strict=True):
                assert cell.data_type != "f"
                if key == "any_check":
                    assert cell.value == ("Yes" if int(r["checks"]) else "No")
                elif key == "checks":
                    assert cell.value == int(r[key])
                elif key in ("source", "evidence"):
                    url = cell.hyperlink
                    target = (
                        (url.target + ("#" + url.location if url.location else ""))
                        if url
                        else ""
                    )
                    assert target == r[key], (r["record"], key, target)
                else:
                    assert (cell.value or "") == r[key], (r["record"], key)
    summary = book["Overview"]
    for i, status in enumerate(STATES, 12):
        assert summary.cell(i, 1).value == status
        for col, group in enumerate((original, added, rows), 2):
            assert summary.cell(i, col).value == sum(
                r["status"] == status for r in group
            )
    assert summary["D17"].value == len(rows)
    assert summary["D18"].value == sum(r["human"] == "Verified" for r in rows)
    for i, group in enumerate(
        (
            original,
            [r for r in original if r["named"] == "Yes"],
            [r for r in original if r["clinical"] == "Yes"],
        ),
        4,
    ):
        assert summary.cell(i, 3).value == len(group)
        assert summary.cell(i, 2).value == sum(
            (r["paired"] == "Yes" if i == 4 else int(r["checks"]) > 0) for r in group
        )
    print(
        "Validated workbook links, filters, status totals and every record against the ledgers."
    )


def exercise(root):
    cat = Catalogue()
    k = cat.register({"record": "sample", "doi": "example"})
    assert cat.resolve("linked:EXAMPLE") == k
    assert cat.register({"record": "another-key", "doi": "example"}) == k
    cat.register({"record": "other"})
    require_failure(lambda: cat.register({"record": "other", "doi": "example"}))
    (root / "roster.csv").write_text("rank,record\n1,sample\n")
    (root / "decisions.csv").write_text("rank,record,code_pair\n1,sample,PU\n")
    votes = root / "votes.csv"
    votes.write_text("rank,reader,code\n1,A,P\n1,A,U\n")
    require_failure(lambda: list(paired_batch(root, cat)))
    votes.write_text("rank,reader,code\n1,A,P\n1,B,U\n")
    assert list(paired_batch(root, cat)) == [k]
    row = {"record": k, "checks": "1", "paired": "Yes"}
    d = {
        "status": "Fully audited",
        "eligibility": "Eligible",
        "human": "Pending",
        "checks_at_review": "1",
        "dossier": "log.csv",
        "note": "Example",
        "next_step": "",
    }
    file = root / d["dossier"]
    with file.open("w") as f:
        w = csv.writer(f)
        w.writerow(["record", "area", "locator", "assessment", "outcome"])
        w.writerow([k, "text", "p1", "Example", "Checked"])
    require_failure(lambda: apply_decision(row, d, root))
    with file.open("a") as f:
        for area in ["tables", "figures", "supplements", "linked sources", "results"]:
            csv.writer(f).writerow([k, area, "p1", "Example", "Checked"])
    apply_decision(row, d, root)
    assert row["status"] == "Fully audited" and row["human"] == "Pending"
    require_failure(lambda: apply_decision(dict(row, checks="2"), d, root))
    require_failure(lambda: apply_decision(row, dict(d, human="Verified"), root))
    require_failure(lambda: apply_decision(row, dict(d, status="Excluded"), root))
    require_failure(lambda: apply_decision(row, dict(d, status="Inaccessible"), root))
    print(
        "Verified alias handling, separate votes and safeguards for completion, access, exclusion and human review."
    )


if __name__ == "__main__":
    check_book()
    with tempfile.TemporaryDirectory() as tmp:
        exercise(Path(tmp))
