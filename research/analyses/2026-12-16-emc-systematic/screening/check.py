"""Reconcile blinded-to-one-another AI triage calls without automatic exclusion."""

import csv
import sys
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
rows = [
    r
    for r in csv.DictReader((here.parent / "search/records.csv").open())
    if r["route"] == "PubMed"
]
reads = list(csv.DictReader((here / "reads.csv").open()))
assert len(reads) == 2 * len(rows) == 1362
out = []


def keep(a, b):
    if a != b:
        return "retrieve_disagreement"
    if a in "DL":
        return "check_proposed_exclusion"
    return {
        "P": "primary",
        "H": "hybrid",
        "S": "secondary",
        "C": "notice",
        "U": "retrieve_unclear",
    }[a]


for i, row in enumerate(rows, 1):
    a, b = reads[2 * i - 2 : 2 * i]
    assert a["rank"] == b["rank"] == row["rank"] == str(i)
    assert (a["pass"], b["pass"]) == ("r", "s")
    assert (int(a["reader"]), int(b["reader"])) == ((i - 1) % 6 + 1, (i - 2) % 6 + 1)
    code1, code2 = a["code"], b["code"]
    assert {code1, code2} <= set("PHSUCDL")
    out.append(
        {
            "rank": i,
            "pmid": row["pmid"],
            "abstract": row["abstract"],
            "first": code1,
            "second": code2,
            "action": keep(code1, code2),
        }
    )
dest = here / "decisions.csv"
if "--create" in sys.argv:
    with dest.open("w") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
assert list(csv.DictReader(dest.open())) == [
    {k: str(v) for k, v in r.items()} for r in out
]
print(len(out), "duplicate AI screens", Counter(r["action"] for r in out))
print(
    "Any proposed exclusion paired with retrieval:",
    sum((x["first"] in "DL") != (x["second"] in "DL") for x in out),
)
print(
    "Shared proposed exclusions with missing abstracts:",
    sum(
        x["action"] == "check_proposed_exclusion" and x["abstract"] == "no" for x in out
    ),
)
extra = list(csv.DictReader((here / "titles.csv").open()))
inventory = list(csv.DictReader((here.parent / "inventory.csv").open()))
assert [
    (str(i + 1), x["record"]) for i, x in enumerate(inventory) if not x["pmid"]
] == [(x["rank"], x["record"]) for x in extra]
assert len(extra) == 399
assert all({x["first"], x["second"]} <= set("PHSUCDL") for x in extra)
print("Additional title routes", Counter(keep(x["first"], x["second"]) for x in extra))
