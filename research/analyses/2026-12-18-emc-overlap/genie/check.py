"""Offline. Optional raw replay requires openpyxl and PyMuPDF."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
data = json.loads((base / "sources.json").read_text())
items = data["items"]
ids = ["36741731", "40939238"]
assert set(data["identifiers"]) == set(ids)
assert (base / "plan.txt").read_text().splitlines()[-2:] == ids


def load(name, header, n):
    with (base / name).open() as f:
        csvfile = csv.DictReader(f)
        assert csvfile.fieldnames == header.split()
        rows = list(csvfile)
    assert len(rows) == n and all(None not in r and all(r.values()) for r in rows)
    return rows


checks = load(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
    25,
)
coverage = load("coverage.csv", "record area locator assessment outcome", 15)
for n, row in enumerate(checks, 1):
    assert row["id"] == f"geno28-{n:02}"
    assert row["root"] == {
        2: "phase-genie",
        8: "phase-gist",
        11: "phase-unit",
        16: "specimens18-panels",
        20: "specimens18-baseline",
        21: "specimens18-melanoma",
        24: "specimens18-treated",
        25: "specimens18-duration",
    }.get(n, row["id"])
    if n == 2:
        assert row["stream"] == "mixed_context"
    assert row["report"] == "pmid:" + ids[int(n > 11)]
for pmid in ids:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + pmid} == {
        "text",
        "results",
        "tables",
        "figures",
        "supplements",
        "linked sources",
    }
for k, v in items.items():
    assert v["url"].startswith("https://") and v["status"] == 200
    assert len(v["sha256"]) == 64 and v["bytes"] > 0
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        b = (raw / k).read_bytes()
        assert len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"], k
assert 3974 + 1285 + 978 + 626 + 99 - 7 == 6955
assert 4232 + 1447 + 1088 + 645 + 100 == 7512
bone = [363, 292, 150, 88, 46, 23, 20, 19, 16, 15, 13, 10, 9, 6, 5, 4, 3, 2, 2, 2, 1, 1]
assert sum(bone) == 1090
parts = bone[:11] + [sum(bone[11:])]
rounded = [100 * x // 1090 for x in parts]
for j in sorted(range(12), key=lambda j: -(100 * parts[j] % 1090))[
    : 100 - sum(rounded)
]:
    rounded[j] += 1
assert rounded == [33, 27, 14, 8, 4, 2, 2, 2, 2, 1, 1, 4]
assert sum([15, 4, 3, 3, 2, 2, 2, 1, 1, 1]) == 34
assert 28 + 1 + 4 + 4 == 25 + 8 + 4 == 37
assert 102 + 15 + 14 + 17 == 148 and round(1500 / 1285, 1) == 1.2
total = sum([70, 3, 11, 16, 2, 55, 2, 5, 8, 20, 5])
assert total == 197 and total < 202
assert 31 + 5 - 2 == 34 and 26 + 9 - 3 == 32
assert not any(round(100 * i / 694, 1) == 4.4 for i in range(695))
assert 363 + 167 + 24 + 136 + 4 == 694
assert [i for i in range(8) if abs(i / 7 - 0.57) < 0.02] == [4]
if len(sys.argv) > 1:
    import xml.etree.ElementTree as xml
    from zipfile import ZipFile

    import fitz
    import openpyxl

    def doc(name):
        with ZipFile(raw / name) as z:
            root = xml.fromstring(z.read("word/document.xml"))
        return [
            [
                ["".join(c.itertext()) for c in r.findall("{*}tc")]
                for r in t.findall("{*}tr")
            ]
            for t in root.findall(".//{*}tbl")
        ]

    a, b, c = doc("Table_1.docx")
    assert sum("both" in r[2] for r in a) == 7
    assert sum(int(r[-1]) for r in b[1:]) == 4232
    assert [int(r[-1]) for r in c[1:]] == bone
    assert c[9][0].lower() == "extraskeletal myxoid chondrosarcoma"
    with (raw / "gs3").open("rb") as f:
        row = openpyxl.load_workbook(f, data_only=True).active[47]
        assert [row[j].value for j in [1, 23, 24, 25]] == [14, "NTRK3 fusion", 1, 1]
    s = [r for t in doc("7_mmc5.docx") for r in t if r[0].isdigit()]
    assert len(s) == 102 and sum(int(r[-1].split()[0]) for r in s) == 694
    emc = "Extraskeletal myxoid chondrosarcoma"
    assert s[23][1] == emc and s[23][-1].startswith("7 ")
    _, changes, therapy = [
        [["".join(c.itertext()) for c in r] for r in t.iter("tr")]
        for t in xml.parse(raw / "PMC12529307").iter("table")
    ]
    counts = [Counter(), Counter()]
    for r in changes[2:]:
        for j in range(2):
            counts[j][r[j]] += int(r[2].split()[0])
    assert sum(counts[0].values()) == 62
    for name, pair in [
        (emc, [0, 2]),
        ("Myxofibrosarcoma", [5, 2]),
        ("Undifferentiated spindle cell sarcoma", [9, 3]),
    ]:
        assert [c[name] for c in counts] == pair
    times = [float(r[-1]) for r in therapy[1:]]
    assert sorted(t for t in times if t >= 6) == [6, 6, 12, 19, 20]
    with fitz.open(raw / "7_mmc3.pdf") as pdf:
        page = pdf[0]
        pix = page.get_pixmap(matrix=fitz.Matrix(1100 / 720, 1100 / 720))
        rgb = pix.pixel(323, 221)

        def distance(y):
            return sum(abs(a - b) for a, b in zip(rgb, pix.pixel(1016, y)))

        y = min(range(292, 418), key=distance)
        assert distance(y) < 7 and abs(0.5 + (354 - y) * 0.25 / 36.4 - 4 / 7) < 0.02
print(len(checks), len(coverage), len(items))
