"""Exercise duplicate URLs, new associations, changed files and absent routes."""

import csv
import hashlib
import json
import tempfile
from pathlib import Path

from compare_pool import compare


def save(folder, name, rows):
    with (folder / name).open("w", newline="") as out:
        csv.writer(out).writerows(rows)


def test_compare():
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        pool = base / "pool"
        files = pool / "objects"
        files.mkdir(parents=True)

        def put(raw):
            key = hashlib.sha256(raw).hexdigest()
            (files / key).write_bytes(raw)
            return key

        a, b = put(b"original"), put(b"new attachment")
        save(base, "routes.csv", [["record", "object"], ["x", a]])
        save(
            base,
            "access.csv",
            [["record", "route", "next_step"], ["x", "carry", "verify"]],
        )
        save(base, "attachments.csv", [["record", "sha256"]])
        save(
            pool,
            "queue.csv",
            [
                ["record", "tier", "prior", "next_step"],
                *[[k, "Tier 1", "Partial", "confirm"] for k in "xyz"],
            ],
        )
        save(
            pool,
            "routes.csv",
            [
                ["record", "object", "format"],
                ["x", a, "PDF"],
                ["x", a, "PDF"],
                ["y", a, "PDF"],
            ],
        )
        save(pool, "supplements.csv", [["record", "url"], ["x", "attachment"]])
        (pool / "receipts.jsonl").write_text(
            json.dumps({"url": "attachment", "object": b})
        )
        x, y, z = compare(base, pool)
        assert x["prior_gap"] == "verify" and x["new_objects"] == "attachment " + b
        assert y["new_objects"] == "PDF " + a and not z["new_objects"]
        (files / a).write_bytes(b"changed")
        try:
            list(compare(base, pool))
        except ValueError as exc:
            assert "Source changed" in str(exc)
        else:
            raise AssertionError("Changed original went undetected")


if __name__ == "__main__":
    test_compare()
    print(
        "Verified new associations, prior gaps, absent routes and changed file rejection."
    )
