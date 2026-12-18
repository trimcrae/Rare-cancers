"""Check tabulations offline. Pass the receipt directory to compare original PDFs."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree

base = Path(__file__).resolve().parent
rows = list(csv.DictReader((base / "checks.csv").open()))
areas = list(csv.DictReader((base / "coverage.csv").open()))
items = json.loads((base / "sources.json").read_text())["items"]
records = ["PMID:32139822", "PMID:32139852"]
assert [r["id"] for r in rows] == [f"usc33-{i:02}" for i in range(1, 11)]
for record in records:
    assert sum(r["report"] == record for r in rows) == 5
    assert {r["area"] for r in areas if r["record"] == record} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
assert 5 + 5 + 1 + 4 + 1 + 4 == 20 and 2 + 2 == 4
assert min(2 + 1, 1 + 3) > 2
assert 39 + 18 == 57 and 19 + 14 == 33 and 35 - (19 + 14) == 2
assert 20 + 17 == 37 and 28 + 18 == 46
assert [a + b - u for a, b, u in [(19, 20, 28), (14, 17, 18), (35, 37, 46)]] == [
    11,
    13,
    26,
]
assert 20 + 7 * 10 == 90 and 8 + 12 == 20 and 5 + 2 + 1 + 7 + 5 == 20
fractions = [
    (35, 57),
    (19, 39),
    (14, 18),
    (37, 57),
    (20, 39),
    (17, 18),
    (2, 10),
    (5, 8),
    (2, 12),
    (1, 10),
    (7, 10),
    (5, 10),
    (46, 57),
    (28, 39),
]
assert [(200 * n + d) // (2 * d) for n, d in fractions] == [
    61,
    49,
    78,
    65,
    51,
    94,
    20,
    63,
    17,
    10,
    70,
    50,
    81,
    72,
]
assert 33 / 57 < 35 / 57 < 37 / 57 < 46 / 57 < 28 / 31
assert 46 + 9 + 2 + 1 == 58
for key, meta in items.items():
    assert meta["status"] == 200 and meta["checked"] and len(meta["sha256"]) == 64
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        data = (raw / key).read_bytes()
        assert (
            len(data) == meta["bytes"]
            and hashlib.sha256(data).hexdigest() == meta["sha256"]
        )
if len(sys.argv) > 1:
    import fitz

    pm = ElementTree.parse(raw / "older")
    docs = []
    for i, record in enumerate(records, 1):
        key = f"uscap{i}"
        (entry,) = [
            a
            for a in pm.findall(".//PubmedArticle")
            if a.findtext(".//PMID") == record[5:]
        ]
        assert not entry.findall(".//CommentsCorrections")
        assert items[key]["doi"] in [a.text for a in entry.findall(".//ArticleId")]
        assert items[key]["pmid"] == record[5:]
        path = raw / key
        docs.append(fitz.open(path, filetype="pdf"))
        assert len(docs[-1]) == 66 and not docs[-1].embfile_names()
        text = subprocess.check_output(["pdftotext", "-layout", path, "-"]).decode()
        chunks = re.split(r"(?m)^\f?(3[7-9]|[4-9]\d|10\d) +(?=[A-Z])", text)
        assert list(map(int, chunks[1::2])) == list(range(37, 110))
        pattern = r"\bEMCs?\b|NR4A3|TAF15|\bTEC\b|\bCHN\b|9q22|myxoid\s+chondrosarcoma"
        assert [
            n
            for n, t in enumerate(chunks[2::2], 37)
            if re.search(pattern, t, re.IGNORECASE)
        ] == [53, 77]
        assert (
            "negative in 2 cases of EMC, while 2 cases were positive"
            in chunks[2 * (53 - 36)]
        )
        assert all(f"{a}/{b}" in chunks[2 * (77 - 36)] for a, b in fractions)
    assert sum(len(p.get_images()) for p in list(docs[0])[2:]) == 31
    assert [p.number + 1 for p, q in zip(*docs) if p.get_text() != q.get_text()] == [
        1,
        2,
    ]
    assert [
        p.number + 1
        for p, q in zip(*docs)
        if p.get_pixmap().digest != q.get_pixmap().digest
    ] == [1, 2]
    for key in ("uscr0", "uscr1alt"):
        assert json.loads((raw / key).read_bytes())["message"]["total-results"] == 0
print("USCAP 2020 checks passed")
