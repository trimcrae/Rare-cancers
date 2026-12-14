"""Offline arithmetic. Give a directory of original receipts for source verification."""

import csv
import hashlib
import json
import re
import sys
from itertools import combinations
from pathlib import Path
from statistics import mean, median

root = Path(__file__).resolve().parent


def read(file):
    with (root / file).open() as stream:
        return list(csv.reader(stream))


head, *patients = read("kapoor.csv")
assert [int(r[0]) for r in patients] == list(range(1, 14))
assert all(len(r) == len(head) == 17 for r in patients)


def present(i):
    return {int(r[0]): r[i] for r in patients if r[i]}


months = {i: int(t) for i, t in present(6).items()}
pos = {i for i, t in months.items() if t > 0}
assert set(months) == set(range(1, 14)) - {10}
assert set(months) - pos == {4, 6, 7, 8, 11}
assert sorted(months[i] for i in pos) == [4, 10, 25, 40, 50, 50, 93]
assert sum(months.values()) == 272 and median(months.values()) == 7
assert round(mean(months.values()), 2) == 22.67 and median(months[i] for i in pos) == 40
assert round(mean(map(int, present(5).values())), 1) == 52.3
assert 12 * 7.5 < max(months.values())
assert {i for i, n in present(1).items() if n == "64"} == {7}
assert present(16) == {5: "7.4", 7: "0", 12: "2.8"}
assert set(present(13)) == set(months) - {8}
assert set(present(10)) == {5, 7, 11}
assert set(present(15)) == {5, 9}
assert patients[6][6:8] == ["0", "81"] and patients[6][13] == "21.4"
# Conditional on Figure 1 corresponding to case 7. Unknown other three primary MRIs.
scenarios = [{7, *s} for s in combinations(set(range(1, 14)) - {7}, 3)]
assert len(scenarios) == 220
assert {len(s & pos) for s in scenarios} == {0, 1, 2, 3}
assert {len(s.intersection(months)) for s in scenarios} == {3, 4}
for start, n, target in [(10, 21, 294), (9, 24, 323), (8, 26, 312)]:
    hu = [round(10 * float(x)) for r in patients for x in r[start:16] if x]
    assert (len(hu), min(hu), median(hu), max(hu)) == (n, 82, target, 829)
assert median([float(x) for x in present(13).values()]) == 20.3
_, *screen = read("screen.csv")
assert len(screen) == len({r[0] for r in screen}) == 187
assert [
    sum(k in r[i].split() for r in screen)
    for i, k in [
        (1, "q0"),
        (1, "q1"),
        (1, "q2"),
        (2, "kapep"),
        (2, "tateep"),
        (2, "kanep"),
        (2, "zhangep"),
    ]
] == [89, 30, 138, 19, 29, 3, 10]
assert [sum(bool(r[i]) for r in screen) for i in (1, 2, 3, 4)] == [161, 48, 71, 28]
print(
    "13 cases, 12 event intervals, 220 conditional MRI assignments, 26 CT entries, 187 search records OK"
)
if len(sys.argv) == 1:
    sys.exit(0)
import pymupdf
from lxml import etree

cache = Path(sys.argv[1])
receipts = json.loads((root / "sources.json").read_text())
for key, meta in receipts.items():
    if "sha256" in meta:
        data = (cache / key).read_bytes()
        assert hashlib.sha256(data).hexdigest() == meta["sha256"], key


def txt(e):
    return " ".join("".join(e.itertext()).split())


for k in ["q0", "q1", "q2"]:
    assert set(json.loads((cache / k).read_text())["esearchresult"]["idlist"]) == {
        r[0] for r in screen if k in r[1].split()
    }
for k in ["kapep", "tateep", "kanep", "zhangep"]:
    assert {
        c["id"]
        for c in json.loads((cache / k).read_text())["citationList"]["citation"]
        if c["id"].isdigit()
    } == {r[0] for r in screen if k in r[2].split()}
pmids = {
    e.text
    for k in ["pub0", "pub90", "pubx", "pubnew"]
    for e in etree.parse(str(cache / k)).xpath("//MedlineCitation/PMID")
}
assert pmids == {r[0] for r in screen}
for pid, _, _, pmc, label in screen:
    if pmc:
        doc = etree.parse(str(cache / pmc))
        assert doc.findtext('.//article-id[@pub-id-type="pmid"]') == pid
        body = " ".join(txt(x) for x in doc.xpath("//body//p|//fig/caption"))
        assert bool(label) == bool(
            re.search("enhanc", body, re.IGNORECASE)
            and re.search("lung|pulmonary", body, re.IGNORECASE)
        )
doc = etree.parse(str(cache / "PMC4110079"))
a, b, c, d = [
    [[txt(e) for e in row] for row in t.xpath(".//tr")[1:]]
    for t in doc.xpath("//table-wrap")
]
assert a == [r[:8] for r in patients]
assert b[0][-1] == "12" and b[1] == ["Bone", "3"] and b[4] == ["Mediastinal nodes", "1"]
assert c == [[r[0], *r[8:16]] for r in patients if any(r[8:16])]
assert {int(r[0].split()[1]): r[2] for r in d} == present(16)
for phrase in [
    "7 months (range 0",
    "median of 31.2 HU",
    "Four patients had MRI",
    "largest tumor burden",
    "pulmonary metastases at the time of presentation",
]:
    assert phrase in txt(doc.getroot()), phrase
with pymupdf.open(stream=(cache / "kapdf").read_bytes(), filetype="pdf") as pdf:

    def column(page, x, y0, y1):
        return [
            w[4]
            for w in pdf[page - 1].get_text("words")
            if abs(w[0] - x) < 5 and y0 < w[1] < y1
        ]

    assert column(4, 415, 130, 314) == list(present(6).values())
    assert column(6, 215, 128, 284) == list(present(10).values())
    assert column(6, 395, 128, 284) == list(present(13).values())
    assert "Mediastinal nodes 1" in " ".join(pdf[4].get_text().split())
print("Hashes, searches, XML tables, PDF columns and text OK")
assert json.loads((cache / "corr").read_text())["esearchresult"]["idlist"] == [
    "25177237"
]
original = etree.parse(str(cache / "pub0")).xpath('//MedlineCitation[PMID="25177237"]')
assert len(original) == 1 and not original[0].xpath(".//CommentsCorrections")
for k in ("kapupdates", "crossupd"):
    assert json.loads((cache / k).read_text())["message"]["total-results"] == 0
assert "not currently available" in (cache / "crossmark").read_text()
print("Indexed correction check OK")
