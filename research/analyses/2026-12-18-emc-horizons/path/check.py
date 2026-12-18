"""Offline calculations. Supply the raw source directory for additional checks."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent


def rows(file):
    with (here / file).open() as handle:
        return list(csv.DictReader(handle))


checks = rows("checks.csv")
assert [x["id"] for x in checks] == [f"path29-{i:02}" for i in range(1, 28)]
assert [i for i, x in enumerate(checks, 1) if x["status"] == "conflict_as_printed"] == [
    2,
    11,
    12,
    15,
    23,
    26,
    27,
]
coverage = rows("coverage.csv")
assert len(coverage) == 12
for report in ("PMID:12748252", "PMID:22740963"):
    assert {x["area"] for x in coverage if x["record"] == report} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }

# Table 2 in case order. Last character identifies the last column.
cases = [
    "FMT",
    "FN1",
    "DM1",
    "FN1",
    "MF1",
    "NF1",
    "FF1",
    "DF1",
    "NF1",
    "NNU",
    "FMU",
    "NF2",
    "FN1",
    "FNT",
    "FN1",
    "MF1",
    "FNU",
    "FFX",
    "FNX",
    "MNX",
    "MMX",
    "MMX",
    "MNX",
    "MNX",
    "MNU",
]
assert len(cases) == 25
assert Counter(x[2] for x in cases) == Counter(
    {"1": 11, "2": 1, "T": 2, "U": 4, "X": 7}
)
both = [i for i, x in enumerate(cases, 1) if "N" not in x[:2]]
assert both == [1, 3, 5, 7, 8, 11, 16, 18, 21, 22]
assert sum(cases[i - 1][2] in "12T" for i in both) == 6
assert sum("D" not in cases[i - 1] for i in both) == 8
grades = [sum(x[k] == g for x in cases) for k in (0, 1) for g in "FMD"]
assert grades == [11, 8, 2, 8, 5, 0]
assert [4 * n for n in (sum(grades[:3]), sum(grades[3:]), len(both))] == [84, 52, 40]
controls = [
    [3, 1, 0, 0, 0, 0, 0],
    [3, 0, 0, 0, 0, 0, 0],
    [3, 0, 2, 0, 1, 0, 0],
    [2, 0, 2, 0, 0, 0, 0],
    [2, 0, 2, 0, 1, 0, 0],
    [3, 0, 0, 3, 0, 2, 0],
]
assert sum(x[0] for x in controls) == 16
assert sum(sum(x[1:4]) for x in controls[3:]) == 7
sense = "TTTGGACATCTCTTCAGGCCTGACAATTTCATCTTTGGTCAGAGT"
antisense = "ACTCTGACCAAAGATGAAATTGTCAGGCCTGAAGAGATGTCCAAA"
assert (
    len(sense) == 45
    and sense.translate(str.maketrans("ATGC", "TACG"))[::-1] == antisense
)
assert 4 * 12 + 7 == 55 and 16 + 4 == 20
assert [100 * n / 50 for n in (29, 9, 6)] == [58, 18, 12]
assert [round(100 * n / d) for n, d in ((40, 83), (35, 76))] == [48, 46]
assert round(1400 / 603, 2) == 2.32

items = json.loads((here / "sources.json").read_text())["items"]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, meta in items.items():
        data = (raw / key).read_bytes()
        assert hashlib.sha256(data).hexdigest() == meta["sha256"], key

    def read(key):
        return (raw / key).read_text()

    def cells(key):
        return re.findall(r"<td[^>]*><p>(.*?)</p>", read(key))

    a = cells("h1")
    assert [[int(x) for x in a[i + 1 : i + 8]] for i in range(0, len(a), 8)] == [
        [25] + grades
    ] + controls
    b = cells("h2")
    labels = {
        "EWS-CHN type 1": "1",
        "EWS-CHN type 2": "2",
        "TAF2N-CHN": "T",
        "Not detected": "U",
        "Not examined": "X",
    }
    assert [
        b[i + 1][0] + b[i + 2][0] + labels[b[i + 3]] for i in range(0, len(b), 4)
    ] == cases
    assert "2/3&lt; positive" in read("h1")
    assert "32 cases of squamous cell carcinoma" in read("h20")
    assert "".join(read("seq").splitlines()[1:])[240:285] == sense
    assert all("t(9;17)(q22;q1" + k + ")" in read("yweb") for k in "12")
    assert "Ten EMCs from nine patients" in read("shtml")
    pm = {
        x.findtext("PMID"): x
        for f in items
        if f.startswith("pm")
        for x in ET.parse(raw / f).iter("MedlineCitation")
    }
    for p in ("12748252", "22740963"):
        assert not pm[p].findall(".//CommentsCorrections")
    for name in ("ycr", "hcr"):
        msg = json.loads(read(name))["message"]
        assert not msg.get("update-to") and not msg.get("updated-by")
    assert pm["4261659"].findall(".//Author")[1].findtext("LastName") == "Shiraki"
    assert pm["10537274"].findall(".//Author")[2].findtext("Initials") == "LG"
    assert pm["7635565"].findtext(".//MedlinePgn") == "398-402"
    assert pm["1451062"].findtext(".//MedlinePgn") == "2827-30"
    for p, phrase in (
        ("8539235", "not clear at present"),
        ("8634690", "six of eight"),
        ("10366145", "90%, 70%, and 60%"),
        ("7270148", "603 cases"),
    ):
        assert phrase in pm[p].findtext(".//AbstractText")
print("Verified 27 check records and calculations for two reports.")
