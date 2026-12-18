import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
areas = list(csv.DictReader((base / "coverage.csv").open()))
assert [r["id"] for r in checks] == [f"stain36-{i:02}" for i in range(1, 22)]
assert (
    {r["report"] for r in checks} == {r["record"] for r in areas} == {"PMID:23599152"}
)
assert {r["area"] for r in areas} == {
    "text",
    "results",
    "linked sources",
    "supplements",
    "tables",
    "figures",
}
assert [r["domain"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "localization",
    "band",
]
assert 5 + 2 + 3 == 10 and 12 + 39 + 20 + 12 + 10 + 7 == 100 == 138 - 38
assert round(100 * (1 - 0.025 ** (1 / 12)), 1) == 26.5
assert [round(100 * n / 36) for n in (31, 3, 1, 1, 34, 2)] == [86, 8, 3, 3, 94, 6]
assert round(100 * 36 / 38) == 95 and round(100 * 34 / 38, 1) == 89.5
assert 38 - 18 == 36 - 16 == 20
assert 38 / 50 == 0.76 and 41 / 50 == 0.82
assert sum((155, 34, 20, 20, 2, 1, 1)) == 233 and sum((2, 1, 2, 2, 1, 1, 1)) == 10
items = json.loads((base / "sources.json").read_text())["items"]
assert all(int(v["status"]) == 200 and len(v["sha256"]) == 64 for v in items.values())
if len(sys.argv) > 1:
    import fitz

    raw = Path(sys.argv[1])
    for k, v in items.items():
        data = (raw / k).read_bytes()
        assert (
            len(data) == int(v["bytes"])
            and hashlib.sha256(data).hexdigest() == v["sha256"]
        ), k
    pdf = fitz.open(stream=(raw / "main").read_bytes(), filetype="pdf")
    assert len(pdf) == 7 and not pdf.embfile_names()
    text = [" ".join(page.get_text().split()) for page in pdf]
    assert "predominantly cytoplasmic" in text[0] and "t(12;22)(q13;p11)" in text[1]
    assert (
        "nuclear with less cytoplasmic" in text[2]
        and "chondrosarcoma (0/12)" in text[2]
    )
    assert json.loads((raw / "heUpd2").read_text())["message"]["total-results"] == 0
    rows = ET.parse(raw / "PMC3361576").findall(".//table//tr")[1:]
    assert len(rows) == 25
    assert [i for i, r in enumerate(rows, 1) if "Yes" in list(r.itertext())] == [
        4,
        13,
        21,
        23,
        24,
        25,
    ]
    assert "22q12" in next(
        a.findtext(".//AbstractText")
        for a in ET.parse(raw / "refs9").iter("PubmedArticle")
        if a.findtext(".//PMID") == "8637704"
    )
    assert "38/50" in (raw / "ref6309776").read_text()
    endo = fitz.open(stream=(raw / "endoPDF").read_bytes(), filetype="pdf")
    table = " ".join(endo[3].get_text().split())
    assert (
        "Chondrosarcoma, extraskeletal myxoid 5 0 0.0" in table
        and "Myxofibrosarcoma 17 6 35.3" in table
    )
    assert (
        "16/18"
        in json.loads((raw / "r8").read_text())["resultList"]["result"][0][
            "abstractText"
        ]
    )
print("Verified 21 staining checks and six coverage areas")
