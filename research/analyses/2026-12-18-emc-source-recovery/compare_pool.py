"""Describe changes in the retrieval pool. Never infer identity or eligibility."""

import csv
import hashlib
import sys
from collections import Counter, defaultdict
from pathlib import Path


def table(path):
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def compare(previous, cache):
    seen = {
        (r["record"], r["object"])
        for r in table(previous / "routes.csv")
        if r["object"]
    }
    for r in table(previous / "attachments.csv"):
        seen.add((r["record"], r["sha256"]))
    gaps = {r["record"]: r for r in table(previous / "access.csv")}
    pool = table(cache / "queue.csv")
    keys = {r["record"] for r in pool}
    assert len(keys) == len(pool)
    items = defaultdict(dict)
    for r in table(cache / "routes.csv"):
        if r["object"]:
            items[r["record"]][r["object"]] = r["format"]
    # Attachment receipts are stored separately from main-text routes.
    import json

    attachments = cache / "supplements.csv"
    if attachments.exists():
        receipts = {}
        with (cache / "receipts.jsonl").open() as handle:
            for line in handle:
                r = json.loads(line)
                if r.get("object"):
                    receipts[r["url"]] = r["object"]
        for r in table(attachments):
            if r["url"] in receipts:
                items[r["record"]][receipts[r["url"]]] = "attachment"
    checked = set()
    for q in pool:
        k = q["record"]
        fresh = []
        for digest, kind in sorted(items[k].items()):
            if digest not in checked:
                if len(digest) != 64 or any(
                    c not in "0123456789abcdef" for c in digest
                ):
                    raise ValueError("Invalid object identifier")
                with (cache / "objects" / digest).open("rb") as file:
                    if hashlib.file_digest(file, "sha256").hexdigest() != digest:
                        raise ValueError(f"Source changed for {k}")
                checked.add(digest)
            if (k, digest) not in seen:
                fresh.append(kind + " " + digest)
        earlier = gaps.get(k, {})
        yield {
            "record": k,
            "tier": q["tier"],
            "status": q["prior"],
            "new_objects": " | ".join(fresh),
            "earlier_route": earlier.get("route", ""),
            "prior_gap": earlier.get("next_step", ""),
            "tracker_step": q["next_step"],
        }


if __name__ == "__main__":
    cache, output = map(Path, sys.argv[1:])
    result = list(compare(Path(__file__).resolve().parent, cache))
    with output.open("x", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(result[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(result)
    print(
        len(result),
        "open records.",
        sum(bool(r["new_objects"]) for r in result),
        "with different or newly linked bytes, including HTML. Review sources before assignment.",
    )
    print(
        "Prior access entries",
        dict(Counter(r["earlier_route"] or "unlisted" for r in result)),
    )
