"""Reopen the reader workbook and exercise a hypothetical next packet in isolation."""

import csv
import hashlib
import json
import tempfile
from pathlib import Path

import openpyxl
from batch import challenge, compare, sample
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
                elif key in ("checks", "conflicts"):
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
    assert book.sheetnames[0] == "Progress"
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
            r["human"] == "Verified" for r in group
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


def check_challenge(root):
    """Synthetic screens include a shared miss, a material-only split and a title-only case."""
    folder = root / "screen"
    folder.mkdir()
    raw = root / "rows.jsonl"
    roster = ["rank,record,title,abstract,language,origin,digest"]
    decisions = ["rank,record,code_pair,material_pair,route,rationale"]
    votes = ["reader,rank,code,material"]
    rows, new = [], {}
    for i, abstract in enumerate(["EMC", "Unknown", ""] + ["Other"] * 11, 1):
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
    assert {"1", "2", "3"} <= screens and len(screens) == 5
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
    print(
        "Verified masked review assignments, missed signals, input digests and reopened records."
    )


if __name__ == "__main__":
    check_book()
    with tempfile.TemporaryDirectory() as tmp:
        exercise(Path(tmp))
        check_challenge(Path(tmp))
