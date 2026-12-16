"""Check denominator feasibility and a counterexample. No individual-level data."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
RATES = [400, 220, 61, 51, 32, 24, 18, 12]
NAMES = ["FLI1", "WT1", "ATF1", "ERG", "CREB3L1", "NR4A3", "CREB1", "DDIT3"]
COUNTS = [198, 33, 14, 205]


def possible(n, p, mode="nearest"):
    # p is in tenths of a percentage point. Test both adjacent integer counts.
    i = p * n // 1000
    ok = []
    for k in [i, i + 1]:
        diff = 1000 * k - p * n
        if mode == "floor":
            match = 0 <= diff < n
        elif mode == "ties":
            match = -n <= 2 * diff <= n
        else:
            match = -n <= 2 * diff < n
        if match and 0 <= k <= n:
            ok.append(k)
    return ok


def feasible(mode):
    return {
        n: [possible(n, p, mode)[0] for p in RATES]
        for n in range(1, 701)
        if all(possible(n, p, mode) for p in RATES)
    }


def arithmetic():
    assert sum(COUNTS) == 450
    assert [possible(450, p) for p in RATES] == [
        [180],
        [99],
        [],
        [23],
        [],
        [11],
        [8],
        [],
    ]
    assert not possible(198, 509) and not possible(14, 625)
    assert [n for n in range(1, 15) if possible(n, 625)] == [8]
    assert (
        198 not in possible(1225, 161)
        and 198 in possible(1225, 162)
        and 198 in possible(1225, 161, "floor")
    )
    solution = feasible("nearest")
    assert solution == {
        495: [198, 109, 30, 25, 16, 12, 9, 6],
        505: [202, 111, 31, 26, 16, 12, 9, 6],
    }
    assert min(feasible("ties")) == 495 and min(feasible("floor")) == 485
    # Existence only. Columns follow NAMES plus a remainder, rows follow COUNTS.
    example = [
        [0, 109, 30, 0, 16, 2, 9, 6, 42],
        [0, 0, 0, 0, 0, 0, 0, 0, 33],
        [0, 0, 0, 0, 0, 10, 0, 0, 6],
        [198, 0, 0, 25, 0, 0, 0, 0, 9],
    ]
    sizes = list(map(sum, example))
    assert sizes == [214, 33, 16, 232] and all(m >= c for m, c in zip(sizes, COUNTS))
    assert list(map(sum, zip(*example))) == solution[495] + [90]
    assert possible(sizes[0], 509) == [example[0][1]] and possible(sizes[2], 625) == [
        example[2][5]
    ]
    print("Feasible common totals up to 700", solution)


def txt(e):
    return " ".join("".join(e.itertext()).split())


def verify(raw):
    import openpyxl

    for k, v in json.loads((HERE / "sources.json").read_text())["items"].items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"]
    a = ET.parse(raw / "PMC11874058")
    body = [txt(j) for j in a.findall(".//body//p")]
    assert any("version 12.0" in t for t in body) and any(
        "Conventional chordoma was combined with chordoma" in t for t in body
    )
    assert "v12.0-Public" in txt(ET.parse(raw / "PMC9890057").find(".//body"))
    p = next(t for t in body if "62.5%" in t and "50.9%" in t)
    assert all(f"{n}/{d}" in p for n, d in zip(COUNTS, [1225, 3979, 182, 917]))
    assert "16.1% (198/1225)" in p and "WT1 (50.9%" in p and "NR4A3 (62.5%" in p
    assert all(f"{name} ({rate / 10:.1f}%)" in p for name, rate in zip(NAMES, RATES))
    with ZipFile(raw / "Table_1.docx") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
    tbl = doc.findall(".//{*}tbl")[2]
    rows = [[txt(c) for c in r.findall("{*}tc")] for r in tbl.findall("{*}tr")]
    assert rows[0][1] == "Number of samples"
    with (
        (raw / "gs1").open("rb") as f,
        (raw / "gs2").open("rb") as g,
        (raw / "gs3").open("rb") as h,
    ):
        c, d, s = [openpyxl.load_workbook(x, data_only=True).active for x in (f, g, h)]
    assert rows[9] == [c["C7"].value, "16"] and rows[11] == [c["D10"].value, "13"]
    assert rows[4] == ["Chordoma, NOS", "88"] and rows[12] == [
        "Conventional Type Chordoma",
        "10",
    ]
    assert s["A44"].value == "Conventional Chordoma" and s["B44"].value == 88 + 10
    for i, j, m, n in [(6, 45, 23, 22), (10, 46, 15, 15), (9, 47, 16, 14)]:
        assert rows[i] == [s[f"A{j}"].value, str(m)] and s[f"B{j}"].value == n
    assert (
        d["L8"].value == s["D47"].value == s["Z47"].value == 1
        and s["X47"].value == "NTRK3 fusion"
    )


if __name__ == "__main__":
    arithmetic()
    assert len(list(csv.DictReader((HERE / "checks.csv").open()))) == 5
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
