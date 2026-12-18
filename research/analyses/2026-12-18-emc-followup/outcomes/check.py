"""Published case rows and sensitivity analyses. No inference of actual hidden cells."""

import csv
import hashlib
import json
import sys
from collections import Counter
from itertools import product
from math import comb, prod
from pathlib import Path
from statistics import mean, stdev

base = Path(__file__).parent
# El Kandoussi Table 1, subject order, follow-up in months
age = [
    70,
    56,
    69,
    65,
    77,
    65,
    44,
    65,
    61,
    30,
    61,
    45,
    60,
    24,
    62,
    63,
    41,
    66,
    67,
    43,
    71,
    66,
    13,
    29,
    27,
    51,
    52,
    47,
    41,
    51,
]
female = {4, 5, 8, 9, 11, 13, 15, 18, 22, 23, 26}
fu = [
    12,
    59,
    146,
    None,
    36,
    14,
    81,
    56,
    69,
    158,
    None,
    50,
    27,
    16,
    12,
    147,
    226,
    51,
    50,
    30,
    61,
    222,
    129,
    111,
    135,
    355,
    212,
    193,
    209,
    272,
]
mets = {1, 2, 3, 5, 10, 12, 14, 15, 16, 22, 26, 27, 29, 30}
thigh = {1, 3, 7, 8, 9, 12, 15, 16, 17, 18, 20, 21, 22, 25, 26, 29, 30}
leg = thigh | {10, 11, 14}
size = [
    14.3,
    7.6,
    6.6,
    7.3,
    3.1,
    5.6,
    10.2,
    6.4,
    13.9,
    8.6,
    6,
    7.6,
    3,
    None,
    25.1,
    None,
    7.8,
] + [None] * 13
ewsr1 = {1, 5, 7, 9, 11, 12, 13, 16, 19, 21, 24, 25}
years = [v / 12 for v in fu if v]
lower = [size[i - 1] for i in leg if size[i - 1]]
assert len(female) == 11 and 15 in female and age[14] == 62 and size[14] == 25.1
assert len(leg) == 20 and len(mets) == 14 and len(years) == 28 and not mets & {4, 11}
assert len(ewsr1) == 12 and len(lower) == 10 and sum(bool(s) for s in size) == 15
for vals in [age, years, lower]:
    print(len(vals), min(vals), max(vals), mean(vals), stdev(vals))
assert [round(mean(v), 1) for v in [age, years]] == [52.7, 9.3]
assert [round(stdev(v), 1) for v in [age, years, lower]] == [16.2, 7.6, 5.9]
assert (
    sum([7, 2, 0, 1]) == 10
    and {10, 15} <= leg
    and sum([7, 0, 1, 0, 1, 5, 1, 0, 1, 0]) == 16
)
# Ashburner Table 2
nodes = {1, 2, 3, 4}
lung = {5, 6, 7}
later = {3: 14, 4: 23, 8: 128, 9: 14, 10: 61}
assert len(nodes | lung | later.keys()) == 10 and later.keys() - nodes - lung == {
    8,
    9,
    10,
}
assert sorted(later[i] for i in later.keys() - nodes - lung) == [14, 61, 128]


def matches(groups, total, target):
    def weight(x):
        return prod(comb(n, m) for n, m in zip(groups, x))

    a = {
        x: weight(x)
        for x in product(*(range(min(n, total) + 1) for n in groups))
        if sum(x) == total
    }
    assert sum(a.values()) == comb(sum(groups), total)
    return {
        x
        for x, w in a.items()
        if round(sum(v for v in a.values() if v <= w) / sum(a.values()), 3) == target
    }


def hits(groups):
    return set().union(*(matches(groups, n, 0.035) for n in range(1, 11)))


assert hits([6, 18, 10]) == {(3, 6, 0)}
assert not any(hits(g) for g in [[6, 28], [5, 28], [6, 27]])
assert not matches([39, 5], 10, 0.558) and not matches([38, 5], 10, 0.558)
assert matches([39, 4], 10, 0.558) == {(10, 0)} and matches([40, 3], 10, 0.558) == {
    (9, 1)
}
solutions = set()
for g in [[5, 18, 10], [6, 17, 10], [6, 18, 9]]:
    solutions.update(x for x in hits(g) if x[1] and x[2])
assert solutions == {(1, 1, 4), (0, 9, 1)}


# Shao, common denominator hypothesis, nearest whole percent
def markers(n):
    return [
        [i for i in range(n + 1) if (200 * i + n) // (2 * n) == k]
        for k in (36, 29, 11, 7)
    ]


assert [n for n in range(1, 41) if all(markers(n))] == [28]
assert markers(28) == [[10], [8], [3], [2]]
assert not any(
    round(100 * i / n, 1) == 41.6 for n in range(1, 61) for i in range(n + 1)
)
assert round((34 * 86 + 10 * 58) / 44, 2) == 79.64
checks = list(csv.DictReader((base / "checks.csv").open()))
areas = list(csv.DictReader((base / "coverage.csv").open()))
assert len({c["id"] for c in checks}) == len(checks) and all(c["root"] for c in checks)
assert len({c["report"] for c in checks}) == 5
for r in {c["report"] for c in checks}:
    assert len({a["area"] for a in areas if a["record"] == r}) == 6
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, d in json.loads((base / "sources.json").read_text())["items"].items():
        b = (raw / k).read_bytes()
        assert len(b) == d["bytes"] and hashlib.sha256(b).hexdigest() == d["sha256"], k
        if k.endswith("med"):
            m = json.loads(b)["resultList"]["result"][0]
            assert m["doi"].lower() == d["doi"] and m["id"] == d["pmid"]
    from bs4 import BeautifulSoup

    rows = [
        [c.text.strip() for c in t.select("td")]
        for t in BeautifulSoup(
            (raw / "240sitetables1").read_bytes(), "html.parser"
        ).select("tbody tr")
    ]
    assert len(rows) == 30
    for i, r in enumerate(rows, 1):
        assert r[:3] == [str(i), str(age[i - 1]), "F" if i in female else "M"]
        assert (r[3] in ["Foot", "Tibia", "Thigh", "Calf"]) == (i in leg)
        assert r[4].startswith("EWSR1") == (i in ewsr1)
        assert (None if r[5] == "NA" else float(r[5])) == size[i - 1]
        assert (r[6] == "Yes") == (i in mets) and (
            int(r[7]) if r[7].isdigit() else None
        ) == fu[i - 1]

    def parsed(key):
        return BeautifulSoup((raw / key).read_bytes(), "html.parser")

    t2 = [
        [cell.text.strip() for cell in tr.select("td,th")]
        for tr in parsed("240sitetables2").select("tr")
    ]
    assert ["Local invasion", "7", "2", "NA2", "0", "1"] in t2
    assert ["Necrosis", "1", "1", "0", "0", "NA2"] in t2
    assert "11 out of 16" in parsed("240site").main.text
    for n, case in [(1, 10), (2, 15)]:
        cap = " ".join(parsed("240sitefigures" + str(n)).main.stripped_strings)
        assert "Case " + str(case) in cap and "centrally necrotic" in cap
    assert "62-year-old man" in cap
    for name, term in [("243sitefigures6", "sparse"), ("243prior8", "mixed")]:
        caption = parsed(name).main.text
        assert term in caption and "nodal metasta" in caption
    assert (
        "a study of head and neck cases reported a ratio of 1.7:1"
        in parsed("review").text
    )
print(len(checks), Counter(c["status"] for c in checks))
