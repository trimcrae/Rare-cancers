"""Check all retrieved PMC IDs and selected fields of the 20-person supplement."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

root = Path(__file__).resolve().parent


def read(k):
    with (root / k).open() as f:
        return list(csv.reader(f))[1:]


rows = read("rows.csv")
screen = read("screen.csv")
sources = json.loads((root / "sources.json").read_text())
assert len(screen) == len({r[0] for r in screen}) == 21
assert [sum(int(r[j]) for r in screen) for j in [1, 2, 3]] == [10, 10, 17]
assert sum(r[1:4] == ["0"] * 3 for r in screen) == 4
assert [
    r[0] for r in screen if not (r[0] in sources and sources[r[0]].get("bytes"))
] == ["PMC5427020", "PMC6656433"]
assert len(rows) == 20


def tally(condition):
    group = [r for r in rows if condition(r)]
    return sum(bool(r[6]) for r in group), len(group)


assert tally(lambda r: r[1] == "UPS") == (3, 9)
assert tally(lambda r: r[2] in ["RFA", "VATS"]) == (3, 6)
assert tally(lambda r: r[2] == "No") == (2, 13)
assert tally(lambda r: r[4] == "PR") == (4, 8)
assert tally(lambda r: r[4] != "PR") == (1, 12)
assert [r for r in rows if r[1] == "exCS"] == [
    ["8*3", "exCS", "No", "23 (18/5)", "SD", "+, 8m", "9m (moderate)", "9"]
]
assert (max(0, 12 + 4 - 13), min(12, 4)) == (3, 4)
print(
    "21 hits, four absent from the other searches. One unresolved exCS course. Bishop intersection 3–4."
)
if len(sys.argv) == 1:
    raise SystemExit
raw = Path(sys.argv[1])
for k, v in sources.items():
    if v.get("bytes"):
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
sets = [
    set(json.loads((raw / f"test{i}").read_text())["esearchresult"]["idlist"])
    for i in range(4)
]
assert [len(s) for s in sets] == [171, 213, 359, 21]
assert {r[0][3:] for r in screen} == sets[3]
for r in screen:
    assert r[1:4] == [str(int(r[0][3:] in s)) for s in sets[:3]]


def txt(e):
    return " ".join("".join(e.itertext()).split())


with ZipFile(raw / "s1") as z:
    doc = ET.fromstring(z.read("word/document.xml"))
    assert [
        [txt(tr.findall("./{*}tc")[i]) for i in [0, 2, 4, 6, 7, 8, 10, 13]]
        for tr in doc.findall(".//{*}tr")[1:]
    ] == rows
assert "Six months after treatment" in txt(doc) and "One week after cessation" in txt(
    doc
)
a = ET.parse(raw / "PMC8284672")
assert "1 week (No. 8)" in txt(a.getroot())
assert "UPS2/8" in txt(a.find(".//table-wrap"))
b = txt(ET.parse(raw / "PMC7771031").getroot())
assert "pazopanib n=4" in b and "lung (n=12, 92%)" in b
print(
    "Hashes, query IDs, supplement transcription and selected source passages verified."
)
