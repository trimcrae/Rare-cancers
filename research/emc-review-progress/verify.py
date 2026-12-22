"""Reopen the reader workbook and exercise a hypothetical next packet in isolation."""

import csv
import hashlib
import json
import shutil
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET

import openpyxl
from available_queue import acquisition_gaps, actionable
from batch import SIGNAL, challenge, compare, sample, tier_changes
from track import (
    BOOK,
    HERE,
    LEDGER,
    NAME,
    STATES,
    Catalogue,
    active_flag,
    apply_access,
    apply_available,
    apply_decision,
    apply_materiality,
    attach_flags,
    collect,
    merge_deposits,
    original_aliases,
    original_groups,
    paired_batch,
    read,
    text_access,
)
from verify_texts import check_component
from workbook import COLUMNS, DECISIONS, write_workbook


def require_failure(action):
    try:
        action()
    except ValueError:
        return
    raise AssertionError("Invalid example was accepted")


def check_tiers(sheet, rows):
    def check_rate(i, count, size):
        cell = sheet.cell(i, 4)
        assert cell.number_format == "0.00%"
        if size:
            assert cell.data_type == "n" and abs(cell.value - count / size) < 1e-12
        else:
            assert cell.value == "—"

    for r in rows:
        assert (r["tier"] == "Excluded") == (r["status"] == "Excluded")
        assert r["tier_review"] in ("Provisional", "Reviewed", "Excluded")
        assert r["targeted"] in ("Yes", "No")
        assert r["recent"] in ("Yes", "No", "Unknown")
    assert sheet["H3"].value == "Full text on hand"
    assert sheet["I3"].value == "Open with text"
    for i, label in enumerate(("Tier 1", "Tier 2", "Tiers 1 + 2"), 4):
        tiers = ("Tier 1", "Tier 2") if i == 6 else (label,)
        group = [r for r in rows if r["tier"] in tiers]
        texts = [r for r in group if r["text_on_hand"] == "Yes"]
        assert sheet.cell(i, 8).value == len(texts)
        ranked = [
            r
            for r in group
            if r["citation_rank"] and int(r["citation_rank"]) in range(1, 101)
        ]
        assert [sheet.cell(i + 21, j).value for j in range(1, 7)] == [
            label,
            len(ranked),
            sum(r["text_on_hand"] == "Yes" for r in ranked),
            sum(r["text_on_hand"] == "Unconfirmed" for r in ranked),
            sum(r["available_basis"] == "Access exhausted" for r in ranked),
            sum(r["status"] == "Fully audited" for r in ranked),
        ]
        assert sheet.cell(i, 9).value == sum(
            r["available_exhausted"] != "Yes" for r in texts
        )
        audited = sum(r["status"] == "Fully audited" for r in group)
        assert sheet.cell(i, 1).value == label
        assert sheet.cell(i, 2).value == len(group)
        assert sheet.cell(i, 3).value == audited
        check_rate(i, audited, len(group))
        all_available = sum(r["available_exhausted"] == "Yes" for r in group)
        assert sheet.cell(i, 10).value == all_available
        access = sum(r.get("available_basis") == "Access exhausted" for r in group)
        available = sum(
            r.get("available_basis") == "Audited to available evidence" for r in group
        )
        assert sheet.cell(i, 12).value == all_available - audited - access == available
        outstanding = [r for r in group if r["available_exhausted"] != "Yes"]
        with_text = sum(r["text_on_hand"] == "Yes" for r in outstanding)
        assert [sheet.cell(i + 5, j).value for j in range(1, 7)] == [
            label,
            len(outstanding),
            with_text,
            len(outstanding) - with_text,
            available,
            access,
        ]
        assert sheet.cell(i, 11).number_format == "0.00%"
        if group:
            assert abs(sheet.cell(i, 11).value - all_available / len(group)) < 1e-12
        else:
            assert sheet.cell(i, 11).value == "—"
        impact_totals = []
        for field in ("major_roots",):
            affected = [r for r in group if r.get(field)]
            complete = [r for r in affected if r["status"] == "Fully audited"]
            for subset in (affected, complete):
                impact_totals.append(
                    len({v for r in subset for v in r[field].split("|")})
                )
            impact_totals.extend([len(affected), len(complete)])
            assert [
                sheet.cell(i + 26, col).value for col in range(2, 6)
            ] == impact_totals
        assert sheet.cell(i, 5).value == sum(bool(r.get("major_roots")) for r in group)
        assert sheet.cell(i, 6).value == sum(
            bool(r.get("major_roots")) and r["status"] == "Fully audited" for r in group
        )
        assert sheet.cell(i, 7).value == sum(
            r["tier_review"] == "Provisional" for r in group
        )
    assert sheet["B13"].value == sum(r["tier"] == "Unassigned" for r in rows)
    assert sheet["B14"].value == sum(r["status"] == "Excluded" for r in rows)
    assert sheet["B15"].value == len(rows)
    assert sheet["C15"].value == sum(r["text_on_hand"] == "Yes" for r in rows)
    assert all(c.value != "Tier 3" for c in sheet["A"])


