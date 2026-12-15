"""Check procedure counts, conditional bounds and source tables for Spałek et al."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from itertools import accumulate
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O")
with (root / "indications.csv").open() as f:
    data = {name: list(map(int, rest)) for name, *rest in list(csv.reader(f))[1:]}
meta = json.loads((root / "sources.json").read_text())
totals = [sum(x) for x in zip(*data.values(), strict=True)]
assert totals == [233, 141, 233, 133, 2, 17, 12, 65, 137, 2, 0, 10, 7]
assert sum(totals[-4:]) == 19
assert 13 + 60 + 11 == data["Oligometastases"][0]
assert sum(totals[4:9]) == 233 and totals[4] + totals[8] == 139
assert totals[5] + totals[7] == 82


distribution = {1: 88, 2: 31, 3: 15, 4: 3, 6: 2, 7: 2}
capacities = [k for k, n in distribution.items() for _ in range(n)]
assert len(capacities) == 141 and sum(capacities) == 233


def min_recipients(nonlung):
    minima = []
    for k in distribution:
        if k < nonlung:
            continue
        v = capacities.copy()
        v[v.index(k)] -= nonlung
        minima.append(
            next(
                i
                for i, n in enumerate(accumulate(sorted(v, reverse=True)), 1)
                if n >= totals[3]
            )
        )
    return min(minima)


assert min_recipients(0) == 47 and min_recipients(5) == 49
assert min(totals[3], len(capacities)) == 133


def possible(a, use_failures):
    # Allocate the five S5 categories across lung versus non-lung procedures.
    _, _, size, lung, na, cr, pd, pr, sd, lp, ls, ep, es = a
    assert na + cr + pd + pr + sd == size and 0 <= lung <= size
    if not use_failures:
        lp = ls = ep = es = 0
    counts = set()
    for response in range(cr + pr + 1):
        for missing in range(na + 1):
            for progress in range(lp, pd - ep + 1):
                stable = lung - response - missing - progress
                if ls <= stable <= sd - es:
                    counts.add(response)
    return counts


def combine(use_failures):
    counts = {0}
    for a in data.values():
        counts = {v + w for v in counts for w in possible(a, use_failures)}
    return counts


assert combine(False) == set(range(18, 78))
assert combine(True) == set(range(24, 78))
for a in data.values():
    assert a[6] == a[9] + a[11]
assert data["Oligoprogression"][11] > data["Oligometastases"][6]
print(
    "Spałek: two lung failures among 133 procedures. S5 permits 18–77 lung responses, or 24–77 with S3. No subtype-specific rate."
)
if len(sys.argv) < 2:
    sys.exit()

import openpyxl

raw = Path(sys.argv[1])
for k, r in meta.items():
    if "sha256" in r:
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"]


def text(e):
    return " ".join("".join(e.itertext()).split())


xml = ET.parse(raw / "PMC8848098")
pdf = " ".join(
    subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "PMC8848098pdf"), "-"], text=True
    )
    .replace("\x07", "")
    .split()
)
for t in [
    "Extraskeletal myxoid chondrosarcoma 2 (1.4)",
    "Chondrosarcoma 5 (3.5)",
    "Oligometastasesa 84 (36.1)",
    "Oligoprogression 127 (54.5)",
    "Lungs 133 (57.1)",
    "Stable disease 139 (59.7)",
]:
    assert t in pdf, t
assert "myxoid liposarcoma" in text(xml.find(".//fig"))
body = text(xml.find("body"))
for s in [
    "Local progression occurred after 19 SRTs in 15 patients",
    "After 82 SRTs (35.2%)",
    "between 2010 and 2021",
    "within 3 months were classified as a single SRT cycle",
    "RECIST 1.1",
]:
    assert s in body, s
tables = [
    [[text(cell) for cell in tr] for tr in table.findall(".//tr")]
    for table in xml.findall(".//table-wrap")
]


def get(t, i):
    return int(tables[t - 1][i][-1].split()[0])


assert tables[0][23][1] == "Extraskeletal myxoid chondrosarcoma" and get(1, 23) == 2
assert tables[0][30][1] == "Chondrosarcoma" and get(1, 30) == 5
assert get(1, 12) == sum(get(1, i) for i in range(13, 27)) == 117
assert get(1, 27) == sum(get(1, i) for i in range(28, 32)) == 24
assert {int(tables[1][i][1]): get(2, i) for i in range(11, 17)} == distribution
assert sum(int(tables[1][i][1]) * get(2, i) for i in range(11, 17)) == 233
assert [get(2, i) for i in (19, 18, 20)] == [a[0] for a in data.values()]
assert get(2, 21) == 133 and sum(get(2, i) for i in range(22, 26)) == 100
assert [get(2, i) for i in range(43, 47)] == [100, 5, 112, 16]
assert [get(2, i) for i in range(47, 51)] == [139, 65, 17, 12]


def files(i):
    return raw / next(n for n in links if n.split("-")[2] == str(i))


links = {x.get("{http://www.w3.org/1999/xlink}href") for x in xml.findall(".//media")}
assert (
    len(links) == 13
    and links == {files(i).name for i in range(1, 14)}
    and links.issubset(meta)
)


def sheet(i):
    return list(openpyxl.load_workbook(files(i)).active.values)


for i in (10, 12):
    with ZipFile(files(i)) as z:
        t = text(ET.fromstring(z.read("word/document.xml")))
    assert not re.search(r"chondrosarcoma|\bEMC\b", t, re.IGNORECASE)
    if i == 12:
        assert "multivariate" in t and "pulmonary0.12 (0.03-0.56, p=0.007)" in t
for i in (9, 11, 13):
    for sh in openpyxl.load_workbook(files(i)):
        assert not re.search(
            "extraskeletal|myxoid|\\bEMC\\b", str(list(sh.values)), re.IGNORECASE
        )
assert [
    sum(v for row in s.values for v in row if isinstance(v, int))
    for s in openpyxl.load_workbook(files(9))
] == [113, 5, 15]
s3 = sheet(11)[2:21]
assert max(Counter(r[0] for r in s3 if r[3] != "Lungs").values()) == 5
assert len(s3) == 19 and len({r[0] for r in s3}) == 15
assert [(r[1], r[15]) for r in s3 if r[3] == "Lungs"] == [
    ("Chondrosarcoma", "PD"),
    ("Undifferentiated pleomorphic sarcoma", "PD"),
]
assert {r[2] for r in s3} == {
    "oligoprogression",
    "oligometastases",
    "local recurrence",
    "unresectable primary",
    "postoperative (R2 surgery)",
}
s5 = sheet(13)
assert [s5[k - 1][1] for k in [25, 44, 45, 46, 47, 48]] == [
    "Lungs",
    "no data",
    "CR",
    "PD",
    "PR",
    "SD",
]
for j, (label, a) in enumerate(data.items(), 3):
    assert s5[1][j] == f"{label} (n={a[2]})"
    assert [int(s5[k - 1][j].split()[0]) for k in [25, 44, 45, 46, 47, 48]] == a[3:9]
    assert sum(int(s5[k - 1][j].split()[0]) for k in range(22, 27)) == a[2]
    counts = Counter(
        (r[3] == "Lungs", r[15])
        for r in s3
        if (r[2] if r[2].startswith("oligo") else "localized disease") == label.lower()
    )
    assert [
        counts[(is_lung, cat)] for is_lung in [True, False] for cat in ["PD", "SD"]
    ] == a[9:]
trial = json.loads((raw / "trial").read_text())
assert (
    trial["protocolSection"]["identificationModule"]
    == meta["trial"]["identificationModule"]
)
assert not trial["hasResults"] and trial["protocolSection"]["designModule"][
    "enrollmentInfo"
] == {"count": 200, "type": "ESTIMATED"}
assert json.loads((raw / "updates").read_text())["message"]["total-results"] == 0
print(
    "Source digests, original PDF/XML, table supplements and trial checked. Figure readings are visual."
)
