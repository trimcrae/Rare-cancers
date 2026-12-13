"""Test exact and descendant-inclusive cohort definitions on the same frozen data."""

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
BASE = HERE.parent / "2026-12-13-emc-cohort-labels"
TERMS = json.loads((BASE / "labels/terms.json").read_text())
NAMES = Counter(r[0] for r in TERMS.values())
UNIQUE = {c: n for c, (n, p) in TERMS.items() if NAMES[n] == 1}
assert len(UNIQUE) == 871
LEAVES = set(UNIQUE) - {p for _, p in TERMS.values()}
OUTPUT = HERE / "descendants.csv"
HEADER = [
    "code",
    "term",
    "leaf",
    "code_n",
    "name_n",
    "shared_n",
    "code_listed",
    "name_listed",
]


def membership(expand):
    codes, names = defaultdict(set), defaultdict(set)
    for c, (n, _) in TERMS.items():
        path = set()
        term = c
        while term in TERMS:
            assert term not in path
            path.add(term)
            if not expand:
                break
            term = TERMS[term][1]
        codes[c] = path & UNIQUE.keys()
        if c in UNIQUE:
            names[n] = codes[c]
    return codes, names


def select(cells, expand):
    codes, names = membership(expand)
    data = {k: [0] * 5 for k in UNIQUE}
    for (c, n), (size, listed) in cells.items():
        a, b = codes.get(c, set()), names.get(n, set())
        for key in a | b:
            x = data[key]
            if key in a:
                x[0] += size
                x[3] += listed
            if key in b:
                x[1] += size
                x[4] += listed
            if key in a & b:
                x[2] += size
    return {
        code: [n, m, o, i if n >= 10 else "", j if m >= 10 else ""]
        for code, (n, m, o, i, j) in data.items()
        if max(n, m) >= 20 or code in {"EMCHS", "ES", "SEF"}
    }


def rows(file):
    return csv.DictReader(
        (s for s in io.StringIO(file.decode("utf-8-sig")) if not s.startswith("#")),
        delimiter="\t",
    )


def primary(roots):
    def read(k):
        src = json.loads((BASE / "reuse/sources.json").read_text())[k]
        if roots:
            raw = next(d / k for d in roots if (d / k).is_file()).read_bytes()
        else:
            with urllib.request.urlopen(src["url"], timeout=90) as r:
                raw = r.read()
        assert hashlib.sha256(raw).hexdigest() == src["sha256"]
        return raw

    entries = Counter(
        r["Tumor_Sample_Barcode"] for r in rows(read("data_mutations.txt"))
    )
    assert len(entries) == 15845 and entries.total() == 30075
    seen = set()
    cells = defaultdict(lambda: [0, 0])
    for r in rows(read("msk_ch_2023_clinical_sample")):
        sid = r["SAMPLE_ID"]
        assert sid not in seen
        seen.add(sid)
        cell = cells[(r["ONCOTREE_CODE"], r["CANCER_TYPE_DETAILED"])]
        cell[0] += 1
        cell[1] += sid in entries
    assert len(seen) == 42714 and entries.keys() <= seen
    return cells


def read_table(path):
    with path.open(encoding="utf-8", newline="") as file:
        rd = csv.reader(file)
        extra = path == OUTPUT
        if extra:
            assert next(rd) == HEADER
        else:
            next(rd)
        table = {}
        for k, term, *values in rd:
            assert k not in table and UNIQUE[k] == term
            if extra:
                assert int(values.pop(0)) == (k in LEAVES)
            table[k] = [int(x) if x else "" for x in values]
        return table


def metrics(data, keys):
    eligible = [data[k] for k in keys if max(data[k][:2]) >= 20]
    gaps = [
        100 * abs(Fraction(i, n) - Fraction(j, m))
        for n, m, o, i, j in eligible
        if min(n, m) >= 20
    ]
    return [
        len(eligible),
        sum(not (n == m == o) for n, m, o, *_ in eligible),
        sum(n == 0 for n, *_ in eligible),
        sum(m == 0 for n, m, *_ in eligible),
        len(gaps),
        round(float(median(gaps)), 2),
        round(float(max(gaps)), 2),
        sum(x >= 5 for x in gaps),
    ]


