"""How closely do detailed names reproduce broad groups? Check all 34 eligible terms."""

import argparse
import csv
import hashlib
import io
import json
import urllib.request
from collections import Counter
from fractions import Fraction
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-13-emc-cohort-labels"
OUT = HERE / "grouping.csv"


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fetch(key, dirs):
    receipt = json.loads((BASE / "reuse/sources.json").read_text())[key]
    if dirs:
        raw = next(d / key for d in dirs if (d / key).is_file()).read_bytes()
    else:
        with urllib.request.urlopen(receipt["url"], timeout=90) as res:
            raw = res.read()
    assert hashlib.sha256(raw).hexdigest() == receipt["sha256"]
    return csv.DictReader(
        (
            line
            for line in io.StringIO(raw.decode("utf-8-sig"))
            if not line.startswith("#")
        ),
        delimiter="\t",
    )


def raw_counts(dirs):
    entries = {r["Tumor_Sample_Barcode"] for r in fetch("data_mutations.txt", dirs)}
    assert len(entries) == 15845
    total = Counter()
    listed = Counter()
    seen = set()
    for r in fetch("msk_ch_2023_clinical_sample", dirs):
        sid = r["SAMPLE_ID"]
        assert sid not in seen
        seen.add(sid)
        k = r["CANCER_TYPE"]
        total[k] += 1
        listed[k] += sid in entries
    assert len(seen) == 42714 and entries <= seen
    return total, listed


def main(args):
    initial = read(BASE / "reuse/selections.csv")
    cells = read(BASE / "labels/cross-tab.csv")
    expanded = {r["code"]: r for r in read(HERE / "descendants.csv")}
    terms = [
        r for r in initial if min(int(r[k]) for k in ["by_code", "by_label"]) >= 20
    ]
    assert len(terms) == 34
    live = args.raw or args.fetch
    if live:
        total, listed = raw_counts(args.raw)
    if not (live and args.write):
        data = read(OUT)
        assert len(data) == 34
        saved = {r["code"]: int(r["broad_listed"]) for r in data}
    groups = set()
    gaps = [{}, {}, {}]
    verify = []
    changed = []
    for r in terms:
        c, n = r["code"], r["label"]
        match = [x for x in cells if x["CANCER_TYPE_DETAILED"] == n]
        a, b = int(r["by_code"]), int(r["by_label"])
        assert a == int(r["both"]) and b == sum(int(x["records"]) for x in match)
        (group,) = {x["CANCER_TYPE"] for x in match}
        assert group and group not in groups
        groups.add(group)
        size = sum(int(x["records"]) for x in cells if x["CANCER_TYPE"] == group)
        if live:
            assert total[group] == size
            count = listed[group]
        else:
            count = saved[c]
        e = expanded[c]
        i, j = int(r["by_code_with_entry"]), int(r["by_label_with_entry"])
        assert 0 <= count - j <= size - b
        delta = int(e["code_n"]) - a + int(e["name_n"]) - b
        assert int(e["code_n"]) >= a and int(e["name_n"]) >= b
        if delta:
            changed.append(c)
        gaps[0][c] = 100 * abs(Fraction(i, a) - Fraction(j, b))
        gaps[1][c] = 100 * abs(Fraction(i, a) - Fraction(count, size))
        gaps[2][c] = 100 * abs(
            Fraction(int(e["code_listed"]), int(e["code_n"]))
            - Fraction(int(e["name_listed"]), int(e["name_n"]))
        )
        verify.append(
            {
                "code": c,
                "name": n,
                "broad": group,
                "code_n": str(a),
                "name_n": str(b),
                "broad_n": str(size),
                "broad_listed": str(count),
                "added_under_expansion": str(delta),
            }
        )
    if live and args.write:
        with OUT.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(verify[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(verify)
    assert verify == read(OUT)
    missing = Counter(int(z["broad_n"]) - int(z["name_n"]) for z in verify)
    assert missing == {0: 25, 1: 9}
    assert len(changed) == 4
    high = [{c for c, v in g.items() if v >= 5} for g in gaps]
    assert high[0] == high[1] == high[2] and len(high[0]) == 9
    medians = [round(float(median(g.values())), 2) for g in gaps]
    assert medians == [1.84, 1.70, 1.61]
    print(
        "Broad group minus detailed name", missing, "expanded additions affect", changed
    )
    print(
        "Median absolute gaps for exact, broad, expanded",
        medians,
        "same nine >=5",
        sorted(high[0]),
    )


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Use enabled assertions")
    p = argparse.ArgumentParser()
    opt = p.add_mutually_exclusive_group()
    opt.add_argument("--raw", type=Path, nargs="+")
    opt.add_argument("--fetch", action="store_true")
    p.add_argument("--write", action="store_true")
    main(p.parse_args())
