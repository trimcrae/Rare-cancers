"""Check the fixed reassessment, current priority evidence, headline counts and Excel links."""

import argparse
import csv
import hashlib
import io
import random
import subprocess
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

import impact
import openpyxl
import track

HERE = track.HERE


def rejects(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise AssertionError("Expected rejection")


def historical():
    rows = impact.confirm_baseline(HERE)
    assert len(rows) == 2768
    assert [int(r["number"]) for r in rows] == list(range(1, 2769))
    rng = random.Random(20261219)
    sample = (
        rng.sample(range(1, 527), 60)
        + rng.sample(range(527, 1991), 60)
        + rng.sample(range(1991, 2769), 30)
    )
    assert {int(r["number"]) for r in rows if r["blind_sample"]} == set(sample)
    assert sum(bool(r["second_grade"]) for r in rows) == 699
    printed = [r for r in rows if r["printed"]]
    checks = [
        k
        for r in rows
        for col in ("printed", "conditional")
        if r[col]
        for k in r[col].split("|")
    ]
    assert len(checks) == len(set(checks)) == 3416
    assert Counter(r["grade"] for r in printed) == {
        "Major": 55,
        "Minor": 448,
        "Potentially major": 23,
    }
    assert sum(r["grade"] == impact.POTENTIAL and not r["printed"] for r in rows) == 41
    assert (
        sum(
            bool(r["second_grade"]) and r["first_grade"] != r["second_grade"]
            for r in rows
        )
        == 86
    )
    assert sum(r["first_grade"] != r["grade"] for r in rows) == 78
    assert (
        sum(
            any(r[k] in impact.MATERIAL for k in ("first_grade", "second_grade"))
            for r in rows
        )
        == 199
    )
    path = HERE.parent / "analyses" / impact.BASELINE_PACKET / "comparisons.csv"
    assert (
        hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        == "d3486559745f8426431f080016c0938c099ea92533db6db3b0181875ef109c5d"
    )
    comparisons = track.read(path)
    lookup = {r["root"]: r for r in rows}
    assert {r["root"] for r in comparisons} == {
        r["root"] for r in rows if r["grade"] in impact.MATERIAL
    }
    for r in comparisons:
        d = lookup[r["root"]]
        assert r["finding"] == d["finding"] and r["grade"] == d["grade"]
        assert r["check"] in (d["printed"] + "|" + d["conditional"]).split("|")
    for k, groups, records in [("Major", 50, 44), ("Potentially major", 59, 48)]:
        active = [r for r in comparisons if r["headline"] == "Yes" and r["grade"] == k]
        assert (
            len({r["finding"] for r in active}) == groups
            and len({r["record"] for r in active}) == records
        )
    assert lookup["surgery-pfs"]["grade"] == impact.POTENTIAL
    assert lookup["surgicalseries-threshold"]["grade"] == impact.MAJOR
    assert lookup["anthra-km"]["grade"] == impact.MINOR
    with tempfile.TemporaryDirectory() as tmp:
        rejects(impact.confirm_baseline, Path(tmp) / "tracker")
    return lookup


def check_current():
    cat = track.Catalogue()
    rows, _ = track.collect(HERE, catalogue=cat)
    assert rows == track.read(HERE / track.LEDGER)
    decisions = impact.decisions(HERE / "impact.csv")
    by_check = {}
    roots = defaultdict(set)
    for path in sorted(
        (HERE.parent / "analyses").glob("20??-??-??-emc-*/evidence.csv")
    ):
        if path.parent.name < track.BASE:
            continue
        for x in track.read(path):
            if x["id"] in track.WITHDRAWN:
                continue
            if x["status"] not in ("conflict_as_printed", "conditional"):
                continue
            key = cat.resolve(x["record"], x["report"])
            row = cat.records[key]
            if row["tier"] not in ("Tier 1", "Tier 2"):
                continue
            direct = row["eligibility"] == "Eligible" and x["stream"] in (
                "primary",
                "secondary",
            )
            if direct or x["status"] == "conditional":
                by_check[x["id"]] = (key, direct, x)
                roots[x["root"]].add(x["id"])
    assert roots.keys() == decisions.keys()
    expected = defaultdict(set)
    support = set()
    for root, d in decisions.items():
        assert {r["id"] for r in cat.impact_groups[root]} == roots[root]
        if d["grade"] not in impact.MATERIAL:
            continue
        for k in d["support"].split("|"):
            record, direct, x = by_check[k]
            assert x["root"] == root
            if not direct:
                continue
            support.add(k)
            expected[record, d["grade"]].add(d["finding"])
    for row in rows:
        for name, level in [
            ("major_roots", "Major"),
            ("potential_roots", "Potentially major"),
        ]:
            assert row[name] == "|".join(sorted(expected[row["record"], level]))
    assert {r["check"] for r in cat.impacts if r["headline"] == "Yes"} == support
    # Missing, stale, self-reviewed and evidence-incompatible changes must stop refresh.
    root = next(k for k, v in decisions.items() if v["grade"] == impact.MAJOR)
    d = decisions[root]
    group = cat.impact_groups[root]
    rejects(
        impact.attach,
        cat.records,
        cat.impact_groups,
        {k: v for k, v in decisions.items() if k != root},
    )
    for changes in [
        {"challenger": d["reader"]},
        {"second_reason": ""},
        {"grade": "Minor"},
        {"support": "unknown"},
        {"basis_sha256": "stale"},
    ]:
        rejects(impact.validate, group, d | changes)
    rejects(impact.validate, [group[0] | {"test": "changed"}, *group[1:]], d)
    cond = next(
        k
        for k, v in decisions.items()
        if v["grade"] == impact.POTENTIAL
        and all(r["status"] == "conditional" for r in cat.impact_groups[k])
    )
    rejects(
        impact.validate, cat.impact_groups[cond], decisions[cond] | {"grade": "Major"}
    )
    with tempfile.TemporaryDirectory() as tmp:
        csv = Path(tmp) / "duplicate.csv"
        lines = (HERE / "impact.csv").read_text().splitlines(keepends=True)
        csv.write_text("".join(lines + lines[1:]))
        rejects(impact.decisions, csv)
    return cat, rows


def book_check(cat):
    book = openpyxl.load_workbook(HERE / track.BOOK)
    for sheet, items in [
        ("Findings", [r for r in cat.impacts if r["headline"] == "Yes"]),
        ("Impact review", cat.impacts),
    ]:
        view = book[sheet]
        assert view.max_row == len(items) + 3 and view.auto_filter.ref
        for i, d in enumerate(items, 4):
            for j, name in enumerate(
                (
                    "grade",
                    "finding",
                    "reason",
                    "reported",
                    "test",
                    "guidance",
                    "source",
                    "locator",
                    "basis",
                    "record",
                    "tier",
                    "stream",
                    "check",
                    "root",
                    "headline",
                    "second_reason",
                ),
                1,
            ):
                cell = view.cell(i, j)
                if name == "source":
                    url = cell.hyperlink
                    assert (
                        url
                        and url.target + ("#" + url.location if url.location else "")
                        == d[name]
                    ), (
                        d["check"],
                        cell.hyperlink.target,
                        d[name],
                    )
                else:
                    assert (cell.value or "") == d[name], (sheet, i, name)
    book.close()


def reconcile_start(lookup, cat, rows):
    """Run in the amendment 7 checkpoint, with the original Git history available."""
    revision = "14d4c7ac95f85985122437dc9a4b4608395e733f"
    raw = subprocess.check_output(
        ["git", "show", f"{revision}:research/emc-review-progress/progress.csv"],
        cwd=HERE,
    )
    old = list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))
    for first, now in zip(old, rows, strict=True):
        assert set(now) - set(first) == {"major_roots", "potential_roots"}
        assert all(now[k] == v for k, v in first.items())
    decisions = impact.decisions(HERE / "impact.csv")
    assert decisions.keys() == lookup.keys() == cat.impact_groups.keys()
    for root, b in lookup.items():
        for col in ("grade", "finding", "basis_sha256", "first_grade", "second_grade"):
            assert decisions[root][col] == b[col]
        for col, status in (
            ("printed", "conflict_as_printed"),
            ("conditional", "conditional"),
        ):
            ids = sorted(
                x["id"] for x in cat.impact_groups[root] if x["status"] == status
            )
            assert "|".join(ids) == b[col]
    frozen = track.read(
        HERE.parent / "analyses" / impact.BASELINE_PACKET / "comparisons.csv"
    )
    material = [r for r in cat.impacts if r["grade"] in impact.MATERIAL]
    for before, now in zip(frozen, material, strict=True):
        assert all(now[k] == v for k, v in before.items())
    print(
        "Verified the original reports, every check ID, group, decision and comparison at reassessment."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--at-reassessment",
        action="store_true",
        help="Check exact agreement against the original 19 December checkpoint including all prior report fields",
    )
    args = parser.parse_args()
    baseline = historical()
    cat, rows = check_current()
    if args.at_reassessment:
        reconcile_start(baseline, cat, rows)
    book_check(cat)
    print("Historical groups", len(baseline), "current", len(cat.impact_groups))
    for field in ("major_roots", "potential_roots"):
        print(
            field,
            "groups / in full audits / records / fully audited",
            impact.counts(rows, field),
        )
    print(
        "Verified current supporting checks, eligibility, aliases and Excel comparisons."
    )
