"""Combine source-level checks. Counts describe work, never an error frequency."""

import csv
import sys
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent


def read(f):
    return list(csv.DictReader(f.open()))


def build():
    allrows = []
    ids = {}
    for x in read(here / "inventory.csv"):
        for k in ["pmid", "pmcid", "doi", "other_doi"]:
            for v in x[k].split("|"):
                if v:
                    assert v not in ids
                    ids[v] = x["record"]
    rows = {}
    for path in sorted(here.glob("*/checks.csv")):
        part = path.parent.name
        for r in read(path):
            assert len(r) == 10 and all(r.values()), r
            assert r["id"] not in rows, r
            rows[r["id"]] = r
            assert r["status"] in (
                "compatible",
                "conflict_as_printed",
                "conditional",
                "unresolved",
                "publicly_corrected",
            )
            assert r["stream"] in (
                "primary",
                "secondary",
                "mixed_context",
                "downstream",
            )
            ref = r["report"].lower()
            if ref.startswith("10."):
                url = "https://doi.org/" + ref
            elif ref.isdigit():
                url = "https://pubmed.ncbi.nlm.nih.gov/" + ref + "/"
            else:
                raise ValueError(ref)
            r["record"] = ids.get(ref, "linked:" + ref)
            r["source"] = url
            r["section"] = part
            r["review"] = "AI only"
            r["context"] = {
                "notices": "notice or metadata",
                "laboratory": "laboratory report",
                "postoperative": "eligibility pending",
            }.get(part, "clinical check")
            if r["stream"] == "mixed_context":
                r["context"] = "mixed population"
            if r["id"].startswith("biomarkers-") and r["domain"] in {
                "comparator identity",
                "external data",
                "external denominator",
                "model validation",
                "model performance",
            }:
                r["context"] = "computational analysis"
            if r["domain"] == "retrieval":
                r["context"] = "archive representation"
            allrows.append(r)
    unmatched = {r["record"] for r in allrows if r["record"].startswith("linked:")}
    assert unmatched == {
        "linked:" + s
        for s in (
            "10.1007/s12254-026-01116-0",
            "10.1016/j.semdp.2026.151061",
            "10.1302/1358-992x.2020.11.005",
            "10.1002/cam4.1467",
        )
    }, unmatched
    dest = here / "evidence.csv"
    if "--create" in sys.argv:
        with dest.open("w") as out:
            w = csv.DictWriter(out, fieldnames=list(allrows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(allrows)
    assert read(dest) == allrows
    assert (
        rows["registry-medmet"]["status"]
        == rows["registry-medall"]["status"]
        == "conditional"
    )
    assert rows["postoperative-unit"]["context"] == "archive representation"
    assert rows["downstream-01"]["root"] == "surgery-pfs"
    assert rows["surgicalseries-auctest"]["status"] == "compatible"
    print(
        len(allrows),
        "checks",
        len({r["record"] for r in allrows}),
        "report keys",
        Counter(r["status"] for r in allrows),
    )


if __name__ == "__main__":
    build()

if __name__ == "__main__":
    priority = read(here / "priorities.csv")
    assert len({r["id"] for r in priority}) == len(priority) == 16
    assert {r["id"] for r in priority} <= {r["id"] for r in read(here / "evidence.csv")}
