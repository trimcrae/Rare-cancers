"""Reconcile the printed tables. A directory argument verifies the cached source files."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from itertools import product
from pathlib import Path
from zipfile import ZipFile

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())
assert set(sources["tit"]["results"]) == set(sources["ar3"]["results"])
assert len(set(sources["tit"]["results"]) | set(sources["ev"]["results"])) == 36
assert sources["as"]["results"] == ["38757485"]
assert 588 - 38 - 21 == 529


def read(name):
    with (here / name).open() as f:
        return list(csv.reader(f))[1:]


met = read("metastatic.csv")
assert len(met) == 14 and sum(int(n) for d, n in met) == 80
assert all("chondrosarcoma" not in d.lower() for d, n in met)
nodes = read("nodes.csv")


def counts(rows):
    return tuple(sum(int(v) for v in col) for col in list(zip(*rows))[1:])


assert len(nodes) == 27 and counts(nodes) == (152, 1937)
assert counts([row for row in nodes if "9231/" in row[0]]) == (1, 5)
assert counts(
    [row for row in nodes if any(c in row[0] for c in ("9240/", "8921/"))]
) == (3, 44)
assert counts([row for row in nodes if "8982/" in row[0]]) == (0, 7)
# The first of seven diagnoses represents the chordoid label, with cases
# numbered within the eight-person category. Assign one person to arm D.
solutions = set()
for sizes in product([1, 2], repeat=7):
    if sum(sizes) != 8:
        continue
    for d in range(8):
        solutions.add((sizes[0], int(d < sizes[0])))
assert solutions == {(1, 0), (1, 1), (2, 0), (2, 1)}
print("Possible (chordoid, arm D)", sorted(solutions))
print("80 classified metastatic entries, 152/1937 N1, 3/44 in two disputed categories.")
if len(sys.argv) == 1:
    raise SystemExit
root = Path(sys.argv[1])
for k, v in sources.items():
    if "sha256" in v:
        assert hashlib.sha256((root / k).read_bytes()).hexdigest() == v["sha256"], k


def txt(elem):
    return " ".join(" ".join(elem.itertext()).split())


def tab(n, i):
    return ET.parse(root / ("PMC" + n)).findall(".//table-wrap")[i - 1]


def rows(t):
    return [[txt(c) for c in r] for r in t.findall(".//tr")]


reg = json.loads((root / "reg").read_text())["studies"][0]
assert (
    'Extraskeletal myxoid chondrosarcoma ("chordoid type")'
    in reg["protocolSection"]["eligibilityModule"]["eligibilityCriteria"]
)
assert "chondrosarcoma" not in str(reg["resultsSection"]).lower()
for i, vals in [(1, [8, 1, 7]), (2, [7, 1])]:
    t = tab("11534274", i)
    assert "extra-skeletal chondrosarcoma “chordoid type”" in txt(t)
    assert "Two or fewer patients with each" in txt(t)
    other = next(r for r in rows(t) if r[0].startswith("Other specific entity"))
    assert [int(c.split()[0]) for c in other[1:] if c] == vals
mr = rows(tab("13754409", 1))
assert [
    [d, n.split()[0]]
    for d, n in mr[
        mr.index(["Histology", ""]) + 1 : mr.index(["Primary tumor site", ""])
    ]
] == met
norm = []
for r in rows(tab("12355411", 2)):
    if r[0] == "Histologic grade":
        break
    if "/" in r[1]:
        norm.append([r[0], *r[1].split()[0].split("/")])
assert nodes == norm
for r in rows(tab("12355411", 1)):
    if r[0] == "ARST0332":
        assert [int(c.split()[0]) for c in r[1:]] == [398, 59, 457]
        break
else:
    raise AssertionError("missing study")
assert (
    "Thirteen of the 20 patients with LN metastases had histologic confirmation"
    in txt(ET.parse(root / "PMC9940640").getroot())
)
with ZipFile(root / "archive-xlsx") as z:
    cells = [txt(si) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    assert (
        ET.fromstring(z.read("xl/workbook.xml")).findall(".//{*}sheet")[1].get("name")
        == "Forthcoming Data"
    )
    study = ET.fromstring(z.read("xl/worksheets/sheet2.xml")).find('.//{*}row[@r="55"]')
    assert cells[int(study[1].find("{*}v").text)] == "ARST0332"
print("Cached files, source tables, registry and NCI workbook checked.")
