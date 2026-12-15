"""Compare nonretroactive site checks for 9231/3 with available fields."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile


def cpcread(sheet):
    with ZipFile(sheet) as z:
        keys = re.findall(rb"<t>([^<]*)</t>", z.read("xl/sharedStrings.xml"))
        xml = z.read("xl/worksheets/sheet1.xml")
        out = {}
        for m in re.finditer(rb'<c r="D(\d+)"[^>]*><v>9231</v>', xml):
            row = xml[
                xml.rfind(b"<row ", 0, m.start()) : xml.find(b"</row>", m.start())
            ]
            vals = [
                (keys[int(v)] if b't="s"' in t else v).decode()
                for t, v in re.findall(rb"<c ([^>]+)><v>(\d+)</v>", row)
            ]
            out[vals[0]] = vals
        return out


base = Path(__file__).parent.resolve()
with (base / "pathchart.csv").open() as f:
    rows = list(csv.reader(f))[1:]
valid = [r[0] for r in rows if r[3:] == ["1"] * 4]
assert valid == ["C49" + n for n in "012345689"]
assert [r[0] for r in rows if r[3] == "9" and r[4:] == ["1"] * 3] == ["C480", "C488"]
assert not any(r[0].startswith(("C40", "C41")) for r in rows)
assert all(r[1:3] == ["9231", "3"] for r in rows)
assert len(set(range(2010, 2019)) & set(range(2010, 2016))) == 6
print("9231/3: 9 consistently valid C49 sites, 2 C48 additions, C40/C41 unlisted")
if len(sys.argv) == 1:
    sys.exit()
import xlrd
from lxml import etree, html

raw = Path(sys.argv[1])
for k, info in json.loads((base / "sources.json").read_text()).items():
    if "sha256" in info:
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == info["sha256"]


def txt(e):
    return " ".join("".join(e.itertext()).split())


def doc(key):
    return etree.fromstring(ZipFile(raw / key).read("word/document.xml"))


def pdf(key):
    return " ".join(
        subprocess.check_output(
            ["pdftotext", "-layout", str(raw / key), "-"], text=True
        ).split()
    )


assert [v[2:] for v in cpcread(raw / "cpc2024").values()] == rows
notes = txt(doc("notes"))
for s in [
    "validity status of 1 for valid",
    "validity status of 2 for unlikely",
    "not applied retroactively",
]:
    assert s in notes
sheet = xlrd.open_workbook(str(raw / "icdo32")).sheet_by_index(0)
assert [
    sheet.row_values(i)[:3]
    for i in range(sheet.nrows)
    if sheet.cell_value(i, 0) == "9231/3"
] == [["9231/3", "Preferred", "Myxoid chondrosarcoma"]]
paper = txt(etree.parse(str(raw / "PMC9303001")).getroot())
for s in [
    "C40.0 to C42.1",
    "≤50 years old",
    ">50 years old",
    "2000 and 2018",
    "AJCC 7th",
]:
    assert s in paper
assert any(
    "Extraskeletal myxoid chondrosarcoma9231" in txt(r)
    for r in doc("s1").xpath('//*[local-name()="tr"]')
)
d = pdf("detail")
for s in [
    "#2851 (2010-2015) and #1112 (2016+)",
    "#2854 (2010-2015) and #1116 (2016+)",
    "1975-2000 were converted to ICD-O-3",
    "DERIVED AJCC N, 7TH ED (2010-2015)",
]:
    assert s in d, s
v = pdf("validation")
hits = [
    page.splitlines()[1]
    for page in subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "validation"), "-"], text=True
    ).split("\f")
    if "9231/3" in page
]
assert [line.split(" C4")[0] for line in hits] == [
    "BONES & JOINTS (EXCL SKULL AND FACE, MANDIBLE)",
    "BONES OF SKULL AND FACE",
    "MANDIBLE",
]
assert v.count("9231/3") == 3 and "C420, C421, C424" in v
assert "C400-C419" in txt(html.parse(str(raw / "sites")).getroot())
assert "excluded 404 patients" in txt(html.parse(str(raw / "wan")).getroot())
assert "9231/3" in txt(etree.parse(str(raw / "wagner")).find(".//Abstract"))
print("Checked primary and comparator materials, code lists and source hashes")
