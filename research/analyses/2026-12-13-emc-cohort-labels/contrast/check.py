"""Compare public code/name combinations to a frozen vocabulary, without identifiers."""

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TERMS = json.loads((ROOT / "labels/terms.json").read_text())
HEAD = [
    "source",
    "study",
    "rows",
    "eligible",
    "different_branch",
    "same",
    "ancestor",
    "unresolved",
]


def read(f):
    with f.open(encoding="utf-8-sig", newline="") as data:
        return list(csv.DictReader(data))


def norm(t):
    return " ".join(t.upper().split())


class Dictionary:
    def __init__(self, fold):
        self.f = norm if fold else lambda x: x
        self.names = defaultdict(set)
        self.path = {}
        for c, (label, _) in TERMS.items():
            self.names[self.f(label)].add(c)
            parent = c
            visited = set()
            while parent != "TISSUE":
                assert parent in TERMS and parent not in visited
                visited.add(parent)
                parent = TERMS[parent][1]
            self.path[c] = visited

    def result(self, pairs):
        out = Counter()
        for (code, name), num in pairs.items():
            a = self.f(code)
            matches = self.names.get(self.f(name), set())
            if a not in self.path or len(matches) != 1:
                out["unresolved"] += num
                continue
            b = next(iter(matches))
            if a == b:
                out["same"] += num
            elif a in self.path[b] or b in self.path[a]:
                out["ancestor"] += num
            else:
                out["different_branch"] += num
        n = sum(out.values())
        return [
            n,
            n - out["unresolved"],
            out["different_branch"],
            out["same"],
            out["ancestor"],
            out["unresolved"],
        ]


def tally(f, sha=None):
    raw = f.read_bytes()
    if sha:
        assert hashlib.sha256(raw).hexdigest() == sha
    try:
        data = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        data = raw.decode("latin-1")
    it = iter(
        row.split("\t")
        for row in data.splitlines()
        if row.strip() and not row.startswith("#")
    )
    header = [norm(x) for x in next(it)]
    fields = ["ONCOTREE_CODE", "CANCER_TYPE_DETAILED"]
    pos = [header.index(c) if c in header else -1 for c in fields]
    pairs = Counter(tuple(r[i] if 0 <= i < len(r) else "" for i in pos) for r in it)
    return pairs


def extract(dirs):
    terms = Dictionary(True)
    for row in read(ROOT / "scope/studies.csv"):
        k = row["study"]
        f = next(
            x
            for d in dirs
            for x in [d / (k + "_clinical_sample"), d / k / "data_clinical_sample.txt"]
            if x.exists()
        )
        summary = terms.result(tally(f, row["sha256"]))
        assert summary[0] == int(row["rows"])
        yield ["file", k, *summary]
    secondary = defaultdict(Counter)
    for row in read(ROOT / "api/counts.csv"):
        secondary[row["study"]][
            (row["ONCOTREE_CODE"], row["CANCER_TYPE_DETAILED"])
        ] += int(row["records"])
    for study in sorted(secondary):
        yield ["api", study, *terms.result(secondary[study])]


def report(rows):
    assert len({r[1] for r in rows}) == len(rows) == 507
    assert Counter(r[0] for r in rows) == {"file": 466, "api": 41}
    for kind in ["file", "api"]:
        eligible = [
            r for r in rows if r[0] == kind and r[3] > 0 and r[1] != "msk_ch_2023"
        ]
        assert all(
            e == dis + same + ancestor and n == e + unknown
            for _, _, n, e, dis, same, ancestor, unknown in rows
        )
        print(
            kind,
            "other studies with comparisons",
            len(eligible),
            "with any separate branch",
            sum(r[4] > 0 for r in eligible),
            "largest different-branch counts",
            [(r[1], r[4], r[3]) for r in sorted(eligible, key=lambda r: -r[4])[:4]],
        )
        for n in (100, 1000):
            pool = [r for r in eligible if r[3] >= n]
            print(
                "minimum",
                n,
                "studies",
                len(pool),
                "maximum percent",
                round(max(r[4] / r[3] * 100 for r in pool), 2),
            )
    print("Index study", next(r for r in rows if r[1] == "msk_ch_2023"))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization")
    p = argparse.ArgumentParser()
    p.add_argument("--raw", type=Path, nargs="+")
    p.add_argument("--sample-file", type=Path)
    flags = p.parse_args()
    if flags.sample_file:
        print(*HEAD[2:])
        print(*Dictionary(True).result(tally(flags.sample_file)))
    else:
        f = ROOT / "contrast/studies.csv"
        rows = [
            [r["source"], r["study"], *[int(r[k]) for k in HEAD[2:]]] for r in read(f)
        ]
        report(rows)
        if flags.raw:
            assert rows == list(extract(flags.raw))
