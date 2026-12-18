"""Run offline. Optional argument names the directory of cached responses."""

import csv
import hashlib
import json
import sys
from itertools import combinations
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent


def rows(file):
    with (here / file).open() as f:
        return list(csv.DictReader(f))


checks = rows("checks.csv")
coverage = rows("coverage.csv")
assert checks[1]["id"] == "lung28-01"
assert [r["id"] for r in checks if r["id"].startswith("drug28")] == [
    f"drug28-{i:02}" for i in range(1, 16)
]
assert len(coverage) == 12
for report in {r["report"] for r in checks}:
    assert {r["area"] for r in coverage if r["record"] == report} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert {r["report"] for r in checks} == {"PMID:30603724", "PMID:36686827"}
assert {r["id"] for r in checks if r["status"] == "conflict_as_printed"} == {
    "drug28-08",
    "drug28-14",
}
# All allocations consistent with the reported margins. No probability model.
pr = {1, 3, 5, 7}
lung = set(range(2, 12))
placements = [set(v) for v in combinations(range(1, 12), 9)]
assert len(placements) == 55
for group, low, high in [(pr, 2, 4), (pr & lung, 1, 3)]:
    assert {len(v & group) for v in placements} == set(range(low, high + 1))
    assert {
        len((v & group) - {solo}) for v in placements for solo in range(1, 12)
    } == set(range(low - 1, high + 1))

assert 6 + 2 + 2 == 10 and 26 - 3 - 1 == 22
assert 50 + 16 + 19 + 7 == 92
assert [
    round(100 * n / d)
    for n, d in [
        (2, 38),
        (6, 38),
        (6, 42),
        (5, 42),
        (6, 41),
        (5, 41),
        (4, 42),
        (1, 42),
        (4, 31),
        (7, 37),
        (19, 29),
        (6, 29),
        (9, 14),
    ]
] == [5, 16, 14, 12, 15, 12, 10, 2, 13, 19, 66, 21, 64]
assert 1 + 3 + 1 + 1 + 2 + 1 == 9
assert sum([4, 8, 10, 10, 10, 10, 5, 10, 10]) == 77
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, meta in json.loads((here / "sources.json").read_text())["items"].items():
        data = (raw / key).read_bytes()
        assert (
            len(data) == meta["bytes"]
            and hashlib.sha256(data).hexdigest() == meta["sha256"]
        ), key

    def doc(key):
        return ET.parse(raw / key)

    def prose(x):
        return " ".join("".join(x.itertext()).split())

    ext = doc("PMC3879193")
    t2, t3 = ext.findall(".//table-wrap")[1:3]
    patients = [[prose(t) for t in row] for row in t2.findall(".//tr")[1:]]
    assert len(patients) == 11 and all(t[4] == "yes" for t in patients)
    assert {int(t[0]) for t in patients if t[8] == "PR"} == pr
    assert {int(t[0]) for t in patients if "lung" in t[7]} == lung
    assert all("," in t[7] for t in patients if t[8] == "PR" and int(t[0]) in lung)
    assert "EWS" not in prose(t3)
    assert "EWS was rearranged in 9 of 11" in prose(ext.getroot())
    x = doc("PMC9853527")
    assert [
        len(x.findall(".//" + k))
        for k in ("ref", "table-wrap", "fig", "supplementary-material")
    ] == [163, 2, 1, 1]
    assert "360 mg/kg" in prose(x.getroot())
    html = (raw / "PMC6286915html").read_text()
    assert "EWSR1-NR4A3" in html and 'id="r78"' in html
    for key, terms in {
        "PMC3879193": ["9 of 11 cases", "NR4A3"],
        "PMC9203519": ["360 mg/kg", "360 mg (flat dose)"],
        "PMC6126546": ["6/42", "5/42", "1·7 months", "2·1 and 4·1 months"],
        "PMC7489365": ["Extraskeletal myxoid chondrosarcoma", "31 of 35"],
        "PMC3620689": ["Mesothelioma, chondrosarcoma"],
    }.items():
        assert all(t in prose(doc(key).getroot()) for t in terms), key
    for k in ("30603724pm", "36686827pm", "35710741pm"):
        assert not doc(k).findall(".//CommentsCorrections")
    for k in ("corr2103", "corr1038", "cr36686827"):
        assert json.loads((raw / k).read_bytes())["message"]["total-results"] == 0
print("Verified 16 additional comparisons for two reviews.")
