"""Recheck saved public text receipts against local copies without downloading."""

import argparse
import hashlib
from pathlib import Path
from xml.etree import ElementTree as ET

from track import HERE, read


def check_xml(data, record, pmcid):
    root = ET.fromstring(data)
    ids = {
        node.get("pub-id-type"): node.text
        for node in root.findall("front/article-meta/article-id")
    }
    if ids.get("pmcid") != pmcid or (
        record.startswith("PMID:") and "PMID:" + str(ids.get("pmid")) != record
    ):
        raise ValueError("Check XML identity for " + record)
    # Two conference collections hold their text in individual sub-articles.
    if not any("".join(body.itertext()).strip() for body in root.iter("body")):
        raise ValueError("Missing article body for " + record)


def saved_texts(scratch, records=None, objects=None):
    """Yield existing receipts and paths without treating a missing file as access."""

    bodies = HERE.parent / "analyses/2026-12-16-emc-systematic/bodies"
    sources = {r["key"]: r for r in read(bodies / "sources.csv")}
    for row in read(bodies / "locations.csv"):
        if row["access"] != "body" or (
            records is not None and row["record"] not in records
        ):
            continue
        key = row["key"]
        path = scratch / "emc-systematic/bodies/raw" / key
        if not path.is_file():
            continue
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != sources[key]["sha256"]:
            raise ValueError("Changed initial archive file " + key)
        check_xml(data, row["record"], row["pmcid"])
        yield row["record"], path, sources[key]["sha256"], "PMC archive"
    receipts = read(
        HERE / "text_receipts.csv", "record", "sha256", "bytes", "url", "locator"
    )
    if records is not None:
        receipts = [r for r in receipts if r["record"] in records]
    if not receipts:
        return
    pending = {row["sha256"]: row for row in receipts}
    sizes = {int(row["bytes"]) for row in receipts}
    if len(pending) != len(receipts):
        raise ValueError("Check repeated text files across reports before counting")
    folders = [
        objects or scratch / "emc-source-pool/objects",
        *sorted(scratch.glob("emc-[0-9]*")),
    ]
    for folder in folders:
        for file in folder.rglob("*"):
            if (
                file.is_symlink()
                or not file.is_file()
                or file.stat().st_size not in sizes
            ):
                continue
            with file.open("rb") as handle:
                row = pending.pop(
                    hashlib.file_digest(handle, "sha256").hexdigest(), None
                )
            if row:
                if int(row["bytes"]) != file.stat().st_size:
                    raise ValueError("Check receipt size for " + row["record"])
                if row["url"].startswith(
                    "https://pmc-oa-opendata.s3.amazonaws.com/"
                ) and row["url"].endswith(".xml"):
                    check_xml(
                        file.read_bytes(),
                        row["record"],
                        row["url"].split("/")[-2].split(".")[0],
                    )
                yield row["record"], file, row["sha256"], row["locator"]
            if not pending:
                return


def verify(scratch):
    bodies = HERE.parent / "analyses/2026-12-16-emc-systematic/bodies"
    archive = [r for r in read(bodies / "locations.csv") if r["access"] == "body"]
    receipts = read(HERE / "text_receipts.csv")
    expected = {r["record"] for r in archive + receipts}
    found = list(saved_texts(scratch))
    missing = expected - {r[0] for r in found}
    if missing or len(found) != len(archive) + len(receipts):
        raise ValueError("Missing local copies: " + ", ".join(sorted(missing)))
    print(
        f"Verified {len(archive)} initial archive bodies and {len(receipts)} later text receipts."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", required=True, type=Path)
    verify(parser.parse_args().scratch)