def main(args):
    exact = read_table(BASE / "reuse/selections.csv")
    if args.raw or args.fetch:
        raw = primary(args.raw)
        assert select(raw, False) == exact
        expanded = select(raw, True)
        if args.write:
            with OUTPUT.open("w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f, lineterminator="\n")
                writer.writerow(HEADER)
                for k in sorted(expanded):
                    writer.writerow([k, UNIQUE[k], int(k in LEAVES), *expanded[k]])
        assert read_table(OUTPUT) == expanded
    expanded = read_table(OUTPUT)
    with (BASE / "labels/cross-tab.csv").open(encoding="utf-8", newline="") as f:
        cells = {
            (r["ONCOTREE_CODE"], r["CANCER_TYPE_DETAILED"]): (int(r["records"]), 0)
            for r in csv.DictReader(f)
        }
    assert sum(r[0] for r in cells.values()) == 42714
    for dataset, is_expanded in [(exact, False), (expanded, True)]:
        test = select(cells, is_expanded)
        assert test.keys() == dataset.keys()
        for k, v in dataset.items():
            assert v[:3] == test[k][:3]
            for n, y in zip(v[:2], v[3:]):
                assert (n < 10 and y == "") or (n >= 10 and 0 <= y <= n)
    assert exact.keys() <= expanded.keys()
    assert all(exact[k] == expanded[k] for k in LEAVES & expanded.keys())
    for k, v in exact.items():
        assert all(a <= b for a, b in zip(v[:3], expanded[k][:3]))

    def qualify(d):
        return {k for k, r in d.items() if min(r[:2]) >= 20}

    expected = {
        "exact": [187, 183, 0, 144, 34, 1.84, 12.42, 9],
        "expanded": [255, 232, 0, 154, 85, 0.47, 21.79, 13],
        "fixed exact": [34, 30, 0, 0, 34, 1.84, 12.42, 9],
        "fixed expanded": [34, 30, 0, 0, 34, 1.61, 12.42, 9],
        "new terms": [51, 32, 0, 0, 51, 0.10, 21.79, 4],
        "leaf": [152, 148, 0, 116, 29, 1.80, 12.42, 8],
    }
    # Every sample in a given cell shares both selections. Compare sets, not totals.
    code_members, name_members = membership(True)
    signatures = defaultdict(list)
    for k in sorted(qualify(expanded)):
        signature = tuple(
            (k in code_members[c], k in name_members[n]) for c, n in cells
        )
        signatures[signature].append(k)
    aliases = [v for v in signatures.values() if len(v) > 1]
    assert len(signatures) == 83
    assert aliases == [["AMPCA", "AMPULLA_OF_VATER"], ["GBC", "ICPN"]]
    print("Expanded terms returning identical pairs of sets", aliases)
    fixed = qualify(exact)
    additional = qualify(expanded) - fixed
    print(
        "Rule | either >=20 | differ | empty code | empty name | both >=20 | median pp | max pp | >=5 pp"
    )
    for label, ds, keys in [
        ("exact", exact, set(exact)),
        ("expanded", expanded, set(expanded)),
        ("fixed exact", exact, fixed),
        ("fixed expanded", expanded, fixed),
        ("new terms", expanded, additional),
        ("leaf", exact, LEAVES & exact.keys()),
    ]:
        result = metrics(ds, keys)
        assert result == expected[label]
        print(label, result)
    for c in ["EMCHS", "ES", "SEF"]:
        print(c, c in LEAVES, exact[c], expanded[c])


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Assertions required")
    parser = argparse.ArgumentParser()
    opt = parser.add_mutually_exclusive_group()
    opt.add_argument("--fetch", action="store_true")
    opt.add_argument("--raw", type=Path, nargs="+")
    parser.add_argument("--write", action="store_true")
    main(parser.parse_args())
