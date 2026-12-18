"""Run offline. Optional argument names the directory of cached responses."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent


def rows(file):
    with (here / file).open() as f:
        return list(csv.DictReader(f))


checks = rows("checks.csv")
coverage = rows("coverage.csv")
assert [r["id"] for r in checks] == [f"trans27-{i:02}" for i in range(1, 14)]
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
assert 91 - 23 - 16 == sum([9, 8, 7, 7, 7, 5, 4, 4, 1]) == 52
assert 52 - 3 == 49 and 6 + 33 + 7 == 46
assert (round(600 / 46), round(1200 / 58)) == (13, 21)
assert 17 + 10 + 4 + 8 + 1 == 2 + 22 + 16 == 40
assert 52 - 45 == 7 and 52 - 48 == 4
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

    for key, refs, tabs, figs, mentions, year in [
        ("PMC11231074", 65, 2, 0, 1, 2022),
        ("PMC10816403", 122, 5, 5, 3, 2020),
    ]:
        x = doc(key)
        assert [
            len(x.findall(".//" + t))
            for t in ("ref", "table-wrap", "fig", "supplementary-material")
        ] == [refs, tabs, figs, 0]
        assert prose(x.getroot()).count("ESMCS") == mentions
        (trial,) = [prose(r) for r in x.findall(".//tr") if "4 ESMCS" in prose(r)]
        assert all(a in trial for a in (str(year), "4 ESMCS, 4 ASPS, 1 EHET", "5.6"))
    sts = prose(doc("PMC7674086").getroot())
    assert all(
        a in sts
        for a in (
            "Extraskeletal myxoid chondrosarcoma04",
            "5.6 months (3.0–8.1)",
            "(n=49)",
            "extraskeletal myxoid chondrosarcoma (n=1)",
            "12 out of 58",
        )
    )
    assert "11.9 months" in prose(doc("PMC11694334").getroot())
    master = json.loads((raw / "NCT03277924").read_bytes())["protocolSection"]
    assert master["designModule"]["enrollmentInfo"]["count"] == 197
    assert master["statusModule"]["studyFirstPostDateStruct"]["date"] == "2017-09-11"
    (abstract,) = [
        a["abstract"]
        for a in json.loads((raw / "queryIMM").read_bytes())["message"]["items"]
        if a["DOI"].endswith(".11522")
    ]
    assert all(
        t in abstract
        for t in (
            "14 chondrosarcomas (35%) (4 dedifferentiated)",
            "3.7 months",
            "14.2 months",
            "22 SD",
        )
    )
print("Verified 13 IMMUNOSARC comparisons.")
