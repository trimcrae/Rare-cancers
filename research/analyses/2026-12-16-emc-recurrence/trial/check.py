"""Rebuild the denominator bridge, full adverse-event bounds and response crosswalk."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as E
from collections import Counter
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent


def f(x):
    return " ".join(" ".join(x.itertext()).split())


def rawcheck(raw):
    from PIL import Image

    meta = json.loads((here / "sources.json").read_text())
    for k, r in meta["items"].items():
        if "sha256" in r:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k
    assert json.loads((raw / "notices").read_bytes())["message"]["total-results"] == 0
    assert json.loads((raw / "ct").read_bytes())["studies"] == []
    pm = E.parse(raw / "pm")
    assert all(z.get("RefType") == "CommentIn" for z in pm.iter("CommentsCorrections"))
    assert "76 patients were enrolled" in f(pm.getroot())
    assert (
        json.loads((raw / "cr").read_bytes())["message"]["DOI"].lower()
        == "10.1002/cam4.2991"
    )
    trees = [
        E.parse(raw / ("PMC" + i)) for i in ("7286446", "5553952", "4946242", "4828789")
    ]
    src, old, sub, path = trees
    text = f(src.getroot())
    assert "at least a 30% decrease" in text and "9 showed partial response" in text
    assert "123 (range: 34‐328) days" in text
    assert "two patients (one did not receive trabectedin" in f(old.getroot())
    assert "37 of the 39 patients" in f(old.getroot()) and "Thirty‐one patients" in f(
        old.getroot()
    )
    assert any(
        f(a).endswith("2 2 1 1 0") and "myxoid chondrosarcoma" in f(a)
        for a in path.iter("tr")
    )
    assert [
        f(a) for a in list(sub.iter("table-wrap"))[1].iter("tr") if "EMCS" in f(a)
    ] == [
        "1 EMCS 15.6 13.0 SD −1 26.4 progression",
        "2 EMCS 8.9 7.4 SD −27 10.4 progression",
    ]
    counts = []
    for i, t in enumerate(src.iter("table-wrap"), 1):
        for j, row in enumerate(t.iter("tr"), 1):
            vals = [f(x) for x in row]
            if len(vals) < 2 or not re.fullmatch(r"\d+ \(\d+\.\d\)", vals[-1]):
                continue
            v = [int(x.split()[0]) if x != "—" else None for x in vals[1:]]
            for x, num, den in zip(
                vals[1:], v, ([66, 37, 29] if i == 1 else [69, 25, 10, 69]), strict=True
            ):
                if num is not None:
                    assert (
                        abs(100 * num / den - float(x.split("(")[1][:-1])) <= 0.050001
                    )
            if i == 1:
                assert v[0] == sum(v[1:])
                if j == 17:
                    assert v == [2, 2, 0]
            if i == 2 and j > 3:
                counts.append([str(j), *map(str, v)])
            if i == 3 and j == 3:
                assert v == [50, 22, 7, 51]
            if i == 3 and j == 11:
                assert v == [10, 7, 3, 13]
    if "--create" in sys.argv:
        with (here / "events.csv").open("w") as out:
            csv.writer(out, lineterminator="\n").writerows(
                [["xml_row", "under3", "6to12", "over12", "all"], *counts]
            )
    assert list(csv.reader((here / "events.csv").open()))[1:] == counts

    def pdf(name):
        return " ".join(
            subprocess.check_output(["pdftotext", "-layout", str(raw / name), "-"])
            .decode()
            .split()
        )

    main = pdf("7286446.pdf")
    assert "Pyrexia 12 (17.4) 3 (12.0) 2 (20.0) 19 (27.5)" in main
    assert "Myalgia 11 (15.9) 3 (12.0) 2 (20.0) 17 (24.6)" in main
    st = pdf("supptab.pdf")
    assert "PR 8 (12.1) 6 (27.3) 1 ( 5.9) 1 ( 3.7)" in st
    assert "PR 6 ( 16.7) 2 ( 6.7)" in st
    # Figure 4B. JPEG coordinates from visual reading. Zero y731, -30% y806.
    im = Image.open(raw / "wfall.jpg").convert("RGB")
    assert im.size == (789, 986)
    for y in range(802, 812):
        for delta in [-1, 0, 1]:
            matches = []
            for j in range(64):
                rgb = im.getpixel((round(119 + j * (634 / 63)) + delta, y))
                if max(rgb) - min(rgb) > 85:
                    matches.append((j, "RGB"[rgb.index(max(rgb))]))
            assert "".join(v for j, v in matches) == "RBBRRRGRR", matches
            assert [j for j, v in matches] == list(range(55, 64))
    print("Verified original sources, printed arithmetic and plot positions")


def offline():
    assert (39 + 37, 39 - 2, 37 - 1, 31 - 1, 31 - 1 - 1) == (76, 37, 36, 30, 29)
    assert (39 + 30, 37 + 29) == (69, 66)
    # Central response categories from Table S2 in original column order.
    tab = [[0, 0, 0, 0], [8, 6, 1, 1], [39, 13, 13, 13], [12, 2, 2, 8], [7, 1, 1, 5]]
    assert all(r[0] == sum(r[1:]) for r in tab)
    ns = [sum(col) for col in zip(*tab)]
    assert ns == [66, 22, 17, 27]
    assert [round(v * 100 / n, 1) for v, n in zip(tab[1], ns)] == [12.1, 27.3, 5.9, 3.7]
    assert [round(100 * (p + s) / n, 1) for p, s, n in zip(tab[1], tab[2], ns)] == [
        71.2,
        86.4,
        82.4,
        51.9,
    ]
    assert 6 + 2 == tab[1][0]
    # Endo Figure 2A. Days to the first threshold crossing.
    days = [34, 56, 78, 84, 123, 162, 164, 164, 328]
    assert (median(days), min(days), max(days)) == (123, 34, 328)
    assert Counter("RBBRRRGRR") == {"R": 6, "B": 2, "G": 1}
    assert round(100 * len(days) / 66, 1) == 13.6
    assert 12 + 15 + 10 == 37 and 6 + 1 + 1 + 7 == 15 and round(700 / 15) == 47
    rows = [
        list(map(int, r)) for r in list(csv.reader((here / "events.csv").open()))[1:]
    ]
    assert len({r[0] for r in rows}) == len(rows)
    assert all(max(r[1:4]) <= r[-1] <= 69 for r in rows)
    gaps = {j: m - a - b - c for j, a, b, c, m in rows if m > a + b + c}
    assert gaps == {19: 2, 22: 1, 26: 1, 29: 1, 40: 1}
    assert [
        j for j, a, b, c, m in rows if max(a / 69, b / 25, c / 10, m / 69) < 0.15
    ] == [21, 32, 41]
    assert [
        round(100 * x / d, 1) for x, d in zip((50, 22, 7, 51), (69, 25, 10, 69))
    ] == [72.5, 88.0, 70.0, 73.9]
    print(
        len(rows),
        "safety terms,",
        len(gaps),
        "partial windows. Two stable EMC observations.",
    )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        rawcheck(Path(sys.argv[1]))
    offline()
