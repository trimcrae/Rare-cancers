"""Locate saved public originals for open work without making network requests."""

import argparse
import csv
from collections import Counter
from pathlib import Path

from track import HERE, Catalogue, collect, read, text_versions
from verify_texts import saved_texts

FIELDS = (
    "record",
    "tier",
    "status",
    "clinical",
    "clinical_table",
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


def queue(scratch, output):
    if output.resolve().is_relative_to(HERE.parents[1]):
        raise ValueError("Keep local paths outside the repository")
    cat = Catalogue()
    rows, _ = collect(HERE, catalogue=cat)
    if rows != read(HERE / "progress.csv"):
        raise ValueError("Refresh the progress ledger before assigning work")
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

    def priority(r):
        return (
            r["tier"] != "Tier 1",
            r["clinical_table"] != "Yes",
            r["clinical"] != "Yes",
            r["status"] != "Partial",
            r["record"],
        )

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
    args = parser.parse_args()
    queue(args.scratch.resolve(), args.out)
