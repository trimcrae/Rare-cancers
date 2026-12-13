"""Public aggregate comparisons only. No sample-level exports or identifiers."""

import csv
import hashlib
import json
import sys
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def get(tag, scope):
    m = json.loads((HERE / "sources.json").read_bytes())[tag]
    if scope == "--fetch":
        with urllib.request.urlopen(m["url"], timeout=35) as u:
            b = u.read()
    else:
        b = (Path(scope) / tag).read_bytes()
    assert hashlib.sha256(b).hexdigest() == m["sha256"]
    return b.decode("utf-8-sig")


def rows(t):
    data = csv.DictReader(
        (x for x in t.splitlines() if x and not x.startswith("#")), delimiter="\t"
    )
    for row in data:
        values = tuple(
            (row.get(k) or "").strip()
            for k in ["CANCER_TYPE", "ONCOTREE_CODE", "CANCER_TYPE_DETAILED"]
        )
        yield row["PATIENT_ID"], values


def usable(value):
    return value.upper() not in {
        "",
        "NA",
        "N/A",
        "UNKNOWN",
        "UNK",
        "NOT AVAILABLE",
        "NOT APPLICABLE",
    }


def runs(scope):
    terms = {
        x["cancerTypeId"].upper(): x["name"] for x in json.loads(get("oncocb", scope))
    }
    d = defaultdict(Counter)
    g = defaultdict(Counter)
    keymap = {}
    for key, arr in rows(get("msk_ch_2023", scope)):
        broad, code, name = arr
        assert usable(key) and key not in keymap
        keymap[key] = arr
        if all(map(usable, arr)):
            d[code][name] += 1
            g[broad][name] += 1
    for desc, v in [("code", d), ("category", g)]:
        outcome = (
            len(v),
            sum(len(p) > 1 for p in v.values()),
            sum(sum(p.values()) for p in v.values()),
            sum(sum(p.values()) - max(p.values()) for p in v.values()),
        )
        assert (
            outcome
            == {"code": (508, 7, 42302, 7), "category": (71, 16, 42302, 17)}[desc]
        )
        print(desc, outcome)
    assert all(sum(k == max(p.values()) for k in p.values()) == 1 for p in g.values())
    rare = [
        (code, name)
        for broad, code, name in keymap.values()
        if all(map(usable, (broad, code, name)))
        and name != g[broad].most_common(1)[0][0]
    ]
    assert len(rare) == 17 and sum(terms.get(c) == n for c, n in rare) == 15
    for src in ["msk_impact_2017", "sarcoma_mskcc_2022", "msk_ch_2020"]:
        other = defaultdict(set)
        for k, t in rows(get(src, scope)):
            if usable(k):
                other[k].add(t)
        shared = other.keys() & keymap.keys()
        overlap = [
            (keymap[k], next(iter(other[k]))) for k in shared if len(other[k]) == 1
        ]
        counts = [src, len(other), len(shared), len(overlap)]
        for i in range(3):
            valid = [(x[i], y[i]) for x, y in overlap if usable(x[i]) and usable(y[i])]
            counts.extend([len(valid), sum(i == j for i, j in valid)])
        common = [
            (x, y) for x, y in overlap if all(map(usable, x + y)) and x[1] == y[1]
        ]
        counts.extend([len(common), sum(x[2] == y[2] for x, y in common)])
        same = [(x, y) for x, y in common if x[0] == y[0]]
        diff = [(x, y) for x, y in same if x[2] != y[2] and x[1] in terms]
        counts.extend(
            [
                len(same),
                sum(x[2] != y[2] for x, y in same),
                len(diff),
                sum(x[2] == terms[x[1]] for x, y in diff),
                sum(y[2] == terms[y[1]] for x, y in diff),
            ]
        )
        broad = [(x[0], y[0]) for x, y in overlap if usable(x[0]) and usable(y[0])]
        A = Counter(x for x, y in broad)
        B = Counter(y for x, y in broad)
        counts.append(round(sum(n * B[c] for c, n in A.items()) / len(broad), 2))
        yield counts


HEADER = [
    "study",
    "distinct_keys",
    "shared_keys",
    "unambiguous",
    "shared_broad",
    "matched_broad",
    "shared_code",
    "matched_code",
    "shared_name",
    "matched_name",
    "equal_code_complete",
    "equal_code_same_name",
    "equal_code_broad_complete",
    "different_names",
    "mapped_different_names",
    "index_name_matches",
    "other_name_matches",
    "random_broad",
]


def validate(records):
    assert len(records) == 3
    for item in records:
        assert len(item) == len(HEADER)
        study, n, h, u, b, x, c, y, d, z, i, a, e, w, t, l, m, expect = item
        assert n >= h >= u >= b >= x > expect and u >= c >= y >= i >= a and u >= d >= z
        assert i >= e >= w >= t >= l + m and l == 0
        if study == "msk_impact_2017":
            assert (e, w, t, l, m) == (8656, 3443, 3326, 0, 3263)
        if study == "sarcoma_mskcc_2022":
            assert (b, x, d, z, c) == (2045, 1965, 2045, 678, 0)
        if study == "msk_ch_2020":
            assert (e, w, t, l, m) == (3102, 1170, 1055, 0, 1055)
        print(
            study,
            "matched keys, fully observed same broad and code, different names",
            h,
            e,
            w,
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    dst = HERE / "paired.csv"
    if len(sys.argv) == 3 and sys.argv[2] == "--write":
        result = list(runs(sys.argv[1]))
        validate(result)
        with dst.open("w", newline="") as out:
            wr = csv.writer(out, lineterminator="\n")
            wr.writerow(HEADER)
            wr.writerows(result)
    else:
        with dst.open(newline="") as f:
            rd = csv.reader(f)
            assert next(rd) == HEADER
            saved = [[row[0], *map(int, row[1:-1]), float(row[-1])] for row in rd]
        validate(saved)
        if len(sys.argv) == 2:
            assert saved == list(runs(sys.argv[1]))
