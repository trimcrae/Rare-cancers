"""Use Python 3, optionally passing the directory of archived public files."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

here = Path(__file__).resolve().parent
manifest = json.loads((here / "sources.json").read_text())
checks = list(csv.DictReader((here / "checks.csv").open()))
assert [x["id"] for x in checks] == [f"identity-{i:02}" for i in range(1, 14)]
assert all(
    None not in x and all(x.values()) and x["report"] == manifest["primary"]["doi"]
    for x in checks
)
assert Counter(x["status"] for x in checks) == {
    "compatible": 7,
    "conditional": 1,
    "conflict_as_printed": 3,
    "unresolved": 2,
}
assert 25 + 11 + 10 == 24 + 12 + 10 == 46
assert 46 + 35 == 81 and 3 / 24 == 0.125
assert len({x["root"] for x in checks[:5]}) == 1
print("13 checks, one linked subtype issue, denominator checks OK")
if len(sys.argv) == 1:
    sys.exit()
d = Path(sys.argv[1])
for file, meta in manifest["files"].items():
    if "sha256" in meta:
        assert hashlib.sha256((d / file).read_bytes()).hexdigest() == meta["sha256"], (
            file
        )


def norm(z):
    return " ".join(" ".join(z.itertext()).split())


t = ET.parse(d / "PMC8317253")
assert not list(t.iter("related-article"))
a, b = list(t.iter("table-wrap"))
assert "Extraskeletal myxoid chondrosarcoma (EMC) 1" in norm(a)
assert (
    "Extraskeletal mesenchymal chondrosarcoma (EMS; n = 1) NR4A3 ( n = 1) EWSR1-NR4A3"
    in norm(b)
)
assert "Myxofibrosarcoma (MFS) 25" in norm(a) and "sarcoma (UPS) 11" in norm(a)
assert "extraskeletal myxoid chondrosarcoma (EMC)" in norm(list(t.iter("fig"))[2])
ref = ET.parse(d / "PMC8097869")
rtable = norm(list(ref.iter("table-wrap"))[1])
assert "Extraskeletal myxoid chondrosarcoma 0/8" in rtable
assert "Mesenchymal chondrosarcoma 12/12" in rtable
assert (
    "8 extraskeletal myxoid chondrosarcomas (all tumors harbored NR4A3 rearrangement)"
    in norm(ref.getroot())
)
assert (
    len(json.loads((d / "citations.json").read_text())["citationList"]["citation"]) == 5
)
assert {x["root"] for x in checks if x["status"] == "conflict_as_printed"} == {
    "graz-label",
    "graz-counts",
}

assert not json.loads((d / "crossref.json").read_text())["message"]["relation"]
with ZipFile(d / "s1.xlsx") as f:

    def xml(name):
        return ET.fromstring(f.read("xl/" + name + ".xml"))

    ss = ["".join(x.itertext()) for x in xml("sharedStrings")]
    assert xml("workbook").find(".//{*}sheet").get("name") == "FMI&Archer"
    data = {}
    for row in xml("worksheets/sheet1").iterfind(".//{*}row"):
        vals = {}
        for cell in row.findall("{*}c"):
            v = cell.findtext("{*}v")
            if v:
                vals[cell.get("r")[0]] = ss[int(v)] if cell.get("t") == "s" else v
        i = int(row.get("r"))
        if i > 1 and vals.get("A"):
            data[i] = vals
groups = {}
for r in data.values():
    groups.setdefault(r["A"], []).append(r)
assert len(groups) == 81 and len(data) == 1084
assert all(len({r["E"] for r in g}) == 1 for g in groups.values())
types = Counter(g[0]["E"] for g in groups.values())
assert (
    types["Myxofibrosarcoma"] == 24
    and types["Undifferentiated pleomorphic sarcoma"] == 12
)
assert {k for k, g in groups.items() if len({r["C"] for r in g}) > 1} == {
    "MLS 7",
    "MLS 8",
    "LGFMS 2",
}
em = groups["EMC 1"]
assert em == [data[i] for i in range(10, 22)]
assert all(len({r[k] for r in em}) == 1 for k in "BCE")
assert sum(v for k, v in types.items() if "chondrosarcoma" in k.lower()) == 1
assert em[0]["E"] == "Extraskeletal mesenchymal chondrosarcoma"
assert [i for i, r in data.items() if "NR4A3" in r["N"]] == [13]
assert data[13]["N"] == "EWSR1-NR4A3"
assert (
    data[12]["L"] == "amplification"
    and data[12]["N"] == "LRP1B"
    and data[17]["N"] == "SPEN"
)


def amplified(gene):
    return {
        r["A"]
        for r in data.values()
        if r["E"] == "Myxofibrosarcoma" and r["L"] == "amplification" and r["N"] == gene
    }


assert len(amplified("HGF")) == 3 and len(amplified("HGF") & amplified("MET")) == 1
print("Archive hashes, table labels, supplement identity and comparison counts OK")

# Optional high-resolution image check. Coordinates in PDF page 6 rendered at 3000 px high.
import shutil
import subprocess

if shutil.which("pdftoppm"):
    ppm = subprocess.check_output(
        [
            "pdftoppm",
            "-f",
            "6",
            "-l",
            "6",
            "-scale-to",
            "3000",
            "-singlefile",
            str(d / "article.pdf"),
        ]
    )
    _, size, _, px = ppm.split(b"\n", 3)
    assert size == b"2251 3000"

    def rgb(x, y):
        i = 3 * (2251 * y + x)
        return tuple(px[i : i + 3])

    for what, y, x, yl in [
        ("myxoid", 402, 570, 821),
        ("R0", 515, 1420, 877),
        ("local no", 599, 1250, 918),
        ("distant yes", 627, 1480, 918),
        ("deceased no", 656, 1770, 918),
    ]:
        val, ref = rgb(361, y), rgb(x, yl)
        assert max(abs(a - b) for a, b in zip(val, ref)) < 10, (what, val, ref)
    print("Clinical column matches five legend swatches")
