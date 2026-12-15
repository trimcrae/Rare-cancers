"""Exhaust integer site allocations and risk sets for two deaths."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from statistics import median

base = Path(__file__).resolve().parent


def csvrows(k):
    return list(csv.reader((base / k).open()))[1:]


italy = csvrows("italy.csv")
marked = [r[0] for r in italy if r[-1].endswith("*")]
assert marked == ["1", "7", "10"]
assert (
    [r[0] for r in italy if "bone" in r[3]]
    == [r[0] for r in italy if r[4] == "NV"]
    == ["4"]
)
assert [r[0] for r in italy if "lung" in r[2]] == ["3", "7", "8", "11"]
assert Counter(r[4] for r in italy if "lung" in r[3]) == {
    "NV": 1,
    "PD": 3,
    "SD": 3,
    "PR": 3,
}
assert [
    r[0] for r in italy if r[4] == "PR" and "lung" in r[3] and "," not in r[3]
] == []
# The sample median of 11 exit times puts at least six still at risk.
surv = {(a, b): F(a - 1, a) * F(b - 1, b) for a in range(2, 12) for b in range(1, a)}
assert [k for k, v in surv.items() if round(100 * v) == 50] == [(4, 3)]
assert [k for k in range(1, 12) if round(100 * F(k - 1, k)) == 50] == [2]
assert min(v for (a, b), v in surv.items() if a >= 6 and b >= 5) == F(2, 3)
# Entirely hypothetical, all values in months. A later clinical observation
# does not extend the surgical censoring time in the survival analysis.
nonsurgical = [10, 13, 16, 24, 25, 30, 60, 156]
clinical = nonsurgical + [31, 32, 33]
os_times = nonsurgical + [7, 5, 5]
deaths = [25, 30]
assert len(italy) == len(clinical) == len(os_times) == 11
assert min(clinical) == 10 and max(clinical) == 13 * 12 and median(clinical) == 30
assert all(
    f >= op + gap
    for f, op, gap in zip(clinical[-3:], os_times[-3:], [24, 12, 24], strict=True)
)
assert [sum(y >= x for y in os_times) for x in deaths] == [4, 3]
assert surv[4, 3] == F(1, 2) and deaths[-1] == 30 and max(os_times) >= 120
# Rounding only. Five arbitrary withdrawals earlier than 29.6.
rounded = [5, 5, 7, 10, 12, 29.6, 29.7, 29.8, 30, 60, 156]
assert round(median(rounded)) == 30 and [
    sum(y >= x for y in rounded) for x in (29.8, 30)
] == [4, 3]
# TrObs. x counts extra people with multiple other organs and neither lung nor bone.
# Remaining columns are LB only, L+other, B+other and all three.
solutions = []
for x in range(20):
    for lb in range(9):
        for triple in range(9):
            lo, bo = 18 - lb - triple, 8 - lb - triple
            if min(lo, bo) < 0:
                continue
            if x + lb + lo + bo + triple == 19 and x + lo + bo + triple == 16:
                solutions.append((x, lb, lo, bo, triple))
assert solutions == [(0, 3, 11, 1, 4), (1, 3, 10, 0, 5)]
for x, lb, lo, bo, triple in solutions:
    assert {
        m for m in range(4) if m <= lb + triple and 3 - m <= 36 - lb - triple
    } == set(range(4))


# Chiusole. Lung-only, bone-only, other-only, LB, LO, BO, LBO.
def allocations(L, O):
    for lb in range(5):
        for bo in range(5 - lb):
            for t in range(5 - lb - bo):
                lo = L + 4 + O - 26 - lb - bo - 2 * t
                counts = (
                    L - lb - lo - t,
                    4 - lb - bo - t,
                    O - lo - bo - t,
                    lb,
                    lo,
                    bo,
                    t,
                )
                if min(counts) >= 0 and sum(counts) == 26:
                    yield counts


prose = [r for r in allocations(22, 12) if r[0] == 10]
tab = list(allocations(23, 14))
assert {r[5] + r[6] for r in prose} == {0}
assert {r[3] + r[6] for r in prose} == set(range(5))
assert {r[3] + r[6] for r in tab} == set(range(1, 5))
screen = csvrows("screen.csv")
receipts = json.loads((base / "sources.json").read_text())
assert len({r[0] for r in screen}) == len(screen) == 39
assert all(receipts[r[0]]["status"] == 200 for r in screen)
print(
    "Site counts agree. TrObs allocations:",
    solutions,
    "Italian OS risk sets (4,3) or (2,).",
)
if len(sys.argv) == 1:
    sys.exit()
from lxml import etree, html

raw = Path(sys.argv[1])


def text(e):
    return " ".join("".join(e.itertext()).split())


def chunk(k):
    xml = (raw / k).exists()
    key = k if xml else k + "html"
    return ((etree if xml else html).parse(str(raw / key)), xml)


bone = re.compile(
    r"(?<![a-z])(?:bones?|osseous|bony|spinal|vertebr[a-z]*|sacrum|sacral|skeletal|osteo(?:blastic|lytic)|skull|femur|ribs?|iliac|tibia)(?![a-z])",
    re.IGNORECASE,
)
emc = re.compile(
    r"(?<![a-z])(?:emc|emcs|extra.?skeletal|nr4a3|myxoid chondrosarcoma|chondrosarcoma,? myxoid|EMCS)(?![a-z])",
    re.IGNORECASE,
)


def pars(t, x):
    return t.xpath(
        "//body//p[not(ancestor::table-wrap)]|//table-wrap//tr|//fig/caption"
        if x
        else '//article//p[not(ancestor::table or ancestor::section[@id="reference-list1"])]|//article//tr|//article//figcaption'
    )


def texts(p):
    return " ".join(" ".join(p.itertext()).split())


for k, r in receipts.items():
    if r.get("sha256"):
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"]
for key, i, *expected in screen:
    t, x = chunk(key.removesuffix("html"))
    ps = [texts(e) for e in pars(t, x)]
    b = {j for j, z in enumerate(ps) if bone.search(z)}
    l = {j for j, z in enumerate(ps) if re.search(r"lung|pulmon", z, re.IGNORECASE)}
    e = {j for j, z in enumerate(ps) if emc.search(z)}
    assert [len(ps), len(b), len(l), len(e), len(b & l), len(b & e)] == list(
        map(int, expected)
    )
t, x = chunk("PMC3879193")
source = []
for tr in t.xpath("//table-wrap")[1].xpath(".//tr"):
    c = [text(x) for x in tr.findall("td")]
    if c:
        assert c[3:5] == ["EMC", "yes"]
        source.append([c[0], *c[5:]])
assert source == italy
body = texts(t.find("body"))
for s in [
    "after the first cycle due to toxicity",
    "Median OS was 30 months",
    "median follow-up of 30 months",
    "2 patients dead",
    "24/12/24 months",
    "complete surgery were censored at the time of surgery",
    "NR4A2 rearrangement",
]:
    assert s in body, s
pdf = subprocess.check_output(
    ["pdftotext", "-layout", str(raw / "paper"), "-"], text=True
)
for s in [
    "lung, bone, liver, soft tissue",
    "Median OS was 30 months",
    "median follow-up of 30 months",
    "2 patients dead",
    "24/12/24 months",
    "NR4A2 rearrangement",
]:
    assert s in pdf, s
assert json.loads((raw / "update").read_text())["message"]["total-results"] == 0
assert not etree.parse(str(raw / "pm")).xpath("//CommentsCorrections")
for k, markers in {
    "PMC9780071": [
        "Metastatic 35",
        "Lung metastases 22",
        "Bone metastases 10",
        "Other metastases 26",
        "Four patients had only lung metastases, while two and ten patients had single-organ bone and other metastases",
        "(EMC) 3",
    ],
    "PMC7308468": [
        "Lung 23",
        "Bone 4",
        "Other 14",
        "lung (22 patients)",
        "12 patients presented metastases in other sites",
    ],
    "PMC7286446": [
        "Lung, n (%) 43 (65.2) 25 (67.6)",
        "Bone, n (%) 16 (24.2) 11 (29.7)",
    ],
    "PMC4946242": ["27 % decrease in sum of diameters", "target lesions in lung"],
}.items():
    content = texts(chunk(k)[0].getroot())
    for q in markers:
        assert q in content, q
print("Source hashes, body screen, PDF and site counts checked")
