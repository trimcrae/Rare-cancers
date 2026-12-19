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
    return root


def check_component(root, ref, title):
    """Require consecutive paragraphs inside one section, bounded by two codes."""
    first, stop = int(ref["start"]), int(ref["end_exclusive"])
    code = ref["code"]
    ps = root.findall(".//body//p")
    if not (0 <= first < first + 2 < stop < len(ps)):
        raise ValueError("Invalid abstract bounds for " + code)

    def text(q):
        return " ".join(" ".join(q.itertext()).split())

    if (
        text(ps[first]) != code
        or text(ps[first + 1]) != title
        or text(ps[stop]) != ref["next_code"]
        or ref["record"] != f"ABS:{ref['file']}:{code}"
    ):
        raise ValueError("Check abstract identity for " + code)
    for parent in root.iter():
        if ps[first] in parent:
            i = list(parent).index(ps[first])
            if parent[i : i + stop - first + 1] == ps[first : stop + 1]:
                return
            break
    raise ValueError("Nonconsecutive abstract content for " + code)


def components(receipts, scratch, sources):
    """Only separately registered conference contributions may share an archive."""
    groups = {}
    for r in receipts:
        _, key, _ = r["record"].split(":", 2)
        groups.setdefault(key, []).append(r)
    if not groups:
        return
    refs = {}
    for f in (HERE.parent / "analyses").glob("20??-??-??-emc-*/meetings.csv"):
        for ref in read(f):
            if "record" in ref and ref["record"].startswith("ABS:PMC"):
                if ref["record"] in refs:
                    raise ValueError("Duplicate meeting locator for " + ref["record"])
                refs[ref["record"]] = ref
    titles = {r["record"]: r["title"] for r in read(HERE / "candidates.csv")}
    parent_file = (
        HERE.parent / "analyses/2026-12-16-emc-systematic/bodies/locations.csv"
    )
    parents = {
        (r["key"], r["record"]) for r in read(parent_file) if r["access"] == "body"
    }
    for key, rows in groups.items():
        source = sources[key]
        file = scratch / "emc-systematic/bodies/raw" / key
        if not file.is_file():
            continue
        data = file.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        if sha != source["sha256"]:
            raise ValueError("Changed proceedings " + key)
        root = check_xml(data, key, key)
        occupied = set()
        for row in rows:
            name = row["record"]
            ref = refs[name]
            if (
                (key, ref["container"]) not in parents
                or ref["file"] != key
                or ref["sha256"] != sha
                or row["sha256"] != sha
                or source["url"] != row["url"]
                or ref["source"] != row["url"]
                or int(row["bytes"]) != len(data)
            ):
                raise ValueError("Check publication receipt for " + name)
            check_component(root, ref, titles[name])
            span = range(int(ref["start"]), int(ref["end_exclusive"]))
            if not occupied.isdisjoint(span):
                raise ValueError("Overlapping abstract text in " + key)
            occupied.update(span)
            yield name, file, sha, row["locator"]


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
    meeting = [r for r in receipts if r["record"].startswith("ABS:PMC")]
    yield from components(meeting, scratch, sources)
    receipts = [r for r in receipts if not r["record"].startswith("ABS:PMC")]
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
