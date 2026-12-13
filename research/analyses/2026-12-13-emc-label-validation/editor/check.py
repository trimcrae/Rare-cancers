"""Count identical and superficially equal selection sizes without any identifiers."""

import argparse
import csv
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def tabulate(study, pairs, d):
    a, b, both = Counter(), Counter(), Counter()
    for (c, n), count in pairs.items():
        c, n = d.f(c), d.f(n)
        a[c] += count
        b[n] += count
        both[c, n] += count
    out = Counter()
    for name, codes in d.names.items():
        if len(codes) != 1:
            continue
        code = next(iter(codes))
        if not a[code] and not b[name]:
            continue
        if a[code] != b[name]:
            out["unequal"] += 1
        elif both[code, name] == a[code]:
            out["same"] += 1
        else:
            out["hidden"] += 1
            print(study, code, a[code], both[code, name])
    return out


def compute(root, cache):
    spec = importlib.util.spec_from_file_location("earlier", root / "contrast/check.py")
    prev = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prev)
    d = prev.Dictionary(True)
    records = {}
    for row in prev.read(root / "scope/studies.csv"):
        k = row["study"]
        f = next(
            x
            for directory in cache
            for x in (
                directory / (k + "_clinical_sample"),
                directory / k / "data_clinical_sample.txt",
            )
            if x.exists()
        )
        pairs = prev.tally(f, row["sha256"])
        assert sum(pairs.values()) == int(row["rows"])
        records["file", k] = tabulate(k, pairs, d)
    secondary = defaultdict(Counter)
    for row in prev.read(root / "api/counts.csv"):
        secondary[row["study"]][row["ONCOTREE_CODE"], row["CANCER_TYPE_DETAILED"]] += (
            int(row["records"])
        )
    for k, pairs in secondary.items():
        records["api", k] = tabulate(k, pairs, d)
    assert len(records) == 507
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root", type=Path, default=HERE.parents[1] / "2026-12-13-emc-cohort-labels"
    )
    parser.add_argument("--raw", type=Path, nargs="+")
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()
    dest = HERE / "selections.csv"
    if args.raw:
        data = compute(args.root, args.raw)
        if args.save:
            with dest.open("w", encoding="utf8", newline="") as f:
                w = csv.writer(f, lineterminator="\n")
                w.writerow(["source", "study", "unequal", "same", "hidden"])
                for (s, k), r in sorted(data.items()):
                    w.writerow([s, k, r["unequal"], r["same"], r["hidden"]])
    with dest.open(encoding="utf8", newline="") as f:
        saved = {
            (s, k): Counter(unequal=int(a), same=int(b), hidden=int(c))
            for s, k, a, b, c in list(csv.reader(f))[1:]
        }
    if args.raw:
        assert data == saved
    with (args.root / "contrast/studies.csv").open(encoding="utf8", newline="") as f:
        eligible = {
            (x["source"], x["study"]): int(x["eligible"]) > 0 for x in csv.DictReader(f)
        }
    assert set(eligible) == set(saved) and len(saved) == 507
    assert {k for (s, k), r in saved.items() if r["hidden"]} == {
        "bladder_columbia_msk_2018"
    }
    for s in ("file", "api"):
        kept = [v for k, v in saved.items() if k[0] == s and eligible[k]]
        assert len(kept) == (410 if s == "file" else 39)
        assert sum(kept, Counter()) == (
            Counter(unequal=647, same=3291, hidden=2)
            if s == "file"
            else Counter(unequal=7, same=908)
        )

        result = [x for (src, k), x in saved.items() if src == s]
        assert sum(result, Counter()) == (
            Counter(unequal=1085, same=3291, hidden=2)
            if s == "file"
            else Counter(unequal=9, same=908)
        )
        print(
            s,
            len(result),
            sum(result, Counter()),
            sum(x["hidden"] > 0 for x in result),
            sum(x["same"] + x["hidden"] > 0 for x in result),
        )


if __name__ == "__main__":
    main()
