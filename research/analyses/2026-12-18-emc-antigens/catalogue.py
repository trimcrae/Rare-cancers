"""Reconcile twenty-four dated packets without changing the frozen inventory."""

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
        (
            "2026-12-17-emc-"
            if k
            in (
                "transfer",
                "completion",
                "registry",
                "eribulin",
                "local",
                "treatment",
                "panels",
                "sunitinib",
                "outcomes",
                "guidance",
                "checkpoint",
                "comparisons",
                "reconciliation",
                "intervals",
                "denominators",
            )
            else "2026-12-16-emc-"
        )
        + k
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
        "completion",
        "registry",
        "eribulin",
        "local",
        "treatment",
        "panels",
        "sunitinib",
        "outcomes",
        "guidance",
        "checkpoint",
        "comparisons",
        "reconciliation",
        "intervals",
        "denominators",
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
        "completion",
        "registry",
        "eribulin",
        "local",
        "treatment",
        "panels",
        "sunitinib",
        "outcomes",
        "guidance",
        "checkpoint",
        "comparisons",
        "reconciliation",
        "intervals",
        "denominators",
    ):
        for r in read(folder(k) / "evidence.csv"):
            checks.add(r["id"])
            prior[cat.resolve(r["record"], r["report"])] += 1
    paired.update(paired_batch(folder("combination") / "screen", cat))
    paired.update(paired_batch(folder("landmarks") / "screen", cat))
    paired.update(paired_batch(folder("transfer") / "screen", cat))
    paired.update(paired_batch(folder("completion") / "screen", cat))
    paired.update(paired_batch(folder("registry") / "screen", cat))
    paired.update(paired_batch(folder("eribulin") / "screen", cat))
    paired.update(paired_batch(folder("local") / "screen", cat))
    paired.update(paired_batch(folder("treatment") / "screen", cat))
    paired.update(paired_batch(folder("panels") / "screen", cat))
    paired.update(paired_batch(folder("sunitinib") / "screen", cat))
    paired.update(paired_batch(folder("outcomes") / "screen", cat))
    paired.update(paired_batch(folder("guidance") / "screen", cat))
    paired.update(paired_batch(folder("checkpoint") / "screen", cat))
    paired.update(paired_batch(folder("comparisons") / "screen", cat))
    paired.update(paired_batch(folder("reconciliation") / "screen", cat))
    paired.update(paired_batch(folder("intervals") / "screen", cat))
    paired.update(paired_batch(folder("denominators") / "screen", cat))
    assert (
        len(original) == 2930
        and len(original & paired) == 2930
        and len(checks) == 6442
        and len(prior) == 621
    )
    roster = read(here / "screen/roster.csv")
    assert paired == set(cat.records)
    previous = set(paired)
    for r in read(folder("transfer") / "additions/titles.csv"):
        assert cat.records[r["record"]]["title"] == r["prior"]
        cat.records[r["record"]]["title"] = r["title"]
    assert len(cat.records) == 6390
    for r in read(here / "additions/records.csv"):
        assert cat.register(r) == r["record"], r
    for r in read(folder("comparisons") / "additions/titles.csv"):
        assert cat.records[r["record"]]["title"] == r["prior"]
        cat.records[r["record"]]["title"] = r["title"]
    assert len(cat.records) == 6655
    assert {r["record"] for r in roster} == (set(cat.records) - previous)
    for r in roster:
        assert cat.records[r["record"]]["title"].rstrip(".") == r["title"].rstrip(".")
    paired.update(paired_batch(here / "screen", cat))
    assert paired == set(cat.records) and len(paired) == 6655
    for r in read(here / "additions/discovery.csv"):
        assert (
            cat.resolve(r["identifier"], "CTG:" + r["identifier"], r["doi"])
            == r["record"]
        ), r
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
            if key.startswith(
                ("CTG:", "CorpusId:", "EudraCT:", "W", "FDA:", "DOI:", "PMID:")
            ):
                link = cat.records[record]["source"]
            assert len(r) == 10 and all(r.values()) and r["id"] not in checks, r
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
                    context="treatment, prognosis, diagnostic and secondary comparisons",
                )
            )
            reports[key] = {
                "report": key,
                "record": record,
                "previous_tests": str(prior[record]),
                "link": link,
            }
    new = Counter(r["record"] for r in combined)
    assert len(combined) == 342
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
