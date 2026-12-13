"""Reproduce marginal counts and optional original file aggregation without patient joins."""

import csv
import hashlib
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
UT = "Upper Tract Urothelial Carcinoma"
BL = "Bladder Urothelial Carcinoma"
terms = {"UTUC": UT, "BLCA": BL}


def load(path):
    fields = [
        "ONCOTREE_CODE",
        "CANCER_TYPE_DETAILED",
        "TISSUE_SITE",
        "SAMPLE_CLASS",
        "TMB_NONSYNONYMOUS",
    ]
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(
            (x for x in f if not x.startswith("#")), delimiter="\t"
        ):
            yield tuple(row[k] for k in fields)


def tally(rows):
    counts = Counter()
    groups = defaultdict(list)
    support = Counter()
    model = Counter()
    for code, name, site, kind, score in rows:
        assert math.isfinite(float(score))
        counts[code, name] += 1
        groups["code", terms[code]].append(float(score))
        groups["name", name].append(float(score))
        if terms[code] != name:
            support[code, site] += 1
            model[kind] += 1
    return {
        "cross_counts": [[code, name, n] for (code, name), n in sorted(counts.items())],
        "median_score": [
            [field, group, len(values), median(values)]
            for (field, group), values in sorted(groups.items())
        ],
        "discordant_tissue": [
            [code, site, n] for (code, site), n in sorted(support.items())
        ],
        "discordant_class": dict(sorted(model.items())),
    }


def main():
    data = json.loads((HERE / "counts.json").read_bytes())
    sources = json.loads((HERE / "sources.json").read_bytes())
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
        assert (
            hashlib.sha256(path.read_bytes()).hexdigest() == sources["file"]["sha256"]
        )
        assert tally(load(path)) == data
    pairs = {(code, n): v for code, n, v in data["cross_counts"]}
    assert pairs == {
        ("BLCA", BL): 115,
        ("BLCA", UT): 7,
        ("UTUC", BL): 7,
        ("UTUC", UT): 1,
    }
    assert sum(v for (c, n), v in pairs.items() if c == "UTUC" or n == UT) == 15
    assert sum(x[-1] for x in data["discordant_tissue"]) == 14
    for key, val in (
        ("ONCOTREE_CODE", {"BLCA": 122, "UTUC": 8}),
        ("CANCER_TYPE_DETAILED", {BL: 122, UT: 8}),
    ):
        assert sources[key]["counts"] == val
    s = {(k, group): m for k, group, n, m in data["median_score"]}
    assert s["code", UT] < s["code", BL] and s["name", UT] > s["name", BL]
    print(
        "One shared upper tract row among 15 selected by either label. Median ordering changes."
    )


if __name__ == "__main__":
    main()
