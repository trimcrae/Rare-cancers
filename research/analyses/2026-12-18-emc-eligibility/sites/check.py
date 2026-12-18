"""Replay published margins. Optional argument points to the saved public files."""

import csv
import hashlib
import json
import math
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from steps import verify as verify_steps

here = Path(__file__).resolve().parent
ids = (here / "plan.txt").read_text().splitlines()[1:]
manifest = json.loads((here / "sources.json").read_text())
items = manifest["items"]
assert (
    ids
    == list(manifest["identifiers"])
    == ["35875111", "34007412", "9149016", "31498474"]
)


def load(stem):
    with (here / (stem + ".csv")).open() as f:
        rows = list(csv.DictReader(f))
    assert all(None not in r and all(r.values()) for r in rows)
    return rows


checks, coverage = load("checks"), load("coverage")
assert len(checks) == 25 and len(coverage) == 21 and len(items) == 105
for j, row in enumerate([r for r in checks if r["id"] != "lung27-01"], 1):
    assert row["id"] == row["root"] == f"reg27-{j:02}"
assert Counter(r["report"] for r in checks) == dict(
    zip(["pmid:" + k for k in ids], [9, 14, 1, 1])
)
for i, k in enumerate(ids):
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + k} == (
        {"text", "results", "figures", "tables", "supplements", "linked sources"}
        if i < 2
        else {"results"}
    )


def pearson(rows):
    # Even degrees of freedom for the three histologies.
    cols = list(map(sum, zip(*rows)))
    x = 0
    for row in rows:
        for observed, col in zip(row, cols):
            expected = col * sum(row) / sum(cols)
            x += (observed - expected) ** 2 / expected
    return math.exp(-x / 2) * sum(
        (x / 2) ** i / math.factorial(i) for i in range(len(rows) - 1)
    )


partitions = [
    [[687, 196, 47], [711, 160, 82]],
    [[831, 213, 23], [567, 143, 106]],
    [[1153, 273, 100], [135, 52, 24], [110, 31, 5]],
    [[390, 49, 10], [459, 116, 21], [106, 35, 25], [112, 18, 21], [331, 138, 52]],
    [[1279, 228, 43], [68, 1, 5], [4, 115, 0], [3, 0, 74], [10, 0, 4], [34, 12, 3]],
    [[1331, 317, 118], [67, 39, 11]],
    [[658, 157, 59], [740, 119, 70]],
    [[147, 61, 18], [1251, 259, 111]],
    [[120, 83, 36], [1278, 273, 93]],
]
assert [sum(r[1] for r in p) for p in partitions] == [356] * 6 + [276, 320, 356]
assert [round(pearson(p), 6) for p in partitions] == [
    0.001314,
    0,
    0.001690,
    0,
    0,
    0.000051,
    0.009512,
    0.000118,
    0,
]
assert round(pearson([[658, 157, 59], [740, 199, 70]]), 6) == 0.597693
assert round(pearson([[147, 61, 18], [1251, 295, 111]]), 6) == 0.002163
assert 23 - 6 - 1 - 1 == 15 and 17937 - 15248 == 2130 + 559 == 2689
for k, v in items.items():
    assert v["status"] == 200 and v["bytes"] > 0 and len(v["sha256"]) == 64
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        blob = (raw / k).read_bytes()
        assert (
            len(blob) == v["bytes"] and hashlib.sha256(blob).hexdigest() == v["sha256"]
        ), k
if len(sys.argv) > 1:

    def txt(e):
        return "".join(e.itertext()).strip()

    for k, counts in [("PMC9303001", [7, 2, 23]), ("PMC8110404", [3, 3, 58])]:
        doc = ET.parse(raw / k)
        assert [len(doc.findall(".//" + t)) for t in ("fig", "table", "ref")] == counts
    cells = [
        [txt(c) for c in r]
        for r in doc.findall(".//table")[0].findall(".//tr")
        if len(r) == 5 and not txt(r[-1])
    ]
    for row, counts in zip(cells, [r for p in partitions for r in p], strict=True):
        assert all(t.startswith(str(n)) for t, n in zip(row[1:4], counts))
    medians = [
        txt(r[2])
        for r in doc.findall(".//table")[1].findall(".//tr")
        if len(r) == 5 and txt(r[2]).isdigit()
    ]
    assert list(map(int, medians)) == [
        54,
        63,
        69,
        54,
        59,
        67,
        71,
        47,
        70,
        75,
        92,
        54,
        62,
        45,
        47,
        54,
        49,
        62,
    ]
    for i in range(1, 8):
        with ZipFile(raw / f"s{i}") as z:
            root = ET.fromstring(z.read("word/document.xml"))
        rows = [[txt(c) for c in r.findall("{*}tc")] for r in root.findall(".//{*}tr")][
            1:
        ]
        (emc,) = [r for r in rows if "Extraskeletal myxoid chondrosarcoma" in r]
        if i == 1:
            assert emc[-3:] == ["9231", "459", ".4"]
        elif i == 2:
            assert emc[1:] == ["86", "78", "69", "63", "54", "45"]
        else:
            no, yes, total = map(int, emc[1:4])
            assert yes == [6, 1, 1, 23, 7][i - 3] and no + yes == total == (
                99 if i == 7 else 164
            )
            assert round(100 * yes / total, 2) == float(emc[-1].rstrip("%"))
            if i in (3, 5, 6):
                assert sum(int(r[2]) >= 10 for r in rows) == {3: 15, 5: 11, 6: 19}[i]
    for k in ["notice", "notice2"]:
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
    assert b"1975-2016 varying" in (raw / "y18").read_bytes()
    assert b"fewer than 2.5%" in (raw / "geyer").read_bytes()
    assert b"7.6%" in (raw / "31498474ep").read_bytes()
    assert b"t(9;22)" in (raw / "9149016ep").read_bytes()
verify_steps(Path(sys.argv[1]) / "pdf" if len(sys.argv) > 1 else None)
print(len(checks), len(coverage), len(items))
