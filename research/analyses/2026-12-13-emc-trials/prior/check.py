"""Check the finite review inventory. Optional saved inputs are named by receipt key."""

import csv
import hashlib
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def audit(folder=None):
    claims = rows("comparison.csv")
    reviews = rows("reviews.csv")
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(claims) == len({x["pmid"] for x in claims}) == 8
    assert {x["pmid"] for x in rows("repository.csv")} == {x["pmid"] for x in claims}
    assert len(reviews) == 14 and len({x["source"] for x in reviews}) == 14
    assert sum(r["access"] == "article" for r in reviews) == 12
    for row in reviews:
        assert row["source"] in sources
    print("8 trial reports, 12 review bodies, 2 abstract or metadata records")
    if folder:
        for key, item in sources.items():
            if "sha256" in item:
                assert (
                    hashlib.sha256((folder / key).read_bytes()).hexdigest()
                    == item["sha256"]
                ), key
        pmids = json.loads((folder / "focusPM").read_text())["esearchresult"]["idlist"]
        assert set(pmids) == {r["pmid"] for r in reviews if r["pmid"]}
        for key, passage in [
            (
                "f20",
                "one RECIST and two Choi partial responses out of four patients with EMC",
            ),
            ("f20", "NCT01154452"),
            ("f25", "NCT05836571"),
            ("PMC10816403", "1 PR in ESMCS"),
            ("PMC10166169", "PRs in AS, ESMC"),
            ("PMC4978949", "extraskeletal myxoid chondrosarcoma (15 months)"),
        ]:
            data = (folder / key).read_text()
            text = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", data)).split())
            assert passage in text, key
        print("Saved hashes, PubMed membership and selected source passages verified")


if __name__ == "__main__":
    audit(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