def check_original_alias():
    alias = "10.1097/00006123-199208000-00021"
    key = "PMID:1513440"
    aliases = original_aliases(HERE)
    assert aliases[alias] == key
    catalog = "W7241408515"
    meeting = "DOI:10.1302/1358-992x.2020.11.005"
    assert aliases[catalog] == meeting
    analyses = HERE.parent / "analyses"
    cat = Catalogue()
    named, _, paired, initial, _ = original_groups(analyses, cat, aliases)
    frozen = {
        x["record"] for x in read(analyses / "2026-12-16-emc-systematic/inventory.csv")
    }
    assert set(cat.records) == (frozen - aliases.keys()) | set(aliases.values())
    advance, issue = "10.1038/sj.modpathol.3800036", "PMID:14657948"
    assert {advance, issue} <= frozen and aliases[advance] == issue
    assert advance not in cat.records and issue in named & paired & initial
    assert cat.resolve(advance) == cat.resolve("10.1038/modpathol.3800036") == issue
    assert meeting in named & paired and meeting not in frozen
    assert cat.resolve(catalog) == cat.resolve(meeting[4:]) == meeting
    assert cat.records[meeting]["origin"] == "Original"
    english, ishiwa = "W2887178338", "DOI:10.14924/dermatol.105.1769"
    assert aliases[english] == cat.resolve(english) == cat.resolve(ishiwa[4:]) == ishiwa
    assert english not in cat.records and ishiwa in named & paired & initial
    retained = cat.records[ishiwa]
    assert retained["title"] == "A Case of Extraskeletal Myxoid Chondrosarcoma"
    assert retained["year"] == "1995"
    # The candidate uses the frozen English title. Preserve the native citation too.
    additions = analyses / "2026-12-17-emc-treatment/additions/records.csv"
    assert [
        (r["title"], r["year"]) for r in read(additions) if r["record"] == ishiwa
    ] == [("骨外性粘液型軟骨肉腫の1例", "1995")]
    require_failure(lambda: original_groups(analyses, Catalogue(), {alias: meeting}))
    require_failure(lambda: original_groups(analyses, Catalogue(), {meeting: key}))
    assert alias not in cat.records and key in named & paired & initial
    for value in (alias, key, "1513440", "doi:10.1227/00006123-199208000-00021"):
        assert cat.resolve(value) == key
    require_failure(lambda: original_groups(analyses, Catalogue(), {alias: "unknown"}))
    pending = {"status": "Pending", "checks": "0", "paired": "Yes", "clinical": "Yes"}
    old = {alias: pending, key: dict(pending, clinical="No")}
    current = {key: pending}
    change = compare(old, current)
    assert change["merged"] == 1 and change["added"] == change["net_full"] == 0
    require_failure(lambda: compare(old, {key: old[key]}))
    require_failure(lambda: compare(old, {alias: pending}))
    require_failure(
        lambda: compare({alias: dict(pending, checks="1"), key: pending}, current)
    )


def check_deposit():
    alias = "DOI:10.13140/rg.2.2.12815.25769"
    key = "10.55920/2771-019x/1036"
    assert original_aliases(HERE, "deposit_aliases.csv")[alias] == key
    cat = Catalogue()
    cat.register({"record": key, "year": "2021"}, original=True)
    cat.register({"record": alias, "year": "2021"})
    require_failure(lambda: merge_deposits(cat, {key: alias}))
    require_failure(lambda: merge_deposits(cat, {alias: "unknown"}))
    cat.records[alias]["year"] = "2020"
    require_failure(lambda: merge_deposits(cat, {alias: key}))
    cat.records[alias]["year"] = "2021"
    merge_deposits(cat, {alias: key})
    assert cat.resolve(alias[4:]) == key and set(cat.records) == {key}
    row = {"status": "Partial", "checks": "8", "origin": "Original"}
    old = {alias: dict(row, checks="3", origin="Additional"), key: row}
    require_failure(lambda: compare(old, {key: dict(row, checks="10")}))
    assert compare(old, {key: dict(row, checks="11")})["merged"] == 1


