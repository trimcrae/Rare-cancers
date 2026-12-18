"""Offline packet checks with optional validation of cached originals."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

home = Path(__file__).resolve().parent
reports = {
    "37684354": "10628187",
    "37234994": "10206273",
    "38483782": "11164811",
    "42324568": "13283910",
}


def rows(name, header):
    with (home / name).open() as f:
        r = csv.DictReader(f)
        assert r.fieldnames == header.split(",")
        data = list(r)
        assert all(None not in row and all(row.values()) for row in data)
        return data


checks = rows(
    "checks.csv",
    "id,report,stream,domain,locator,reported,test,status,reader_guidance,root",
)
coverage = rows("coverage.csv", "record,area,locator,assessment,outcome")
assert [r["id"] for r in checks] == [f"therapy18-{k:02}" for k in range(1, 18)]
assert {r["report"] for r in checks} == {"pmid:" + n for n in reports}
assert all(
    r["status"] in ("conditional", "compatible", "conflict_as_printed", "unresolved")
    for r in checks
)
assert all(r["outcome"] in ("Checked", "Unresolved") for r in coverage)
for n in reports:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + n} == {
        "text",
        "results",
        "tables",
        "figures",
        "supplements",
        "linked sources",
    }
assert 38 + 35 + 34 + 31 == 138 and 138 - 2 - 15 == 121
assert 3 + 29 + 6 == 38 and round(100 * 33 / 39, 1) == 84.6
assert 23 + 10 == 33 and 1 + 57 + 130 + 119 + 14 == 321
print("17 checks, four reports, denominator tests passed")
if len(sys.argv) == 1:
    sys.exit()
from PIL import Image

raw = Path(sys.argv[1])
manifest = home.parent / "courses18" / "sources.json"
receipts = json.loads(manifest.read_text())["items"]


def path(f):
    p = raw / f
    assert hashlib.sha256(p.read_bytes()).hexdigest() == receipts[f]["sha256"], f
    return p


def content(x):
    return " ".join("".join(x.itertext()).split())


def table(a, i):
    return [
        [content(cell) for cell in row]
        for row in a.findall(f'.//table-wrap[@id="{i}"]//tr')
    ]


def doc(f):
    with ZipFile(path(f)) as z:
        return [
            content(x)
            for x in ET.fromstring(z.read("word/document.xml")).findall(".//{*}tc")
        ]


docs = []
pm = ET.parse(path("pm"))
for n, number in reports.items():
    key = "PMC" + number
    a = ET.parse(path(key))
    assert (
        n in content(a.getroot())
        and "extraskeletal myxoid chondrosarcoma" in content(a.getroot()).lower()
    )
    docs.append(a)
    assert not json.loads(path(n + "pub").read_text())["message"].get("update-to")
    rec = next(
        x
        for x in pm.findall("PubmedArticle")
        if x.findtext("MedlineCitation/PMID") == n
    )
    assert rec.find(".//CommentsCorrections") is None
    for el in ET.parse(path("list" + number)).findall(".//{*}Key"):
        f = el.text.split("/")[-1]
        if f.endswith((".jpg", ".pdf", ".docx")):
            path(f)
ax, tnt, mk, pool = docs


def pdf(f):
    return " ".join(
        subprocess.check_output(["pdftotext", "-layout", path(f), "-"]).decode().split()
    )


assert "Chondrosarcoma" in pdf("axpdf")
protocol = pdf("41416_2023_2416_MOESM1_ESM.pdf")
assert "starting trial treatment 38 35 34 31" in protocol
assert "30% decrease" in protocol and "20% increase" in protocol
a = content(ax.getroot())
for fragment in (
    "38 angiosarcoma, 37 leiomyosarcoma",
    "39 angiosarcoma, 36 leiomyosarcoma",
    "partial response (20%)",
    "All 136 patients",
    "138 patients",
):
    assert fragment in a, fragment
tr = [row[1] for row in table(tnt, "T3") if row[0].isdigit()]
assert len(tr) == 39 and all(
    len(s.split("/")) == 3 and min(map(int, s.split("/"))) > 0 for s in tr
)
assert "29SD" in content(tnt.getroot()) and "30SD" in content(tnt.getroot())
ae = {r[0]: r[1] for r in table(tnt, "T4") if len(r) > 1}
sup = doc("DataSheet_1.docx")
for label, v in [
    ("Anemia", "8 (16%)"),
    ("Alanine aminotransferase increased", "9 (18%)"),
]:
    assert ae[label] == v == sup[sup.index(label) + 3]
im = Image.open(path("fonc-13-1116937-g001.jpg")).convert("RGB")
assert im.size == (798, 462)


def dark(x, y):
    return im.getpixel((x, y))[0] < 90


zero, tick = [y for y in range(205, 290) if dark(59, y)]
edges = [max(y for y in range(210, 240) if dark(x, y)) + 1 for x in range(652, 657)]
change = -20 * (sum(edges) / len(edges) - zero) / (tick - zero)
assert -5 < change < -3
print("TNT week 6 estimated target change", round(change), "%")
candidate = json.loads(path("NCT03886311").read_text())
assert "240 mg" in str(candidate["protocolSection"]["armsInterventionsModule"])
assert "NCT03886311" in path("tntsearch").read_text()
assert {r[0]: r[4] for r in table(mk, "Tab1") if len(r) > 4}[
    "Other solid tumor"
] == "8 (57)c"
assert ["14 (100)"] == [r[4] for r in table(mk, "Tab2") if r[0] == "Any grade"]
resp = {
    r[0]: int(r[4].split()[0])
    for r in table(mk, "Tab4")
    if len(r) > 4 and r[4][0:1].isdigit()
}
assert [
    resp[name]
    for name in [
        "Complete response",
        "Partial response",
        "Stable disease",
        "Progressive disease",
        "No assessmenta",
    ]
] == [0, 1, 7, 6, 0]
assert (
    "anaplastic thyroid carcinoma, pancreatic adenocarcinoma, and cervical cancer"
    in content(mk.getroot())
)
flow = json.loads(path("NCT03833427").read_text())["resultsSection"][
    "participantFlowModule"
]
assert [
    int(x["numSubjects"]) for x in flow["periods"][0]["milestones"][0]["achievements"]
][:4] == [4, 3, 11, 14]
s = doc("CAM4-15-e72066-s001.docx")
studies = {f: int(s[i + 1]) for i, f in enumerate(s) if re.fullmatch("NCT[0-9]{8}", f)}
assert len(studies) == 7 and sum(studies.values()) == 251
for f in studies:
    assert "extraskeletal myxoid" not in path(f).read_text().lower()
note = content(pool.find(".//table-wrap-foot")).split("Group consisted of")[-1]
multi, single = note.split("single cases")
assert sum(map(int, re.findall(r"n = (\d+)", multi))) == 23
assert len(single.split(",")) == 10
assert sum([75, 67, 62, 44, 34, 29, 10]) == 321
trial = json.loads(path("NCT04242238").read_text())["protocolSection"]
assert trial["identificationModule"]["officialTitle"].startswith("A Phase 1b")
assert "seven investigator‐initiated phase II" in content(pool.getroot())
assert json.loads(path("NCT04577014").read_text())["protocolSection"]["designModule"][
    "phases"
] == ["PHASE1", "PHASE2"]
print("Originals, inventories, registry and table tests passed")
