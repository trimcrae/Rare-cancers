"""Join tests to report keys, without inferring study or participant counts."""

import csv
import sys
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
prev = here.parent / "2026-12-16-emc-systematic"


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def check(filename, rows):
    p = here / filename
    if "--create" in sys.argv:
        with p.open("w") as out:
            w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    assert read(p) == rows


def url(ref):
    if ref.startswith("10."):
        return "https://doi.org/" + ref
    if ref == "urn:nbn:de:hbz:38-804708":
        return "https://kups.ub.uni-koeln.de/80470/"
    assert ref.startswith("pmc")
    return "https://pmc.ncbi.nlm.nih.gov/articles/" + ref.upper() + "/"


def main():
    rows = []
    claims = sorted(here.glob("*/checks.csv"))
    keys = {r["report"].lower() for p in claims for r in read(p)}
    if prev.exists():
        lookup = {}
        for r in read(prev / "inventory.csv"):
            for t in ("doi", "other_doi", "pmcid"):
                for v in r[t].lower().split("|"):
                    if v and v in keys:
                        assert v not in lookup or lookup[v] == r["record"]
                        lookup[v] = r["record"]
        assert any(
            t["pmcid"] == "PMC9977011" and t["pmid"] == "36857355"
            for t in read(prev / "inventory.csv")
        )
        lookup["10.1371/journal.pone.0280508"] = "PMID:36857355"
        prior = read(prev / "evidence.csv") + read(
            here.parent / "2026-12-16-emc-tables" / "evidence.csv"
        )
        roster = {r["record"]: r["rank"] for r in read(here / "rows/roster.csv")}
        links = []
        for ref in sorted(keys):
            uid = lookup.get(ref, "linked:" + ref)
            links.append(
                {
                    "key": ref,
                    "record": uid,
                    "rank": roster.get(uid, ""),
                    "previous_tests": str(sum(x["record"] == uid for x in prior)),
                    "link": url(ref),
                }
            )
        check("reports.csv", links)
    ln = {r["key"]: r for r in read(here / "reports.csv")}
    assert set(ln) == keys
    for p in claims:
        part = p.parent.name
        for r in read(p):
            assert len(r) == 10 and all(r.values()), r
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
            assert ln[ref]["link"] == url(ref)
            context = {
                "identity": "molecular identity",
                "prognosis": "prognostic marker",
                "links": "linked reporting",
            }.get(part, "clinical check")
            if part == "genomics" and r["id"] == "genomics-02":
                context = "molecular identity"
            if r["stream"] == "mixed_context":
                context = "mixed population"
            r.update(
                record=ln[ref]["record"],
                source=url(ref),
                section=part,
                review="AI only",
                context=context,
            )
            rows.append(r)
    assert len(rows) == len({r["id"] for r in rows}) == 274 and len(ln) == 53
    if prev.exists():
        assert list(rows[0]) == list(prior[0])
        assert not {r["id"] for r in prior} & {r["id"] for r in rows}
    check("evidence.csv", rows)
    print(
        len(ln),
        "report keys,",
        sum(1 for r in ln.values() if r["rank"]),
        "from the table screen,",
        Counter(r["status"] for r in rows),
    )


if __name__ == "__main__":
    main()
