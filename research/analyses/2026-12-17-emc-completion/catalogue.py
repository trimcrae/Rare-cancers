"""Reconcile ten dated packets without changing the frozen inventory."""

import csv
import sys
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
tracker = here.parents[1] / "emc-review-progress"
sys.path.insert(0, str(tracker))
from track import Catalogue, original_groups, paired_batch, read


def folder(k):
    return here.parent / (
        ("2026-12-17-emc-" if k == "transfer" else "2026-12-16-emc-") + k
    )


def put(path, rows):
    if sys.argv[1:] == ["--write"]:
        with path.open("w") as fp:
            w = csv.DictWriter(fp, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    assert read(path) == rows, path


def validate():
    cat = Catalogue()
    _, _, paired, _, _ = original_groups(here.parent, cat)
    original = set(cat.records)
    prior = Counter()
    checks = set()
    for k in (
        "systematic",
        "tables",
        "recurrence",
        "survival",
        "diagnosis",
        "safety",
        "combination",
        "landmarks",
        "transfer",
    ):
        paths = [folder(k) / "additions/records.csv"]
        if k == "diagnosis":
            paths.extend(
                folder(k) / "additions" / file for file in ("context.csv", "liu.csv")
            )
        for path in paths:
            if path.is_file():
                for r in read(path):
                    cat.register(r)
        if k in ("survival", "diagnosis", "safety"):
            paired.update(paired_batch(folder(k) / "screen", cat))
    # Freeze crosswalk membership even if new candidates arrive later today.
    prior_keys = [
        "PMID:40145751",
        "PMID:33639455",
        "PMID:29732738",
        "PMID:42858505",
        "DOI:10.1007/s12254-026-01116-0",
        "DOI:10.1302/1358-992x.2020.11.005",
    ]
    for r in read(tracker / "candidates.csv"):
        if r["record"] in prior_keys:
            cat.register(r)
    for k in (
        "systematic",
        "tables",
        "recurrence",
        "survival",
        "diagnosis",
        "safety",
        "combination",
        "landmarks",
        "transfer",
    ):
        for r in read(folder(k) / "evidence.csv"):
            checks.add(r["id"])
            prior[cat.resolve(r["record"], r["report"])] += 1
    paired.update(paired_batch(folder("combination") / "screen", cat))
    paired.update(paired_batch(folder("landmarks") / "screen", cat))
    paired.update(paired_batch(folder("transfer") / "screen", cat))
    assert (
        len(original) == 2930
        and len(original & paired) == 2570
        and len(checks) == 2230
        and len(prior) == 306
    )
    roster = read(here / "screen/roster.csv")
    additional = set(cat.records) - original - paired
    assert len(additional) == 136 and {r["record"] for r in roster[:136]} == additional
    unseen = original - paired
    tb = [
        v
        for k in ("tables", "recurrence")
        for r in read(folder(k) / "screen/decisions.csv")
        if (v := r["record"]) in unseen
    ]
    order = tb + [
        v
        for r in read(folder("systematic") / "metadata/linked.csv")
        if (v := "PMID:" + r["pmid"]) in unseen and v not in tb
    ]
    assert len(tb) == 0 and len(set(order)) == len(order) == 360
    assert order[:164] == [r["record"] for r in roster[136:300]]
    for r in read(folder("transfer") / "additions/titles.csv"):
        assert cat.records[r["record"]]["title"] == r["prior"]
        cat.records[r["record"]]["title"] = r["title"]
    assert len(cat.records) == 3383
    for r in read(here / "additions/records.csv"):
        assert cat.register(r) == r["record"]
    assert len(cat.records) == 3425
    for r in roster:
        assert cat.records[r["record"]]["title"] == r["title"]
    paired.update(paired_batch(here / "screen", cat))
    assert len(paired) == 3192 and len(original - paired) == 196
    for r in read(here / "additions/discovery.csv"):
        assert cat.resolve(r["identifier"], r["doi"]) == r["record"]
    combined = []
    reports = {}
    for path in sorted(here.glob("*/checks.csv")):
        for r in read(path):
            key = r["report"]
            record = cat.resolve(key)
            link = (
                "https://pubmed.ncbi.nlm.nih.gov/" + key[5:] + "/"
                if key.startswith("pmid:")
                else "https://doi.org/" + key
            )
            if key.startswith("CTOS:"):
                link = (
                    "https://www.ctos.org/Portals/0/PDF/2015%20CTOS%20Final%20Program.pdf#page="
                    + str(
                        {
                            "Paper037": 129,
                            "2325710": 162,
                            "2338727": 163,
                            "2329516": 199,
                            "2339451": 274,
                            "2329336": 279,
                        }[key.split(":")[-1]]
                    )
                )
            assert len(r) == 10 and all(r.values()) and r["id"] not in checks
            assert r["status"] in (
                "compatible",
                "conditional",
                "unresolved",
                "conflict_as_printed",
                "publicly_corrected",
            )
            assert r["stream"] in (
                "primary",
                "secondary",
                "downstream",
                "mixed_context",
            )
            checks.add(r["id"])
            combined.append(
                dict(
                    **r,
                    record=record,
                    source=link,
                    section=path.parent.name,
                    review="AI only",
                    context="backlog, meeting evidence and linked outcomes",
                )
            )
            reports[key] = {
                "report": key,
                "record": record,
                "previous_tests": str(prior[record]),
                "link": link,
            }
    new = Counter(r["record"] for r in combined)
    assert len(combined) == 214
    put(here / "evidence.csv", combined)
    put(
        here / "reports.csv",
        [
            dict(**v, new_tests=str(new[v["record"]]))
            for k, v in sorted(reports.items())
        ],
    )
    print(
        "Checks",
        len(combined),
        "records",
        len(new),
        "cumulative",
        len(checks),
        len(prior + new),
        "status",
        Counter(r["status"] for r in combined),
    )


if __name__ == "__main__":
    validate()
