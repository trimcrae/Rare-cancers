"""Reconcile post-marketing tables and optionally check articles against saved hashes."""

import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
# Kawai Table 4 ordered by n, CR, PR, SD, SD at least 11 weeks, PD and NE.
non_l = [100, 0, 11, 21, 10, 65, 3]
listed = [
    [18, 0, 2, 2, 1, 14, 0],
    [13, 0, 2, 2, 2, 9, 0],
    [13, 0, 3, 3, 1, 7, 0],
    [11, 0, 2, 0, 0, 8, 1],
    [5, 0, 0, 0, 0, 5, 0],
    [5, 0, 1, 1, 0, 2, 1],
]
extra = [n - sum(col) for n, col in zip(non_l, zip(*listed))]
assert extra == [35, 0, 1, 13, 6, 20, 1]
assert extra[0] == sum(extra[j] for j in (1, 2, 3, 5, 6))
# Figure 1. Values in pixels, manual readings from the original 733 x 538 JPEG.
assert [round(42 * (x - 329) / (720 - 329)) for x in (450, 496)] == [13, 18]


def txt(node):
    return " ".join("".join(node.itertext()).split())


def verify(folder):
    for key, source in json.loads((HERE / "sources.json").read_text()).items():
        if "sha256" in source:
            assert (
                hashlib.sha256((folder / key).read_bytes()).hexdigest()
                == source["sha256"]
            ), key
    result = json.loads((folder / "reg").read_bytes())
    design = result["protocolSection"]["designModule"]
    assert design["studyType"] == "OBSERVATIONAL" and not result["hasResults"]
    assert design["designInfo"]["timePerspective"] == "PROSPECTIVE"
    assert design["enrollmentInfo"]["count"] == 256
    interim = txt(ET.parse(folder / "s3").getroot())
    assert "extra-skeletal myxochondrosarcoma" in interim
    assert "when SD was confirmed by imaging assessment" in interim
    article = ET.parse(folder / "PMC9092704")
    assert "NCT03058406" in interim and "NCT03058406" in txt(article.getroot())
    table = article.findall(".//table-wrap")[3]
    rows = [[txt(x) for x in row] for row in table.findall(".//tr")]
    assert [[int(v) for v in r[1:8]] for r in [rows[4], *rows[-6:]]] == [non_l, *listed]
    with ZipFile(folder / "f06610") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
    rows = [
        [txt(cell) for cell in row.findall("{*}tc")] for row in doc.findall(".//{*}tr")
    ][2:]
    assert len(rows) == 28
    assert [
        sum(int(row[j]) for row in rows if row[j].isdigit()) for j in range(1, 8)
    ] == extra
    assert sum(int(row[10]) for row in rows) == 40
    assert rows[8] == [
        "Extraskeletal myxoid chondrosarcoma",
        "1",
        "0",
        "0",
        "1",
        "1",
        "0",
        "0",
        "0.0",
        "100.0",
        "1",
        "8.0 (– – –)",
    ]
    print("Verified aggregate cells, diagnostic row, linkage and archived hashes")


if __name__ == "__main__":
    print("Table 4 residual (SD at 11 weeks is nested)", extra)
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
