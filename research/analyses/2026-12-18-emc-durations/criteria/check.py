"""Run with optional path to the archived raw directory."""

import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

base = Path(__file__).resolve().parent
manifest = json.loads((base / "sources.json").read_text())["items"]


def rows(name):
    with (base / name).open(encoding="utf8") as src:
        data = list(csv.DictReader(src))
    assert data and all(None not in r and all(r.values()) for r in data)
    return data


checks = rows("checks.csv")
areas = rows("coverage.csv")
assert [r["id"] for r in checks] == [f"criteria-{i:02}" for i in range(1, 16)]
assert [r["id"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "criteria-02",
    "criteria-07",
    "criteria-10",
]
assert all(r["report"] == "pmid:28332083" for r in checks)
assert {r["record"] for r in areas} == {"PMID:28332083"}
assert {r["area"] for r in areas} == {
    "text",
    "results",
    "tables",
    "figures",
    "supplements",
    "linked sources",
}
assert areas[-1]["outcome"] == "Unresolved"
assert [round(100 * n / d, 1) for n, d in [(25 + 50, 128), (2 + 23 + 60, 129)]] == [
    58.6,
    65.9,
]
assert 52 + 51 == 103 and 176 + 179 == 355 and 226 + 221 == 447
assert round((1.54 - 1.41) * 365.25 / 12) == 4
if len(sys.argv) > 1:
    root = Path(sys.argv[1])
    for key, row in manifest.items():
        if row.get("sha256"):
            data = (root / key).read_bytes()
            assert hashlib.sha256(data).hexdigest() == row["sha256"], key
            assert len(data) == int(row["bytes"])

    def pdf(key):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(root / key), "-"], text=True
        )

    def plain(node):
        return " ".join("".join(node.itertext()).split())

    term = "2007-003592-39/"
    for country in ["BE", "FR", "HU", "IT", "EU", "ES"]:
        name = "ombr" + country
        code = "GB" if country == "EU" else country
        assert term + code in (root / "ombrresults").read_text()
        assert manifest[name]["url"].endswith(term + code)
        record = (root / name).read_text()
        fields = record.split(">E.3<")[1].split(">E.4<")[0]
        phrase = (
            "y de un tratamiento previo con ifosfamida"
            if code == "ES"
            else "and of prior ifosfamide therapy"
        )
        assert phrase in fields
    assert "regardless of prior ifosfamide therapy" in pdf("ombrattach")
    assert "6 weeks prior to trial entry" in pdf("gedpdf")
    assert "Extra-skeletal myxoid chondrosarcoma" in (root / "geGB").read_text()
    assert "4% to 10%" in pdf("geattach")
    assert pdf("gemmc1.pdf").count("GEDD199") == 1
    assert json.loads((root / "gedcase").read_text())["hitCount"] == 0
    assert json.loads((root / "gedcasedata").read_text())["meta"]["total"] == 0
    review = ET.parse(root / "PMC5362672")
    assert not review.findall(".//fig")
    assert not review.findall(".//supplementary-material")
    tab = review.findall(".//table-wrap")[1]
    cells = [[plain(cell) for cell in row] for row in tab.iter("tr")]
    assert len(cells) == 9 and sum("Mixed STS" in row[4] for row in cells) == 5
    assert cells[5][5] == "103" and "107 patients who had received" in plain(
        review.getroot()
    )
    assert cells[6][1].startswith("Gemcitabine") and "23 vs 24w" in cells[6][7]
    idx = json.loads((root / "gedoa").read_text())["abstract_inverted_index"]
    abstract = " ".join(
        w for i, w in sorted((i, w) for w, ids in idx.items() for i in ids)
    )
    assert "23 v 24wks, for Dox v GemDoc" in abstract
    assert "65.9% (Dox) v 58.6% (GemDoc)" in abstract
    study = json.loads((root / "NCT01012297").read_text())
    os = study["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][1]
    assert [g["title"].split("+")[-1] for g in os["groups"]] == ["Placebo", "Bev"]
    values = os["classes"][0]["categories"][0]["measurements"]
    assert {g["groupId"]: g["value"] for g in values} == {
        "OG000": "26.9",
        "OG001": "23.3",
    }
print("15 checks, three contextual conflicts, one partial review")
