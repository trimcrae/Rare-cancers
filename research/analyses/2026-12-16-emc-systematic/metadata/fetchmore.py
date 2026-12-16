"""Collect supplementary PubMed metadata for linked reports, outside original search."""

import csv
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "search"))
import fetch


def targets():
    return [
        r["pmid"]
        for r in csv.DictReader((here.parent / "inventory.csv").open())
        if r["pmid"] and r["screen"] == "pending"
    ]


if __name__ == "__main__":
    fetch.out = Path(sys.argv[1])
    fetch.out.mkdir(exist_ok=True, parents=True)
    ids = targets()
    for i in range(0, len(ids), 100):
        fetch.get(
            f"pm{i:04d}.xml",
            fetch.API + "efetch.fcgi",
            {"db": "pubmed", "retmode": "xml", "id": ",".join(ids[i : i + 100])},
        )
