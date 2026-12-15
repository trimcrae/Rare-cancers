"""Reconstruct lung and liver radiation counts, supplement denominators and study screens."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

base = Path(__file__).resolve().parent


def rows(k):
    return list(csv.reader((base / k).open()))[1:]


tab = rows("sites.csv")
assert all(int(n) == int(liver) + int(lung) for _, n, liver, lung in tab)
assert [sum(int(r[i]) for r in tab[:-1]) for i in (1, 2, 3)] == [46, 29, 17]
assert tab[-1] == ["Total", "46", "29", "17"]
emc = "Extraskeletal myxoid chondrosarcoma"
assert [r for r in tab if r[0] == emc] == [[emc, "1", "0", "1"]]
assert sum(int(r[3]) for r in tab if r[0] in (emc, "Leiomyosarcoma")) == 3
trials = rows("trials.csv")
citing = rows("citing.csv")
assert len({r[0] for r in trials}) == len(trials) == 13
assert len({r[1] for r in citing}) == len(citing) == 8
print(
    "46 treated, 17 lung, three lung sarcoma patients including one EMC. 13 registry records, eight citing DOIs."
)
if len(sys.argv) == 1:
    sys.exit()
from lxml import etree

raw = Path(sys.argv[1])


def js(k):
    return json.loads((raw / k).read_text())


def text(e):
    return " ".join("".join(e.itertext()).split())


def pdf(k):
    return subprocess.check_output(
        ["pdftotext", "-layout", str(raw / k), "-"], text=True
    )


meta = json.loads((base / "sources.json").read_text())
for k, r in meta.items():
    if "sha256" in r:
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"]
t = etree.parse(str(raw / "PMC10073839"))
assert [text(x) for x in t.xpath("//table-wrap//thead//tr")[1]] == ["Liver", "Lung"]
cells = [[text(x) for x in p] for p in t.xpath("//table-wrap//tbody//tr")]
assert [r for r in cells if len(r) == 4 and r[1]] == tab
assert "sarcoma" not in text(t.find(".//abstract")).lower()
assert re.search(emc + r"\s+1\s+0\s+1\b", pdf("paper"))
assert "treated by SABR from September 2018 to July 2021" in text(t.find("body"))
for i, counts in enumerate(
    [{"46": 39}, {"23": 36}, {"32": 15, "14": 15}, {"17": 18, "29": 18}], 1
):
    s = pdf("s" + str(i))
    assert not re.search("chondrosarcoma|toxicity|local control", s, re.IGNORECASE)
    assert (
        Counter(
            line.split()[-1]
            for line in s.splitlines()
            if "Before SABR" in line or "weeks after SABR" in line
        )
        == counts
    )
    if i == 4:
        assert sum("Lung" in x and x.split()[-1] == "17" for x in s.splitlines()) == 6
for k, d, title in citing:
    record = js(k)["message"]
    assert d == record["DOI"] and title == record["title"][0]
    assert any("10.3857/roj.2022.00521" in str(x).lower() for x in record["reference"])
assert set.union(*[set(js(f"q{i}")["esearchresult"]["idlist"]) for i in range(3)]) == {
    "37013415",
    "42950173",
}
identifications = [
    s["protocolSection"]["identificationModule"] for s in js("ct0")["studies"]
]
assert [s for s in identifications if s["nctId"] == "NCT04330456"] == meta["ct0"][
    "selected_identifications"
]
found = {}
for i in range(3):
    r = js("ct" + str(i))
    assert len(r["studies"]) == r["totalCount"]
    for y in r["studies"]:
        p = y["protocolSection"]
        q = p["identificationModule"]
        found[q["nctId"]] = [
            q["briefTitle"],
            p["statusModule"]["startDateStruct"]["date"],
        ]
assert [[k, *found[k]] for k in sorted(found)] == trials
review = etree.parse(str(raw / "review"))
assert "13th May 2025" in text(review.find("body"))
assert "treatment efficacy outcomes or toxicities or both" in text(review.find("body"))
assert "treatment-related toxicity" in pdf("mmc4")
with ZipFile(raw / "mmc5") as z:
    assert "53 of 58" in text(etree.fromstring(z.read("word/document.xml")))
assert "меланома (n=3)" in pdf("ruspdf")
assert js("updates")["message"]["total-results"] == 0
print("Original report, four supplements, review and source checks passed.")
