"""Count events at the patient level and test coarse month labels."""

import csv
import hashlib
import json
import re
import sys
from itertools import combinations
from math import erfc, sqrt
from pathlib import Path
from statistics import median, pstdev
from zipfile import ZipFile

base = Path(__file__).resolve().parent
with (base / "counts.csv").open() as f:
    rows = list(csv.reader(f))[1:]
with (base.parent / "jp/events.csv").open() as f:
    events = {int(x["s1_row"]): x for x in csv.DictReader(f)}
assert [int(r[0]) for r in rows] == list(range(1, 21))
assert sum(int(r[4]) for r in rows) == 13
cols = [[int(r[i]) for r in rows] for i in (1, 2, 3)]
assert all(t == s + c for t, s, c in zip(*cols, strict=True))
assert [sum(c) for c in cols] == [285, 171, 114]
assert [round(pstdev(c), 1) for c in cols] == [12.9, 9.3, 4.5]
assert [sum(y > 0 for y in c) for c in cols] == [20, 18, 19]
assert {int(r[0]) for r in rows if r[7]} == set(events) == {1, 2, 3, 4, 8}
assert {int(r[0]) for r in rows if r[5] == "Yes"} == {2, 3, 4}
a, b = [
    [len(x["s1_ptx"].split()) for x in events.values() if x["site"] == site]
    for site in ("subpleural", "central")
]
assert sorted(a) == [1, 5, 6] and sorted(b) == [1, 2]
p = erfc(sqrt(285 * (sum(a) * 114 - sum(b) * 171) ** 2 / (2 * 171 * 114 * 15 * 270)))
assert round(p, 3) == 0.104
for month in (28, 29, 30, 365.25 / 12, 31):
    for late in (8, 9):
        y = [
            (
                late if i == 8 else int(t[:-1]) * (7 / month if t.endswith("w") else 1),
                x["site"],
            )
            for i, x in events.items()
            for t in x["s1_ptx"].split()[:1]
        ]
        assert median(t for t, _ in y) == 3
        rank = sum(j for j, (_, g) in enumerate(sorted(y), 1) if g == "subpleural")
        assert (
            rank == 7
            and sum(
                abs(sum(v) - 9) >= abs(rank - 9) for v in combinations(range(1, 6), 3)
            )
            == 4
        )

    # An elapsed month is modelled as a constant, with half-up rounding.
    def possible(label, gap, stop_gap=None, month=month):
        for rupture in range(11 * 31):
            if (
                int(rupture / month + 0.5) != 9
                or int((rupture - gap) / month + 0.5) != label
            ):
                continue
            if stop_gap is None or int((rupture - stop_gap) / month + 0.5) == 9:
                return True
        return False

    assert possible(8, 7) and not possible(8, 7, 7)
    assert possible(8, 9, 4) and not any(possible(6, g) for g in range(4, 11))
assert [int(d / (365.25 / 12) + 0.5) for d in (255, 260, 264)] == [8, 9, 9]
print(
    "Nagoya: 285 lesions, 15 events among 5, unclustered P",
    round(p, 6),
    "first ranks 1,2,4; date checks passed",
)

if len(sys.argv) > 1:
    from lxml import etree, html

    folder = Path(sys.argv[1])
    for k, meta in json.loads((base / "sources.json").read_text()).items():
        assert hashlib.sha256((folder / k).read_bytes()).hexdigest() == meta["sha256"]

    def txt(e):
        return " ".join("".join(e.itertext()).split())

    with ZipFile(folder / "s1") as z:
        root = etree.fromstring(z.read("word/document.xml"))
    tab = root.xpath('//*[local-name()="tr"]')[1:]
    for row, tr in zip(rows, tab, strict=True):
        c = [txt(x) for x in tr.xpath('./*[local-name()="tc"]')]
        assert row[:7] == [
            c[0].split("*")[0],
            *re.findall(r"\d+", c[6]),
            str(int(c[3] != "No")),
            c[12],
            c[13],
        ]
    assert "second pneumothorax occurred in the same cavity" in txt(root)
    assert "One week after cessation" in txt(root)
    paper = txt(etree.parse(str(folder / "PMC8284672")).getroot())
    for phrase in [
        "2 weeks, 3 weeks, and 8 months",
        "12/171",
        "3/114",
        "12 patients with extra-pulmonary metastases",
        "p = 0.104",
    ]:
        assert phrase in paper
    peer = txt(html.parse(str(folder / "review")).getroot())
    for i, phrase in {
        1: "19 months",
        2: "3 months",
        3: "1 weeks",
        4: "the same day",
        8: "1 week",
    }.items():
        assert f"{phrase} (No. {i})" in peer
        assert rows[i - 1][7] == (
            "0d" if i == 4 else phrase.split()[0] + phrase.split()[1][0]
        )
    print("Journal XML, S1 and public review match")
