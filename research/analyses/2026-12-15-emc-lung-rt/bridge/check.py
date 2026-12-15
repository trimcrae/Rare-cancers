"""Link published margins conditionally. No reconstruction of individual outcomes."""

import csv
import hashlib
import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Assertions required")


def read(path):
    with path.open() as f:
        return list(csv.reader(f))[1:]


def source_rows(raw):
    import openpyxl

    parent = here.parent / "realrt"
    receipt = parent / "sources.json"
    if not receipt.is_file():
        receipt = here.parent.parent / "realrt" / "out" / "sources.json"
    meta = json.loads(receipt.read_text())

    def file(n):
        k = next(k for k in meta if k.startswith(f"sj-xlsx-{n}-"))
        p = raw / k
        assert hashlib.sha256(p.read_bytes()).hexdigest() == meta[k]["sha256"]
        return openpyxl.load_workbook(p)

    s5 = list(file(13).active.values)
    assert list(s5[1][3:6]) == [
        "Oligoprogression (n=84)",
        "Oligometastases (n=127)",
        "Localized disease (n=22)",
    ]
    groups = {r[1]: [int(t.split()[0]) for t in r[3:6]] for r in s5[4:13]}
    s1 = file(9)
    assert s1.sheetnames == [
        "Chemotherapy during SRT",
        "Chemotherapy 3m pre-SRT",
        "Chemohterapy 3m post-SRT",
    ]
    drugs = []
    for tab in s1:
        counts = Counter()
        for r in list(tab.values)[2:]:
            if not r[0]:
                continue
            assert r[0] in groups and r[0] not in counts
            nonempty = [x for x in r[1:] if x not in (None, "")]
            assert all(isinstance(x, int) and x >= 0 for x in nonempty)
            counts[r[0]] = sum(nonempty)
        drugs.append(counts)
    s3 = list(file(11).active.values)
    assert s3[1][-1] == "Peri-SRT chemotherapy"
    indications = {
        "oligoprogression": 0,
        "oligometastases": 1,
        "postoperative (R2 surgery)": 2,
        "unresectable primary": 2,
        "local recurrence": 2,
    }
    failures = Counter()
    for r in s3[2:21]:
        label = r[1] if r[1] in groups else "Other"
        assert r[-1] in {"yes", "no"}
        failures[label, indications[r[2]], r[-1]] += 1
    return [
        [
            g,
            *map(str, row),
            *[str(t[g]) for t in drugs],
            *[str(failures[g, i, v]) for i in range(3) for v in ["yes", "no"]],
        ]
        for g, row in groups.items()
    ]


def get_range(size, n):
    return max(0, n - (sum(size) - size[0])), min(n, size[0])


def options(sizes, count, yes, no):
    # Independent enumeration. Fixed yes/no observations are lower bounds
    # on treated and untreated entries respectively within each column.
    vals = []
    for d, e in product(range(sizes[0] + 1), range(sizes[1] + 1)):
        triple = (d, e, count - d - e)
        if all(yes[j] <= triple[j] <= sizes[j] - no[j] for j in range(3)):
            vals.append(triple)
    return vals


def bounds(rows, window=3, use_s3=False, swap=False, group=True):
    assert not use_s3 or window == 3
    lower, upper = [0] * 3, [0] * 3
    for v in rows if group else [[sum(col) for col in zip(*rows, strict=True)]]:
        sizes = v[:3]
        treated = sum(v[3 : 3 + window])
        yes, no = v[6::2], v[7::2]
        if not use_s3:
            yes, no = [0] * 3, [0] * 3
        if swap:
            for vector in [yes, no]:
                vector[0], vector[1] = vector[1], vector[0]
        feasible = options(sizes, treated, yes, no)
        if not feasible:
            return None
        for j, values in enumerate(zip(*feasible, strict=True)):
            a, b = min(values), max(values)
            if not use_s3:
                assert (a, b) == get_range(sizes[j:] + sizes[:j], treated)
            lower[j] += a
            upper[j] += b
    return list(zip(lower, upper, strict=True))


if __name__ == "__main__":
    packet = read(here / "diagnoses.csv")
    if len(sys.argv) > 1:
        assert packet == source_rows(Path(sys.argv[1]))
    rows = [list(map(int, r[1:])) for r in packet]
    assert [sum(v) for v in zip(*rows, strict=True)] == [
        84,
        127,
        22,
        113,
        5,
        15,
        5,
        0,
        4,
        4,
        1,
        5,
    ]
    assert [sum(r[3:6]) for r in rows] == [10, 27, 10, 5, 2, 2, 4, 6, 67]
    # Independent checks of the numbers left unmatched in each metastatic column.
    assert [max(0, r[0] - sum(r[3:6])) for r in rows] == [0, 0, 0, 0, 0, 1, 0, 0, 0]
    assert [max(0, r[1] - sum(r[3:6])) for r in rows] == [2, 0, 0, 0, 6, 7, 11, 5, 0]
    assert bounds(rows, use_s3=True) == [(29, 83), (34, 94), (2, 17)]
    assert bounds(rows, use_s3=True, swap=True) == [(28, 79), (38, 96), (2, 17)]
    assert bounds(rows) == [(26, 83), (32, 96), (1, 21)]
    assert bounds(rows, 2) == [(23, 82), (23, 90), (1, 18)]
    assert bounds(rows, 1) == [(21, 82), (20, 87), (1, 18)]
    assert bounds(rows, group=False) == [(0, 84), (27, 127), (0, 22)]
    print(
        "S1 and S5 permit 26–83 of 84 and 32–96 of 127 matched procedures under common diagnostic categories."
    )
    print(
        "Adding S3 indicators:",
        bounds(rows, use_s3=True),
        bounds(rows, use_s3=True, swap=True),
    )
