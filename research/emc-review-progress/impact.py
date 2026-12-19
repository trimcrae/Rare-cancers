"""Validate explicit consequence judgments. Software never grades a finding."""

import csv
import hashlib
import json
from collections import defaultdict
from datetime import date

MAJOR = "Major"
POTENTIAL = "Potentially major"
MINOR = "Minor"
CLEAR = "No material concern"
HISTORICAL_MATERIAL = (MAJOR, POTENTIAL)
NOT_MAJOR = "Not major"
LEVELS = (MAJOR, NOT_MAJOR)
FIELDS = (
    "root",
    "finding",
    "grade",
    "reason",
    "support",
    "reader",
    "first_grade",
    "first_reason",
    "challenger",
    "second_grade",
    "second_reason",
    "date",
    "basis_sha256",
)
SCOPE = ("Tier 1", "Tier 2")


def inventory(raw, records):
    groups = defaultdict(list)
    for key, r in raw:
        row = records[key]
        if row["tier"] not in SCOPE:
            continue
        direct = row["eligibility"] == "Eligible" and r["stream"] in (
            "primary",
            "secondary",
        )
        if r["status"] != "conditional" and not (
            direct and r["status"] == "conflict_as_printed"
        ):
            continue
        root = r["root"]
        if not root.strip() or "|" in root:
            raise ValueError("Invalid evidence root " + root)
        groups[root].append(
            dict(
                r,
                canonical=key,
                tier=row["tier"],
                eligibility=row["eligibility"],
                direct=direct,
            )
        )
    return dict(groups)


def digest(group):
    fields = (
        "canonical",
        "tier",
        "eligibility",
        "id",
        "root",
        "status",
        "stream",
        "source",
        "locator",
        "reported",
        "test",
        "reader_guidance",
    )
    data = sorted([[r[k] for k in fields] for r in group])
    return hashlib.sha256(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()
    ).hexdigest()


def decisions(path):
    with path.open(encoding="utf-8", newline="") as f:
        table = csv.DictReader(f)
        if tuple(table.fieldnames or ()) != FIELDS:
            raise ValueError("Unexpected impact.csv columns")
        result = {}
        for r in table:
            if None in r or None in r.values() or r["root"] in result:
                raise ValueError(
                    "Duplicate or malformed impact decision " + str(r.get("root"))
                )
            result[r["root"]] = r
    return result


def pending(groups, ledger):
    for root in sorted(groups.keys() | ledger.keys()):
        h = digest(groups[root]) if root in groups else ""
        if root not in ledger or not h or h != ledger[root]["basis_sha256"]:
            yield root, h


def validate(group, d):
    root = d["root"]
    by_id = {x["id"]: x for x in group}
    choices = LEVELS
    if (
        d["grade"] not in choices
        or d["first_grade"] not in choices
        or not all(
            d[key].strip() for key in ("reader", "reason", "first_reason", "finding")
        )
        or date.fromisoformat(d["date"]) < date(2026, 12, 19)
        or d["basis_sha256"] != digest(group)
    ):
        raise ValueError("Incomplete or stale impact decision " + root)
    if (
        d["grade"] == MAJOR
        or d["first_grade"] == MAJOR
        or any(d[k] for k in ("challenger", "second_grade", "second_reason"))
    ) and (
        d["second_grade"] not in choices
        or not d["second_reason"].strip()
        or not d["challenger"].strip()
        or d["challenger"].strip().casefold() == d["reader"].strip().casefold()
    ):
        raise ValueError("Missing independent impact review " + root)
    ids = d["support"].split("|") if d["support"] else []
    if (
        len(ids) != len(set(ids))
        or not set(ids) <= by_id.keys()
        or bool(ids) != (d["grade"] == MAJOR)
    ):
        raise ValueError("Invalid impact support " + root)
    if d["grade"] == MAJOR and not any(by_id[i]["direct"] for i in ids):
        raise ValueError("Major needs direct eligible support " + root)
    return [by_id[i] for i in ids]


def attach(records, groups, ledger):
    stale = list(pending(groups, ledger))
    if stale:
        raise ValueError(
            f"Reconcile {len(stale)} impact decisions using impact.py --pending. First change {stale[0][0]}"
        )
    links = defaultdict(lambda: defaultdict(set))
    results = []
    for root, d in ledger.items():
        finding = d["finding"]
        if (
            finding not in ledger
            or ledger[finding]["finding"] != finding
            or ledger[finding]["grade"] != d["grade"]
        ):
            raise ValueError("Check consolidation for " + root)
        group = groups[root]
        decisive = validate(group, d)
        for x in decisive:
            if x["direct"]:
                links[x["canonical"]][d["grade"]].add(finding)
        # A single traceable line for a lower decision. Keep each decisive source for material findings.
        for x in decisive or [
            next((a for a in group if a["status"] == "conflict_as_printed"), group[0])
        ]:
            results.append(
                dict(
                    d,
                    check=x["id"],
                    record=x["canonical"],
                    tier=x["tier"],
                    stream=x["stream"],
                    locator=x["locator"],
                    source=x["source"],
                    reported=x["reported"],
                    test=x["test"],
                    guidance=x["reader_guidance"],
                    basis=x["status"],
                    headline="Yes" if decisive and x["direct"] else "",
                )
            )
    for k, row in records.items():
        row["major_roots"] = "|".join(sorted(links[k][MAJOR]))
    return sorted(
        results,
        key=lambda r: (
            r["headline"] != "Yes",
            LEVELS.index(r["grade"]),
            r["finding"],
            r["root"],
            r["check"],
        ),
    )