def check_book():
    check_deposit()
    rows, _ = collect(HERE)
    assert rows == read(HERE / LEDGER)
    # The original screen and the four checks on the later DOI must coexist.
    (ishiwa,) = (r for r in rows if r["record"] == "DOI:10.14924/dermatol.105.1769")
    assert ishiwa["origin"] == "Original" and int(ishiwa["checks"]) >= 4
    assert ishiwa["paired"] == ishiwa["initial_clinical"] == ishiwa["named"] == "Yes"
    manual = {x["record"]: x for x in read(HERE / "text_receipts.csv")}
    assert set(manual) <= {x["record"] for x in rows}
    for x in rows:
        documented = (
            x["archived"] == "Yes"
            or x["record"] in manual
            or x["status"] == "Fully audited"
        )
        assert x["text_on_hand"] == ("Yes" if documented else "Unconfirmed")
        assert bool(x["text_basis"]) == documented
        if x["record"] in manual:
            assert x["text_link"] == manual[x["record"]]["url"]
    assert len({r["record"] for r in rows}) == len(rows)
    book = openpyxl.load_workbook(HERE / BOOK)
    original, added = [
        [r for r in rows if r["origin"] == label]
        for label in ("Original", "Additional")
    ]
    # Keep the source census fixed. Compare each canonical ID after reviewed merges.
    frozen = read(HERE.parent / "analyses/2026-12-16-emc-systematic/inventory.csv")
    aliases = original_aliases(HERE)
    source = {r["record"] for r in frozen}
    named = {r["record"] for r in frozen if NAME.search(r["title"])}
    assert len(frozen) == len(source) == 2930 and len(named) == 481
    assert {r["record"] for r in original} == {aliases.get(k, k) for k in source}
    assert len(original) + len(added) == len(rows)
    assert {r["record"] for r in original if r["named"] == "Yes"} == {
        aliases.get(k, k) for k in named
    }
    assert sum(r["clinical"] == "Yes" for r in original) == 629
    assert sum(r["paired"] == "Yes" for r in original) >= 2121
    assert sum(int(r["checks"]) for r in rows) >= 1479
    assert sum(int(r["checks"]) > 0 for r in rows) >= 236
    for name, group in [
        ("Original inventory", original),
        ("Additional records", added),
        (
            "Full audit list",
            sorted(
                [r for r in rows if r["tier"] in ("Tier 1", "Tier 2")],
                key=lambda r: (
                    r["tier"],
                    r["available_exhausted"] == "Yes",
                    r["status"] == "Fully audited",
                    int(r["citation_rank"] or 10**9),
                    r["record"],
                ),
            ),
        ),
        (
            "Citation top 100",
            sorted(
                [r for r in rows if r["citation_rank"]],
                key=lambda r: int(r["citation_rank"]),
            )[:100],
        ),
    ]:
        sheet = book[name]
        assert (
            sheet.auto_filter.ref
            == f"A3:{openpyxl.utils.get_column_letter(len(COLUMNS))}{len(group) + 3}"
            and sheet.freeze_panes
            and sheet.max_row == len(group) + 3
        )
        assert [cell.value for cell in sheet[3]] == [label for _, label, _ in COLUMNS]
        for cells, r in zip(sheet.iter_rows(min_row=4), group, strict=True):
            for cell, (key, _, _) in zip(cells, COLUMNS, strict=True):
                assert cell.data_type != "f"
                if key == "any_check":
                    assert cell.value == ("Yes" if int(r["checks"]) else "No")
                elif key in ("checks", "conflicts"):
                    assert cell.value == int(r[key])
                elif key in ("citations", "citation_rank"):
                    assert cell.value == (int(r[key]) if r[key] else None)
                elif key in ("source", "evidence", "text_link"):
                    url = cell.hyperlink
                    target = (
                        (url.target + ("#" + url.location if url.location else ""))
                        if url
                        else ""
                    )
                    assert target == r[key], (r["record"], key, target)
                else:
                    assert (cell.value or "") == r[key], (r["record"], key)
    assert book.sheetnames[:4] == ["Tiers", "Findings", "Impact review", "Progress"]
    check_tiers(book["Tiers"], rows)
    graded = {r["record"]: r for r in rows if r["review_basis"]}
    sheet = book["Audit decisions"]
    assert sheet.max_row == len(graded) + 3
    assert sheet.auto_filter.ref and sheet.freeze_panes
    assert [cell.value for cell in sheet[3]] == [label for _, label, _ in DECISIONS]
    for cells in sheet.iter_rows(min_row=4):
        record = graded.pop(cells[0].value)
        for cell, (key, _, _) in zip(cells, DECISIONS, strict=True):
            if key in ("source", "evidence"):
                assert cell.hyperlink.target == record[key]
            else:
                assert (cell.value or "") == record[key]
    assert not graded
    sheet = book["Tiers"]
    for i, name in enumerate(("Tier 1", "Tier 2", "Tiers 1 + 2"), 20):
        tiers = {"Tier 1", "Tier 2"} if i == 22 else {name}
        group = [r for r in rows if r["tier"] in tiers]
        assert sheet.cell(i, 1).value == name
        for j, outcome in enumerate(
            ("Earlier full audit", "Complete", "Complete with limitations", "Blocked"),
            2,
        ):
            assert sheet.cell(i, j).value == sum(
                r["audit_outcome"] == outcome for r in group
            )
        assert (
            sum(sheet.cell(i, j).value for j in (2, 3, 4))
            == sheet.cell(i - 16, 3).value
        )
        for j, action in enumerate(
            ("Check available evidence", "Await new evidence"), 6
        ):
            assert sheet.cell(i, j).value == sum(
                r["review_action"] == action for r in group
            )
    progress = book["Progress"]
    for column, group in enumerate((original, added, rows), 2):
        audited = sum(r["status"] == "Fully audited" for r in group)
        excluded = sum(r["status"] == "Excluded" for r in group)
        remaining = sum(
            r["status"] in ("Pending", "Partial", "Inaccessible") for r in group
        )
        assert [progress.cell(i, column).value for i in range(5, 10)] == [
            audited + excluded,
            len(group),
            remaining,
            audited,
            excluded,
        ]
        if group:
            assert (
                abs(progress.cell(4, column).value - (1 - remaining / len(group)))
                < 1e-12
            )
        assert (
            progress.cell(10, column).value + progress.cell(11, column).value
            == remaining
        )
        assert progress.cell(12, column).value == sum(
            r["paired"] == "Yes" for r in group
        )
        assert progress.cell(13, column).value == sum(
            bool(r.get("major_roots")) for r in group
        )
        partial = [r for r in group if r["status"] == "Partial"]
        assert [progress.cell(i, column).value for i in (25, 26, 27)] == [
            sum(int(r["checks"]) == 1 for r in partial),
            sum(r["eligibility"] == "Pending" for r in partial),
            sum(r["eligibility"] == "Eligible" for r in partial),
        ]
        assert progress.cell(28, column).value == sum(
            int(r["checks"]) >= 10 for r in partial
        )
        assert progress.cell(26, column).value + progress.cell(27, column).value == len(
            partial
        )
    for i, state in enumerate(
        ["Fully audited", "Partial", "Excluded", "Inaccessible", "Total"], 18
    ):
        g = [
            r
            for r in rows
            if int(r["checks"]) and (state == "Total" or r["status"] == state)
        ]
        assert [progress.cell(i, c).value for c in range(1, 5)] == [
            state,
            len(g),
            sum(int(r["checks"]) for r in g),
            sum(int(r["conflicts"]) for r in g),
        ]
    for c in (2, 3, 4):
        assert (
            sum(progress.cell(i, c).value for i in range(18, 22))
            == progress.cell(22, c).value
        )
    assert all(0 <= int(r["conflicts"]) <= int(r["checks"]) for r in rows)
    summary = book["Overview"]
    for i, status in enumerate(STATES, 12):
        assert summary.cell(i, 1).value == status
        for col, group in enumerate((original, added, rows), 2):
            assert summary.cell(i, col).value == sum(
                r["status"] == status for r in group
            )
    assert summary["D17"].value == len(rows)
    assert summary["D18"].value == sum(bool(r.get("major_roots")) for r in rows)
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
        "Validated tier coverage, workbook links, filters, status totals and every record against the ledgers."
    )


