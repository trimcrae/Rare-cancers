"""Offline packet checks. Optional raw replay uses openpyxl, pdftotext and SciPy."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
manifest = json.loads((here / "sources.json").read_text())
items = manifest["items"]
ids = ["38573684", "39594770"]
assert (
    sorted(manifest["identifiers"])
    == ids
    == (here / "plan.txt").read_text().splitlines()[-2:]
)


def load(name, header, size):
    with (here / name).open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == header.split()
        rows = list(reader)
    assert len(rows) == size and all(None not in r and all(r.values()) for r in rows)
    return rows


checks = load(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
    25,
)
coverage = load("coverage.csv", "record area locator assessment outcome", 13)
for n, r in enumerate(checks, 1):
    assert r["id"] == r["root"] == f"sw27-{n:02}"
    assert r["report"] == "pmid:" + ids[int(n > 11)]
for pm in ids:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + pm} == {
        "text",
        "results",
        "figures",
        "tables",
        "supplements",
        "linked sources",
    }
for k, v in items.items():
    assert v["status"] == 200 and v["url"].startswith("https://")
    assert len(v["sha256"]) == 64 and v["bytes"] > 0
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        blob = (raw / k).read_bytes()
        assert (
            len(blob) == v["bytes"] and hashlib.sha256(blob).hexdigest() == v["sha256"]
        )
assert 87 + 96 == 183 == 186 - 3 and round(18300 / 197) == 93
assert 316 - 4 == 209 + 40 + 63 == 288 + 24 == 312
assert round(1100 / 24) == 46 and round(1100 / 312) == 4
if len(sys.argv) > 1:
    from openpyxl import load_workbook
    from scipy.stats import ttest_ind

    def sheet(i):
        book = load_workbook(
            next(raw.glob(f"ccr*suppts{i}.xlsx")), read_only=True, data_only=True
        )
        return {
            n: [str(c or "").strip() if c != 0 else "0" for c in row]
            for n, row in enumerate(book.active.values, 1)
        }

    s2, s4, s5, s6, s7 = map(sheet, [2, 4, 5, 6, 7])

    def cases(data):
        return {int(r[0]): r for r in data.values() if r[0].isdigit()}

    early = cases(s4)
    calls = cases(s5)
    assert len(cases(s2)) == 163 and len(early) == 197 and max(early) == 213
    assert Counter(r[6] for r in early.values()) == {
        "III": 96,
        "II": 87,
        "I": 11,
        "0": 3,
    }
    assert Counter(r[7] for r in early.values()) == {"no": 183, "yes": 13, "X": 1}
    fusion = {i for i, r in early.items() if "fusion" in r[4].lower()}
    assert (
        len(fusion) == len(calls) == 30
        and fusion - calls.keys() == {206}
        and calls.keys() - fusion == {20}
    )
    assert [i for i, r in calls.items() if "::" not in r[2] + r[3]] == [20]
    assert {i for i, r in early.items() if "EMCS" in r} == {44, 107}
    for i, p, t in [(44, "TFG", 1.765), (107, "EWSR1", 1.182)]:
        assert cases(s2)[i][3:5] == ["1", "III"]
        assert early[i][4:12] == [
            "fusion",
            "Complex",
            "III",
            "no",
            "EMCS",
            "",
            "",
            "yes",
        ]
        assert round(float(early[i][13]), 3) == t
        assert calls[i][2:4] == [p + "::NR4A3"] * 2
        assert cases(s7)[i][1:] == ["EMCS", "No", ""]
    assert sum(r[6] == "NR4A3" for r in s6.values()) == 8
    with zipfile.ZipFile(raw / "sup14") as z:
        pdf = z.read("cancers-3276678-supplementary.pdf")
    text = subprocess.check_output(
        ["pdftotext", "-layout", "-", "-"], input=pdf
    ).decode()
    assert [
        len(x.split()) for x in text.split("Supplementary Table S2")[0].split("\f")
    ] == [339, 344, 106]
    rows = {
        int(k): (int(age), gender, other)
        for k, age, gender, other in re.findall(
            r"^\s*(\d+)\s+(\d+)\s+(Man|n)\s+(.*)$", text, re.MULTILINE
        )
    }
    assert len(rows) == 312 and len(rows.keys() & early.keys()) == 188
    assert [rows[k][:2] for k in [44, 107, 263]] == [(49, "n"), (80, "n"), (36, "n")]
    assert [
        int(i)
        for i in re.findall(
            r"Extraskeletal\s+Woma\s+myx(?:io|oi)d.*?\n\s*(\d+)\s+\d+\s+n\s+chondrosarcoma\s+soft tissue\s+Y\s+High",
            text,
        )
    ] == [44, 107, 263]
    doc = ET.parse(raw / "p14")
    assert [len(doc.findall(".//" + t)) for t in ["table", "fig", "ref"]] == [2, 4, 51]
    table = doc.findall(".//table")[0]
    group = {
        int(tr[0].text): ["".join(x.itertext()).strip() for x in tr]
        for tr in table.findall("tbody/tr")
    }
    assert len(group) == 24 and not group.keys() & {44, 107, 263}
    assert group[63][2].startswith("SDHA,") and "SDHA," in group[63][-1]
    assert sum(v[-1].startswith(("Deletion", "SNV")) for v in group.values()) == 11
    assert sum(v[3] == "Clinical action" for v in group.values()) == 16
    assert sum(v[-2] == "Yes" for v in group.values()) == 10
    groups = [[v for i, v in rows.items() if (i in group) == b] for b in [False, True]]
    assert [sum(v[1] == "n" for v in g) for g in groups] == [152, 13]
    assert [sum(bool(re.search(r"\bY\b", v[2])) for v in g) for g in groups] == [
        192,
        17,
    ]
    ages = [[v[0] for v in g] for g in groups]
    assert [round(sum(a) / len(a), 2) for a in ages] == [59.51, 56.38]
    assert round(ttest_ind(*ages).pvalue, 3) == 0.392
print(len(checks), len(coverage), len(items))
