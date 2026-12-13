"""Measure re-selection of the same public sequencing records under two diagnosis filters."""

import argparse
import csv
import hashlib
import io
import json
import urllib.request
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
COLS = [
    "code",
    "label",
    "by_code",
    "by_label",
    "both",
    "by_code_with_entry",
    "by_label_with_entry",
]
INTEREST = {"EMCHS", "SEF", "ES"}


def parse(b):
    reader = io.StringIO(b.decode("utf-8-sig"))
    return list(
        csv.DictReader(
            (line for line in reader if line.strip() and not line.startswith("#")),
            delimiter="\t",
        )
    )


def get(k, roots):
    m = json.loads((HERE / "sources.json").read_text())[k]
    if roots:
        f = next(r / k for r in roots if (r / k).is_file())
        b = f.read_bytes()
    else:
        with urllib.request.urlopen(m["url"], timeout=80) as response:
            b = response.read()
    assert hashlib.sha256(b).hexdigest() == m["sha256"]
    return b


def index(terms):
    lookup = defaultdict(set)
    for code, (name, _) in terms.items():
        lookup[name].add(code)
    return {
        code: name
        for name, codes in lookup.items()
        if len(codes) == 1
        for code in codes
    }


def selected(code, n, m):
    return code in INTEREST or max(n, m) >= 20


def extract(terms, roots):
    cohort = parse(get("msk_ch_2023_clinical_sample", roots))
    matrix = parse(get("data_gene_panel_matrix.txt", roots))
    assayed = set(
        get("cases_sequenced.txt", roots)
        .decode()
        .split("case_list_ids:")[-1]
        .strip()
        .split()
    )
    panels = {r["SAMPLE_ID"]: r["mutations"] for r in matrix}
    assert len(panels) == len(matrix) == len(cohort) == 42714
    assert panels.keys() == assayed == {r["SAMPLE_ID"] for r in cohort}
    assert all(panels[r["SAMPLE_ID"]] == r["GENE_PANEL"] != "" for r in cohort)
    counts = Counter(
        r["Tumor_Sample_Barcode"] for r in parse(get("data_mutations.txt", roots))
    )
    assert (
        sum(counts.values()) == 30075
        and len(counts) == 15845
        and counts.keys() <= assayed
    )
    print(
        "Mutation file entries, distinct samples represented, samples sequenced",
        sum(counts.values()),
        len(counts),
        len(assayed),
    )
    bycode = defaultdict(set)
    byname = defaultdict(set)
    for r in cohort:
        bycode[r["ONCOTREE_CODE"]].add(r["SAMPLE_ID"])
        byname[r["CANCER_TYPE_DETAILED"]].add(r["SAMPLE_ID"])

    def with_entry(records):
        return len(records & counts.keys()) if len(records) >= 10 else ""

    data = []
    for code, label in sorted(index(terms).items()):
        a, b = bycode[code], byname[label]
        if selected(code, len(a), len(b)):
            data.append(
                [code, label, len(a), len(b), len(a & b), with_entry(a), with_entry(b)]
            )
    return data


def replay(terms, data):
    with (HERE.parent / "labels/cross-tab.csv").open(newline="", encoding="utf-8") as f:
        cells = list(csv.DictReader(f))
    keys = {}
    for code, name in sorted(index(terms).items()):
        n = m = t = 0
        for r in cells:
            k = int(r["records"])
            a = r["ONCOTREE_CODE"] == code
            b = r["CANCER_TYPE_DETAILED"] == name
            n += k * a
            m += k * b
            t += k * (a and b)
        if selected(code, n, m):
            keys[code] = [name, n, m, t]
    assert len(data) == len(keys) == 188
    assert keys == {row[0]: row[1:5] for row in data}
    for r in data:
        for n, k in zip(r[2:4], r[5:7]):
            assert (k == "" and n < 10) or (n >= 10 and 0 <= k <= n)
    assert {r[0]: r[2:] for r in data if r[0] in INTEREST} == {
        "EMCHS": [10, 0, 0, 2, ""],
        "ES": [118, 452, 118, 16, 76],
        "SEF": [12, 1769, 12, 1, 504],
    }
    for limit in [20, 50, 100]:
        qualifying = [r for r in data if max(r[2:4]) >= limit]
        overlap = [r for r in qualifying if min(r[2:4]) >= limit]
        gaps = [abs(Fraction(r[5], r[2]) - Fraction(r[6], r[3])) * 100 for r in overlap]
        dif = sum(not (r[2] == r[3] == r[4]) for r in qualifying)
        zero = sum(r[3] == 0 for r in qualifying)
        assert (len(qualifying), dif, zero, len(overlap)) == {
            20: (187, 183, 144, 34),
            50: (126, 123, 89, 29),
            100: (76, 75, 46, 23),
        }[limit]
        print(
            "Minimum, eligible, differing membership, no name matches, both large enough, median and maximum absolute gap (pp), gap >=5 pp",
            limit,
            len(qualifying),
            dif,
            zero,
            len(overlap),
            round(float(median(gaps)), 2),
            round(float(max(gaps)), 2),
            sum(x >= 5 for x in gaps),
        )


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Run with assertions enabled")
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group()
    g.add_argument("--raw", type=Path, nargs="+")
    g.add_argument("--fetch", action="store_true")
    args = p.parse_args()
    terms = json.loads((HERE.parent / "labels/terms.json").read_text())
    with (HERE / "selections.csv").open(encoding="utf-8", newline="") as f:
        rd = csv.reader(f)
        assert next(rd) == COLS
        table = [r[:2] + [int(x) if x else "" for x in r[2:]] for r in rd]
    replay(terms, table)
    if args.raw or args.fetch:
        assert table == extract(terms, args.raw)