def counts(rows, field):
    affected = [r for r in rows if r.get(field)]
    full = [r for r in affected if r["status"] == "Fully audited"]

    def roots(data):
        return {k for r in data for k in r[field].split("|")}

    return len(roots(affected)), len(roots(full)), len(affected), len(full)


BASELINE_PACKET = "2026-12-19-emc-impact"
BASELINE_SHA256 = "d8df5be3d7afcdbf2e32ca259d935458de4dce698a28b17633f95a8f5c7e21e5"


def confirm_baseline(folder):
    """Require a reconciled historical review before releasing the work queue.

    The signed-off list is fixed. The changing inventory is checked by attach().
    """
    path = folder.parent / "analyses" / BASELINE_PACKET / "baseline.csv"
    if (
        not path.is_file()
        or hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        != BASELINE_SHA256
    ):
        raise ValueError(
            "Amendment 7 reassessment missing or changed. Hold all paper work."
        )
    with path.open(encoding="utf-8", newline="") as f:
        baseline = list(csv.DictReader(f))
    if (
        len({r["root"] for r in baseline}) != 2768
        or sum(bool(r["printed"]) for r in baseline) != 526
        or sum(len(r["conditional"].split("|")) for r in baseline if r["conditional"])
        != 2818
        or any(
            not r["grade"]
            or (
                not r["second_grade"]
                and (
                    r["printed"]
                    or r["blind_sample"]
                    or r["first_grade"] in HISTORICAL_MATERIAL
                    or r["grade"] in HISTORICAL_MATERIAL
                )
            )
            for r in baseline
        )
    ):
        raise ValueError("Incomplete amendment 7 review")
    return baseline


BINARY_PACKET = "2026-12-19-emc-binary"
BINARY_SHA256 = "fbe521f6d1c8bb1b0c0693161047fc6eacabbbbdf1123e440625bb0eaa359417"


def confirm_binary(folder):
    """The 109 starting decisions stay fixed. Active judgments may change on new evidence."""
    base = folder.parent / "analyses"
    start = base / BASELINE_PACKET / "comparisons.csv"
    review = base / BINARY_PACKET / "decisions.csv"
    if (
        not review.is_file()
        or hashlib.sha256(review.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        != BINARY_SHA256
    ):
        raise ValueError(
            "Amendment 8 reassessment missing or changed. Hold all paper work."
        )
    with start.open(encoding="utf-8", newline="") as f:
        initial = {
            r["finding"]: r["grade"]
            for r in csv.DictReader(f)
            if r["headline"] == "Yes"
        }
    with review.open(encoding="utf-8", newline="") as f:
        decisions = list(csv.DictReader(f))
    if (
        len(decisions) != 109
        or len(initial) != 109
        or {r["finding"]: r["previous"] for r in decisions} != initial
    ):
        raise ValueError("Reconcile all original 109 findings")
    for r in decisions:
        if (
            any(r[k] not in LEVELS for k in ("grade", "first_grade", "second_grade"))
            or any(
                not r[k].strip()
                for k in (
                    "reason",
                    "reader",
                    "first_reason",
                    "challenger",
                    "second_reason",
                    "checks",
                )
            )
            or r["reader"].casefold() == r["challenger"].casefold()
            or bool(r["support"]) != (r["grade"] == MAJOR)
            or r["support"]
            and not set(r["support"].split("|")) <= set(r["checks"].split("|"))
        ):
            raise ValueError("Incomplete binary adjudication " + r["finding"])
    return decisions


def main():
    import argparse

    import track

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pending",
        action="store_true",
        help="List evidence changes requiring judgment without refreshing or grading",
    )
    args = parser.parse_args()
    cat = track.Catalogue()
    rows, _ = track.collect(track.HERE, catalogue=cat, inventory_only=args.pending)
    if args.pending:
        for root, h in pending(cat.impact_groups, decisions(track.HERE / "impact.csv")):
            print(
                root,
                h or "retire",
                "|".join(x["id"] for x in cat.impact_groups.get(root, [])),
            )
    else:
        print("Major", counts(rows, "major_roots"))
        print(len(cat.impact_groups), "reconciled impact groups")


if __name__ == "__main__":
    main()
