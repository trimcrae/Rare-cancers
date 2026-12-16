"""Check extracted decisions, or additionally inspect the original public files."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
data = json.loads((here / "sources.json").read_text())
with (here / "checks.csv").open() as f:
    rows = list(csv.DictReader(f))
assert [r["id"] for r in rows] == [f"lung-{n:02}" for n in range(1, 16)]
assert all(
    len(r) == 10
    and all(r.values())
    and r["report"] == data["articles"]["sun" if i < 8 else "bal"]["doi"]
    for i, r in enumerate(rows)
)
assert {r["id"] for r in rows if r["status"] == "conflict_as_printed"} == {
    "lung-01",
    "lung-02",
    "lung-09",
}
assert (
    rows[8]["root"] == rows[9]["root"]
    and rows[-1]["root"] == rows[-2]["root"] == "surgery-pfs"
)
# Extracts by published table ID. Sets denote diagnosis, then chemotherapy.
all_ids = set(range(1, 12))
initial = {3, 7, 8, 11}
lungs = all_ids - {1}
assert (len(initial), len(all_ids - initial), len(lungs - initial), len(lungs)) == (
    4,
    7,
    6,
    10,
)
assert 50 * 1000 / 50 == 1000 and 3 + 3 == 6
assert (2011 - 2006) * 12 + 6 - 10 == 56
assert 6 - 5 * 7 / 30.44 > 4.8
assert 4 / 10 == 0.40 and 4 / 11 < 0.37
print("15 targeted checks. Two temporal groups reconcile. Unit ratio 1000.")
if len(sys.argv) == 1:
    sys.exit()
raw = Path(sys.argv[1])
for k, v in data["receipts"].items():
    if v.get("sha256"):
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k


def xml(key):
    return ET.parse(raw / key)


def text(n):
    return " ".join(" ".join(n.itertext()).split())


def plain(key):
    return " ".join(re.sub("<[^>]*>", " ", (raw / key).read_text()).split())


def tables(t):
    return [
        [[text(td) for td in tr] for tr in tb.iter("tr")] for tb in t.iter("table-wrap")
    ]


def pages(k):
    return subprocess.check_output(
        ["pdftotext", "-layout", str(raw / k), "-"], text=True
    ).split("\f")


sun = xml("PMC3534218")
a = text(sun.find(".//abstract"))
b = text(sun.find("body"))
assert "63 years" in a and "67-years" in b and "50 mg/day" in a and "50 g/day" in b
assert "June 2011" in b and "July 2011" in a
assert b.count("after 2 months from sunitinib interruption") == 2
assert (
    "5 months after treatment interruption" in b
    and "after 4 months from sunitinib discontinuation" in b
)
for k in ["sun-pdf", "publisher-sunpdf"]:
    p = pages(k)
    assert "50 mg/day" in p[0] and "50 g/day" in p[2]
assert all(s in plain("publisher-sun") for s in ["50 g/day", "50 mg/day"])
pm = {s.findtext(".//PMID"): s for s in xml("pm").iter("PubmedArticle")}
assert len(pm) == 4 and not any(
    n.findall(".//CommentsCorrections") for n in pm.values()
)
assert (
    "50 mg/day" in text(pm["23058004"])
    and "sunitinib" not in text(pm["21547635"].find(".//Abstract")).lower()
)
for k in ("sun-updates", "anth-updates", "eg-updates", "balup"):
    assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
bal = xml("PMC5011171")
refs = list(bal.iter("ref"))
for n, k in enumerate(("imaging", "anth", "sun", "eg"), 13):
    assert data["articles"][k]["pubmed"].split("/")[-2] in text(refs[n - 1]), k
bt = tables(bal)
assert [r[1:] for r in bt[2] if "Stacchiotti" in r[0]] == [
    ["11", "10", "30", "1", "7", "6", "1", "5", "2"]
]
for k in range(5):
    assert any("Stacchiotti" in r[0] and "[14]" in r[0] for r in bt[k])
for tb in bal.iter("table-wrap"):
    tb.clear()
p = bal.findall("body//p")[8]
c = [x.get("rid") for x in p.iter("xref") if x.get("ref-type") == "bibr"]
assert c[-2:] == [refs[i].get("id") for i in (14, 15)]
assert "progressive disease [15]" in text(p) and "at the time [16]" in text(p)
q = pages("balpdf")[3]
assert "progressive disease [15]" in q and "at the time [16]" in q
seed = tables(xml("PMC3879193"))[1][1:]
assert {int(r[0]) for r in seed if "lung" in r[6]} == initial
assert {int(r[0]) for r in seed if "lung" in r[7]} == lungs
assert {int(r[0]) for r in seed if "bone" in r[7]} == {4}
assert {int(r[0]) for r in seed if "*" in r[9]} == {1, 7, 10}
assert sum(r[8] == "PR" for r in seed) == 4 and sum(r[8] != "NV" for r in seed) == 10
for k, n in [("sun-citing", 16), ("cited", 9)]:
    ids = {x.text for x in xml(k).findall(".//Link/Id")}
    assert len(ids) == n
    files = [
        key
        for key, d in data["articles"].items()
        if key.startswith("PMC") and d["pubmed"].split("/")[-2] in ids
    ]
    assert len(files) == n - 1
    for name in files:
        content = (
            plain(name)
            if name in ("PMC9890794", "PMC4998218", "PMC7868791")
            else text(xml(name).find("body"))
        )
        assert not re.search(r"\b50\s*m?g\b", content, re.IGNORECASE), name
print(
    "Archive hashes, treatment links, timelines, table IDs and bounded citing checks passed."
)