def exercise(root):
    for pattern in ("tier*.csv", "citation*.csv"):
        for path in HERE.glob(pattern):
            shutil.copyfile(path, root / path.name)
    cat = Catalogue()
    k = cat.register({"record": "sample", "doi": "example"})
    assert cat.resolve("linked:EXAMPLE") == k
    assert cat.register({"record": "another-key", "doi": "example"}) == k
    cat.register({"record": "other"})
    require_failure(lambda: cat.register({"record": "other", "doi": "example"}))
    for row in cat.records.values():
        row["status"] = "Pending"
    receipt = root / "text_receipts.csv"
    header = "record,url,sha256,bytes,locator\n"
    line = "sample,https://example.org/main," + "a" * 64 + ",123,pages 1 to 9\n"
    receipt.write_text(header + line)
    text_access(root, cat, {})
    assert (
        cat.records[k]["text_on_hand"] == "Yes"
        and cat.records[k]["status"] == "Pending"
    )
    assert cat.records["other"]["text_on_hand"] == "Unconfirmed"
    for invalid in (
        line.replace("a" * 64, "bad"),
        line.replace("sample", "unknown"),
        line.replace(",123,", ",0,"),
        line + line.replace("sample", "example"),
    ):
        receipt.write_text(header + invalid)
        require_failure(lambda: text_access(root, cat, {}))
    roster = root / "roster.csv"
    roster.write_text(
        "rank,record,title,abstract,origin\n1,sample,Title,yes,collector\n"
    )
    decisions = root / "decisions.csv"
    decisions.write_text(
        "rank,record,code_pair,material_pair,route,rationale\n1,sample,PU,N?,retrieve,Check full text\n"
    )
    votes = root / "votes.csv"
    header = "rank,reader,code,material\n"
    for second in ("1,a,U,?", "1,collector,U,?", "1,B,U,N", "1,B,X,?", "2,B,U,?", ""):
        votes.write_text(header + "1,A,P,N\n" + second)
        require_failure(lambda: list(paired_batch(root, cat)))
    votes.write_text(header + "1,A,P,N\n1,B,U,?\n")
    assert list(paired_batch(root, cat)) == [k]
    with votes.open("a") as f:
        f.write("2,C,P,N\n2,D,U,?\n")
    with roster.open("a") as f:
        f.write("2,example,Title,yes,collector\n")
    with decisions.open("a") as f:
        f.write("2,example,PU,N?,retrieve,Check full text\n")
    require_failure(lambda: list(paired_batch(root, cat)))
    row = {"record": k, "checks": "1", "paired": "Yes"}
    d = {
        "status": "Fully audited",
        "eligibility": "Eligible",
        "human": "Not required",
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
    assert row["status"] == "Fully audited" and row["human"] == "Not required"
    require_failure(lambda: apply_decision(dict(row, checks="2"), d, root))
    require_failure(lambda: apply_decision(row, dict(d, human="Verified"), root))
    require_failure(lambda: apply_decision(row, dict(d, status="Excluded"), root))
    require_failure(lambda: apply_decision(row, dict(d, status="Inaccessible"), root))
    print(
        "Verified alias handling, separate votes and safeguards for completion, access, exclusion and human review."
    )


def exercise_components():
    root = ET.fromstring(
        "<article><body><sec><p>01</p><p>First title</p><p>Results</p>"
        "<p>02</p><p>Second title</p><p>Methods</p><p>03</p></sec></body></article>"
    )
    first = {
        "file": "PMC1",
        "code": "01",
        "record": "ABS:PMC1:01",
        "start": "0",
        "end_exclusive": "3",
        "next_code": "02",
    }
    check_component(root, first, "First title")
    check_component(
        root,
        dict(
            first,
            code="02",
            record="ABS:PMC1:02",
            start="3",
            end_exclusive="6",
            next_code="03",
        ),
        "Second title",
    )
    require_failure(lambda: check_component(root, first, "Second title"))
    require_failure(
        lambda: check_component(root, dict(first, record="ABS:PMC1:02"), "First title")
    )
    require_failure(
        lambda: check_component(root, dict(first, end_exclusive="6"), "First title")
    )
    root.find("body/sec").insert(2, ET.Element("fig"))
    require_failure(lambda: check_component(root, first, "First title"))
    print("Verified abstract titles, identifiers, boundaries and intervening displays.")


def exercise_flags():
    check = {"id": "a", "stream": "primary", "status": "conflict_as_printed"}
    assert active_flag(check) and active_flag(dict(check, stream="secondary"))
    for change in (
        {"id": "cranialaudit-15"},
        {"status": "unresolved"},
        {"status": "compatible"},
        {"stream": "downstream"},
        {"stream": "mixed_context"},
    ):
        assert not active_flag(check | change)
    example = {"record": "a", "eligibility": "Eligible"}
    attach_flags(example, ["x", "y", "x"])
    assert example["flagged"] == "Yes" and example["flag_roots"] == "x|y"
    for eligibility in ("Pending", "Ineligible"):
        example["eligibility"] = eligibility
        attach_flags(example, {"x"})
        assert example["flagged"] == example["flag_roots"] == ""


def exercise_tiers(root):
    """Include an empty tier, overlapping coverage and a targeted-only record."""
    row = dict.fromkeys((key for key, _, _ in COLUMNS), "")
    row.update(
        origin="Original",
        checks="1",
        conflicts="0",
        recent="Unknown",
        tier_review="Reviewed",
        tier="Tier 3",
        status="Partial",
        targeted="No",
    )
    examples = [
        dict(row, tier="Tier 1", status="Fully audited"),
        dict(row, tier="Tier 1", tier_review="Provisional"),
        dict(row, status="Fully audited", targeted="Yes"),
        dict(row, status="Fully audited"),
        dict(row, targeted="Yes"),
        row,
        dict(row, tier="Unassigned", tier_review="Provisional"),
        dict(row, tier="Excluded", status="Excluded", tier_review="Excluded"),
    ]
    for i, r in enumerate(examples):
        r["record"] = f"example-{i}"
        r["available_exhausted"] = "Yes" if r["status"] == "Fully audited" else "No"
        r["text_on_hand"] = "Yes" if i in {0, 1, 2, 3, 7} else "Unconfirmed"
    for i in (0, 1, 4):
        examples[i].update(
            eligibility="Eligible",
            flagged="Yes",
            flag_roots="x|y",
            checks="2",
            conflicts="2",
        )
    examples[0]["major_roots"] = "x"
    examples[1]["major_roots"] = "y"
    examples[0]["citation_rank"] = "1"
    examples[1]["citation_rank"] = "100"
    path = root / BOOK
    write_workbook(path, examples, "2026-12-18")
    book = openpyxl.load_workbook(path)
    check_tiers(book["Tiers"], examples)
    assert book["Tiers"]["E6"].value == 2
    assert book["Tiers"]["D6"].value == 0.5
    assert book["Tiers"]["B11"].value == book["Tiers"]["C11"].value == 1
    assert book["Progress"]["D4"].value == 0.5
    examples[1].update(
        status="Inaccessible",
        text_on_hand="Unconfirmed",
        available_exhausted="Yes",
        available_basis="Access exhausted",
    )
    write_workbook(path, examples, "2026-12-19")
    covered = openpyxl.load_workbook(path)["Tiers"]
    check_tiers(covered, examples)
    assert covered["B11"].value == 0 and covered["F11"].value == 1
    assert [covered.cell(27, j).value for j in range(2, 7)] == [2, 1, 1, 1, 1]
    assert covered["D6"].value == 0.5 and covered["K6"].value == 1
    examples[-1]["tier"] = "Tier 1"
    require_failure(lambda: write_workbook(path, examples, "2026-12-18"))


def exercise_access():
    from tiers import priority_counts

    row = {
        "record": "k",
        "status": "Inaccessible",
        "tier": "Tier 1",
        "paired": "Yes",
        "text_on_hand": "Unconfirmed",
        "text_link": "",
        "checks": "0",
        "review_action": "",
        "review_basis": "",
        "available_exhausted": "No",
        "next_step": "Open copy appears",
        "source": "https://example.org/x",
    }
    item = {
        "record": "k",
        "date": "2026-12-19",
        "tier": "Tier 1",
        "checks_at_review": "0",
        "version": "Final",
        "source": row["source"],
        "public_checks": "Publisher, OA indexes, repositories and versions",
        "coverage": "All public metadata reviewed",
        "gap": "No free copy",
        "decision": "Access exhausted",
        "reviewer": "A",
        "challenger": "B",
        "challenge": "Confirmed no public copy following the dated comparisons in section 1",
        "reopen_on": row["next_step"],
    }

    def apply(*items, **updates):
        records = {"k": row | updates}
        apply_access(records, {"k": {"date": item["date"]}}, items)
        return records["k"]

    assert priority_counts([apply()]) == [1, 0, 1, 0, 0]
    base = dict(row, clinical="No", clinical_table="No", citation_rank="")
    cases = [
        dict(base, record="second", tier="Tier 2", citation_rank="1"),
        dict(base, record="unranked", citation_rank="101", clinical="Yes"),
        dict(base, record="first", citation_rank="100"),
        dict(base, record="old", tier="Tier 3"),
        dict(base, record="done", available_exhausted="Yes"),
        dict(
            base, record="held", review_action="Await new evidence", citation_rank="2"
        ),
        dict(base, record="ready", text_on_hand="Yes"),
    ]
    assert [r["record"] for r in acquisition_gaps(cases)] == [
        "held",
        "first",
        "unranked",
        "second",
    ]
    result = apply(item)
    assert (
        result["status"] == "Inaccessible"
        and result["review_action"] == "Await new evidence"
    )
    assert priority_counts([result]) == [0, 0, 0, 0, 1]
    with tempfile.TemporaryDirectory() as tmp:
        packet = Path(tmp)
        (packet / "evidence.csv").write_text("record,id,source,locator,status,stream\n")
        tasks, flags = challenge(packet, {"k": row}, {"k": result})
        assert flags["access_to_check"] == 1
        assert tasks == [{"task": "report", "record": "k", "source": row["source"]}]
        assert challenge(packet, {"k": result}, {"k": result})[0] == []
    assert apply(item, status="Partial")["status"] == "Partial"
    assert (
        apply(dict(item, tier="Tier 2"), tier="Tier 2")["available_exhausted"] == "Yes"
    )
    delta = compare({"k": row}, {"k": result})
    assert delta["new_access_exhausted"] == delta["net_exhausted"] == 1
    assert delta["new_audits"] == delta["additional_partials"] == 0
    assert compare({"k": result}, {"k": row})["left_access_exhausted"] == 1
    require_failure(lambda: apply(item, item))
    for k, val in (
        ("tier", "Tier 3"),
        ("checks", "1"),
        ("text_link", "https://example.org/new"),
        ("text_on_hand", "Yes"),
        ("paired", "No"),
        ("status", "Fully audited"),
        ("status", "Excluded"),
        ("status", "Pending"),
        ("review_action", "Check available evidence"),
        ("available_exhausted", "Yes"),
        ("next_step", "Other"),
    ):
        require_failure(lambda k=k, val=val: apply(item, **{k: val}))
    for k, val in (
        ("challenger", "a"),
        ("public_checks", ""),
        ("date", "2026-12-20"),
        ("challenge", ""),
        ("challenge", "Disputed, author manuscript located"),
        ("coverage", ""),
        ("decision", "Blocked"),
        ("source", "local.pdf"),
    ):
        require_failure(lambda k=k, val=val: apply(dict(item, **{k: val})))


def exercise_available():
    item = {
        "record": "k",
        "date": "2026-12-19",
        "checks_at_review": "4",
        "text_link": "https://example.org/1",
        "coverage": "Sections and displays",
        "sha256": "a" * 64,
        "gap": "Missing attachment",
        "reopen_on": "Publication of supplement",
    }
    partial = {
        "status": "Partial",
        "paired": "Yes",
        "audit_outcome": "Blocked",
        "review_action": "Await new evidence",
        "text_on_hand": "Yes",
        "text_link": item["text_link"],
        "checks": "4",
        "next_step": item["reopen_on"],
        "gap": item["gap"],
    }

    def run(*items, **updates):
        rows = {"k": partial | updates, "f": {"status": "Fully audited"}}
        apply_available(rows, {"k": {"date": item["date"]}}, items, {"k": "a" * 64})
        assert rows["f"]["available_exhausted"] == "Yes"
        return rows["k"]["available_exhausted"]

    assert run() == "No" and run(item) == "Yes"
    require_failure(lambda: run(item, item))
    for k, v in (
        ("checks", "5"),
        ("text_link", "other"),
        ("text_on_hand", "Unconfirmed"),
        ("status", "Excluded"),
        ("status", "Fully audited"),
        ("paired", "No"),
        ("review_action", "Check available evidence"),
        ("next_step", "Check more"),
        ("gap", "Changed"),
    ):
        require_failure(lambda k=k, v=v: run(item, **{k: v}))
    require_failure(lambda: run(dict(item, sha256="b" * 64)))
    lead = partial | {
        "tier": "Tier 1",
        "targeted": "No",
        "available_exhausted": "No",
        "review_action": "",
    }
    assert actionable(lead)
    assert actionable(dict(lead, tier="Tier 2"))
    for tier in ("Tier 3", "Unassigned", "Excluded"):
        assert not actionable(dict(lead, tier=tier))
    assert not actionable(dict(lead, review_action="Await new evidence"))
    assert not actionable(dict(lead, available_exhausted="Yes"))
    assert not actionable(dict(lead, targeted="Yes"))
    assert not actionable(dict(lead, status="Fully audited"))
    assert not actionable(dict(lead, text_on_hand="Unconfirmed"))
    require_failure(lambda: run(dict(item, coverage="")))
    require_failure(lambda: run(dict(item, record="alias")))


def exercise_materiality():
    row = {"status": "Fully audited", "next_step": "Verify", "checks": "3"}
    decision = {"status": "Fully audited", "date": "2026-12-19"}
    review = {
        "record": "x",
        "date": decision["date"],
        "audit_outcome": "Complete with limitations",
        "checks_at_review": "3",
        "review_basis": "Reassessment",
        "review_action": "Closed",
        "review_locator": "Fig 1",
        "gap": "Attribution",
        "materiality": "Does not affect outcome",
        "challenge": "Reviewed independently",
    }

    def apply(r, d, *entries):
        records = {"x": dict(r)}
        apply_materiality(records, {"x": d}, entries)
        return records["x"]

    graded = apply(row, decision, review)
    require_failure(lambda: apply(row, decision))
    require_failure(lambda: apply(row, decision, review, review))
    require_failure(lambda: apply(row, decision, dict(review, challenge="Pending")))
    require_failure(lambda: apply(row, decision, dict(review, checks_at_review="2")))
    require_failure(lambda: apply(row, decision, dict(review, audit_outcome="Blocked")))
    require_failure(lambda: apply(row, decision, dict(review, gap="None")))
    complete = dict(review, audit_outcome="Complete", gap="None")
    assert apply(row, decision, complete)["audit_outcome"] == "Complete"
    require_failure(
        lambda: apply(row, dict(decision, unresolved_coverage=True), complete)
    )
    blocked = dict(review, audit_outcome="Blocked", review_action="Await new evidence")
    prior = apply(
        dict(row, status="Partial"), dict(decision, status="Partial"), blocked
    )
    change = compare({"x": prior}, {"x": graded})
    assert change["net_coverage_change"] == change["reclassified_full"] == 1
    assert change["net_full"] == change["new_audits"] == 0
    change = compare({"x": prior}, {"x": dict(graded, review_basis="New audit")})
    assert change["net_full"] == change["new_audits"] == 1
    assert (
        apply(row, dict(decision, date="2026-12-18"))["audit_outcome"]
        == "Earlier full audit"
    )


def check_challenge(root):
    """Synthetic screens include a shared miss, a material-only split and a title-only case."""
    # Keep misspelled disease leads in the positive challenge queue.
    assert SIGNAL.search("chondosarcoma") and SIGNAL.search("chondrosarcoma")
    folder = root / "screen"
    folder.mkdir()
    raw = root / "rows.jsonl"
    roster = ["rank,record,title,abstract,language,origin,digest"]
    decisions = ["rank,record,code_pair,material_pair,route,rationale"]
    votes = ["reader,rank,code,material"]
    rows, new = [], {}
    for i, abstract in enumerate(
        [
            "EMC",
            "Unknown",
            "",
            "First-In-Human Study in Patients with Advanced Malignancies",
        ]
        + ["Other"] * 10,
        1,
    ):
        k = "key" + str(i)
        material = "?" if i == 2 else "N"
        digest = hashlib.sha256(f"{i}. Same title\n{abstract}\n".encode()).hexdigest()
        roster.append(
            f"{i},{k},Same title,{'yes' if abstract else 'no'},eng,collector,{digest}"
        )
        decisions.append(f"{i},{k},PP,N{material},retrieve,Check result")
        votes.extend([f"A,{i},P,N", f"B,{i},P,{material}"])
        rows.append(
            json.dumps({"rank": i, "title": "Same title", "abstract": abstract})
        )
        new[k] = {
            "status": "Pending",
            "source": "https://example.org/" + k,
            "named": "No",
            "checks": "0",
        }
    for name, lines in (("votes", votes), ("roster", roster), ("decisions", decisions)):
        (folder / (name + ".csv")).write_text("\n".join(lines) + "\n")
    raw.write_text("\n".join(rows))
    (root / "evidence.csv").write_text(
        "record,id,source,locator,status,stream\n"
        "key1,a1,https://example.org/key1,Fig 1,compatible,primary\n"
        "key1,a2,https://example.org/key1,Table 1,conditional,primary\n"
    )
    new["key1"]["checks"] = "2"
    new["key4"]["status"] = "Excluded"
    tasks, flags = challenge(root, {}, new, raw)
    screens = {t["rank"] for t in tasks if t["task"] == "screen"}
    assert {"1", "2", "3", "4"} <= screens and len(screens) == 5
    assert (
        flags["material_disagreements"] == 1 and flags.get("type_disagreements", 0) == 0
    )
    assert {t["id"] for t in tasks if t["task"] == "check"} == {"a1", "a2"}
    assert any(t["task"] == "report" and t["record"] == "key4" for t in tasks)
    assert all(
        set(t)
        <= {"task", "record", "rank", "file", "digest", "locator", "id", "source"}
        for t in tasks
    )
    assert tasks == challenge(root, {}, new, raw)[0]
    assert challenge(root, {}, new)[1]["screens_to_check"] == 14
    assert sample(list(new)) == sample(list(reversed(new)))
    for bad in (
        rows[:-1],
        rows + [rows[0]],
        [rows[0].replace("EMC", "Other"), *rows[1:]],
    ):
        raw.write_text("\n".join(bad))
        require_failure(lambda: challenge(root, {}, new, raw))
    require_failure(lambda: challenge(root, {}, dict(new, extra=new["key1"])))
    require_failure(
        lambda: challenge(root, {}, dict(new, key1=dict(new["key1"], checks="1")))
    )
    roster_path = folder / "roster.csv"
    original = roster_path.read_text()
    roster_path.write_text(original.replace("origin", "unattributed"))
    require_failure(lambda: challenge(root, {}, new))
    roster_path.write_text(original)
    (folder / "reread.csv").write_text(
        roster[0] + "\n15,old,Recovered,yes,jpn,collector,prior\n"
    )
    (folder / "additional_votes.csv").write_text(votes[0] + "\nA,15,P,Y\nB,15,P,?\n")
    (folder / "updates.csv").write_text(
        decisions[0] + "\n15,old,PP,Y?,retrieve,Verify language\n"
    )
    existing = {"old": dict(new["key2"], paired="Yes")}
    expanded = dict(new, **existing)
    repeat_tasks, repeat_counts = challenge(root, existing, expanded)
    assert repeat_counts["material_disagreements"] == 2
    assert any(t["record"] == "old" for t in repeat_tasks)
    require_failure(lambda: challenge(root, {}, new))
    require_failure(lambda: compare(existing, dict(new, old=new["key2"])))
    prior = {"a": {"status": "Fully audited"}, "b": {"status": "Partial"}}
    after = {"a": prior["b"], "b": prior["a"]}
    movement = compare(prior, after)
    assert (
        movement["net_full"] == 0
        and movement["from_partial"] == movement["left_full"] == 1
    )
    require_failure(lambda: compare(prior, {}))
    current = {
        "a": {"tier": "Tier 1", "status": "Fully audited", "targeted": "No"},
        "b": {"tier": "Tier 3", "status": "Partial", "targeted": "Yes"},
    }
    before = {
        "a": dict(current["a"], tier="Tier 2"),
        "b": dict(current["b"], targeted="No"),
    }
    assert tier_changes(before, current) == {
        "moves": {"Tier 2 to Tier 1": 1},
        "new_records_by_tier": {},
        "new_full_by_tier": {},
        "new_targeted_only": 1,
    }
    print(
        "Verified masked review assignments, missed signals, input digests and reopened records."
    )


if __name__ == "__main__":
    check_original_alias()
    check_book()
    exercise_flags()
    exercise_components()
    exercise_materiality()
    exercise_access()
    exercise_available()
    with tempfile.TemporaryDirectory() as tmp:
        exercise(Path(tmp))
        exercise_tiers(Path(tmp))
        check_challenge(Path(tmp))
