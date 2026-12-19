"""Separate retrieval gaps from saved originals without making network requests."""

import argparse
import csv
from collections import Counter
from pathlib import Path

from impact import confirm_baseline, confirm_binary
from track import HERE, Catalogue, collect, read, text_versions
from verify_texts import saved_texts

FIELDS = (
    "record",
    "tier",
    "status",
    "clinical",
    "clinical_table",
    "citation_rank",
    "paired",
    "review_action",
    "checks",
    "title",
    "text_link",
    "next_step",
    "path",
    "sha256",
)


def actionable(row):
    """Only a work list. No determination of scientific relevance or coverage."""
    return (
        row["tier"] in {"Tier 1", "Tier 2"}
        and row["text_on_hand"] == "Yes"
        and row["status"] in {"Partial", "Pending", "Inaccessible"}
        and row["targeted"] != "Yes"
        and row["available_exhausted"] != "Yes"
        and row["review_action"] != "Await new evidence"
    )


def priority(row):
    rank = int(row["citation_rank"] or 0)
    return (
        row["tier"] != "Tier 1",
        rank if 1 <= rank <= 100 else 101,
        row["clinical_table"] != "Yes",
        row["clinical"] != "Yes",
        row["status"] != "Partial",
        row["record"],
    )


def acquisition_gaps(rows):
    """Keep waiting cases visible for deduplication, without authorizing retries."""
    return sorted(
        (
            r
            for r in rows
            if r["tier"] in {"Tier 1", "Tier 2"}
            and r["status"] in {"Pending", "Partial", "Inaccessible"}
            and r["text_on_hand"] == "Unconfirmed"
            and r["available_exhausted"] == "No"
        ),
        key=priority,
    )


def queue(scratch, output, gaps=None):
    if any(
        path.resolve().is_relative_to(HERE.parents[1])
        for path in (output, gaps)
        if path
    ):
        raise ValueError("Keep local paths outside the repository")
    confirm_baseline(HERE)
    confirm_binary(HERE)
    cat = Catalogue()
    rows, _ = collect(HERE, catalogue=cat)
    if rows != read(HERE / "progress.csv"):
        raise ValueError("Refresh the progress ledger before assigning work")
    if gaps is not None:
        if gaps.resolve() == output.resolve() or output.exists():
            raise ValueError("Choose two fresh and distinct scratch files")
        needed = acquisition_gaps(rows)
        with gaps.open("x", encoding="utf-8", newline="") as file:
            fields = (
                "tier",
                "citation_rank",
                "record",
                "title",
                "year",
                "source",
                "status",
                "review_action",
                "next_step",
            )
            writer = csv.DictWriter(file, fieldnames=fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(needed)
        print(
            "Missing texts",
            len(needed),
            "of which top 100 by tier",
            dict(
                Counter(
                    r["tier"]
                    for r in needed
                    if 1 <= int(r["citation_rank"] or 0) <= 100
                )
            ),
        )
    todo = {r["record"]: r for r in rows if actionable(r)}
    # Match the exact credited version. Several archive IDs can resolve to one report.
    versions = text_versions(HERE, cat)
    pointers = {}
    archive = HERE.parent / "analyses/2026-12-16-emc-systematic/bodies"
    ids = {
        r["record"]
        for f in (archive / "locations.csv", HERE / "text_receipts.csv")
        for r in read(f)
        if cat.resolve(r["record"]) in todo
    }
    for k, path, digest, _ in saved_texts(scratch, ids):
        key = cat.resolve(k)
        if key in todo and versions[key] == digest:
            pointers[key] = dict(todo[key], path=str(path), sha256=digest)

    with output.open("x", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(sorted(pointers.values(), key=priority))
    print(
        "Verified actionable priority texts",
        len(pointers),
        dict(Counter(r["tier"] for r in pointers.values())),
    )
    missing = todo.keys() - pointers.keys()
    if missing:
        raise ValueError(
            f"Unmatched receipts ({len(missing)}): {sorted(missing)[:10]}. Check the cache before dispatch."
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--gaps",
        type=Path,
        help="Write separate priority text gaps to a fresh scratch CSV",
    )
    args = parser.parse_args()
    queue(args.scratch.resolve(), args.out, args.gaps)
