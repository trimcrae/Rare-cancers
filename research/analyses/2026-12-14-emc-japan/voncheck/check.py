"""Recount reported durations offline. An optional directory supplies original files."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "../../2026-12-13-emc-trials/mixed/durations.csv"
with DATA.open(encoding="utf-8") as f:
    rows = [(r["diagnosis"].lower(), int(r["months"])) for r in csv.DictReader(f)]
emc = "extraskeletal myxoid chondrosarcoma"
assert [m for d, m in rows if d == emc] == [15]
assert [m for d, m in rows if d == "chondrosarcoma"] == [12]
stable = [3, 5, 5, 1, 2, 1, 1, 7, 5]
long = [0, 2, 0, 0, 1, 1, 1, 2, 4]
assert sum(stable) == 30 and sum(long) == 11
assert all(a <= b for a, b in zip(long, stable))
assert min(m for d, m in rows) == 6
for group, expected in [
    (rows, (13, 9)),
    ([(d, m) for d, m in rows if m > 6], (11, 7)),
    (dict(rows).items(), (11, 8)),
]:
    assert (len(group), sum("sarcoma" in d for d, m in group)) == expected
    assert (emc, 15) in group
print(
    "Table 4 gives 11. The list has 13 durations (9 sarcoma), 11 above 6 months (7 sarcoma)."
)


def verify(cache):
    raw = {}
    for name, info in json.loads((HERE / "sources.json").read_text()).items():
        b = (cache / name).read_bytes()
        assert hashlib.sha256(b).hexdigest() == info["sha256"], name
        raw[name] = b.decode()
    doc = ET.fromstring(raw["pmc.xml"])
    text = " ".join("".join(doc.itertext()).split())
    assert (
        "Thirty patients had stable disease, and 11 had stable disease for ≥6 months"
        in text
    )
    assert "(RECIST) [19] after every two cycles and at treatment termination" in text
    assert "Of the nine patients with sarcoma" in text and "ET-743-USA-2" in text
    listed = text.split("lasting ≥6 months in 11 patients: ")[1].split(". All but")[0]
    pairs = re.findall(r"([^,()]+) \(([\d and]+) months\)", listed)
    assert [
        (d.strip().lower().removeprefix("and "), int(m))
        for d, ms in pairs
        for m in ms.split(" and ")
    ] == rows
    table = re.sub("<[^>]+>", " ", raw["springer.html"])
    table = " ".join(table.split())
    for label, nums, total in [
        ("Stable disease", stable, "30 (61)"),
        ("≥6 months", long, "11 (22)"),
    ]:
        assert " ".join([label, *map(str, nums), total]) in table
    abstract = json.loads(raw["doc06.json"])["message"]
    hits = json.loads(raw["crplus4.json"])["message"]["items"]
    assert abstract["DOI"] in {h["DOI"] for h in hits}
    for phrase in ["31 pts", "2 pts with sarcoma (20 + and 10 + months)", "8+ months"]:
        assert phrase in abstract["abstract"]
    assert "chondrosarcoma" not in abstract["abstract"].lower()
    for k in range(3):
        assert json.loads(raw[f"ct{k}.json"])["totalCount"] == 0
    studies = json.loads(raw["ct3.json"])["studies"]
    assert len(studies) == 6
    assert all(
        s["protocolSection"]["statusModule"]["startDateStruct"]["date"] >= "2008"
        for s in studies
    )
    hits = json.loads(raw["em0.json"])["resultList"]["result"]
    assert [h["pmcid"] for h in hits] == ["PMC4978949"]
    print(
        "Verified original files, published counts, 2006 abstract and search results."
    )


if len(sys.argv) == 2:
    verify(Path(sys.argv[1]))
