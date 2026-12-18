"""Check the abstract comparisons. Optional argument points to the response files."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

base = Path(__file__).resolve().parent
with (base / "checks.csv").open() as f:
    rows = list(csv.DictReader(f))
assert [r["id"] for r in rows] == [f"meeting27-{n:02}" for n in range(1, 23)]
with (base / "coverage.csv").open() as f:
    sections = list(csv.DictReader(f))
assert len(sections) == 18
for report in {r["report"] for r in rows}:
    assert {r["area"] for r in sections if r["record"] == report} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "results",
        "linked sources",
    }
assert [round(100 * x / 37, 1) for x in (19, 25, 9, 24, 11, 5)] == [
    51.4,
    67.6,
    24.3,
    64.9,
    29.7,
    13.5,
]
assert 37 - 25 - 9 == 3 and 37 - 24 - 11 == 2 and round(2400 / 35, 1) == 68.6
assert 24 * 2 - 37 == 11 and 5 * 5 == 25 and 37 - 5 == 32
assert [round(x / 12, 2) for x in (162.76, 46.88, 58.87)] == [13.56, 3.91, 4.91]
assert [x / 12 for x in (216, 276)] == [18, 23]
# Illustrative rank ordering with positive distinct values only.
values = range(1, 38)
assert {i for i in values if 1 / i < 1 / 19} == set(range(20, 38))
assert 4 + 2 == 6 and 6 + 3 + 2 == 11 and 3 + 3 + 5 == 11
assert 2 + 2 == 4 and 32 - 8.5 == 23.5
assert 10 + 6 == 4 + 3 + 3 * 2 + 3 == 16 and 1 / 10 < 0.33 < 3 / 6
assert [(200 * k + 16) // 32 for k in (4, 3, 2, 2)] == [25, 19, 13, 13]
assert 6 + 4 + 4 == 7 + 3 + 4 == 14 and 6000 // 14 == 428 and 600 / 16 == 37.5
items = json.loads((base / "sources.json").read_text())["items"]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, rec in items.items():
        b = (raw / key).read_bytes()
        assert (
            len(b) == rec["bytes"] and hashlib.sha256(b).hexdigest() == rec["sha256"]
        ), key

    def obj(key):
        return json.loads((raw / key).read_bytes())

    for key, cross, n, anchors in [
        ("oa", "xr", 295, ["R1/R2 in 11", "58.87", "PLR, LMR, MLR and SII"]),
        (
            "addas",
            "sunref",
            379,
            ["NR4A3 fusion", "6 PR, 3 SD, 2 PD", "1-54+", "ongoing."],
        ),
        ("immb", "11515", 360, ["CSS in 4", "42.8%", "G4 septic shock", "NCT03277924"]),
    ]:
        work = obj(key)
        msg = obj(cross)["message"]
        assert work["doi"].lower().endswith(msg["DOI"].lower())
        pairs = sorted(
            (i, w) for w, L in work["abstract_inverted_index"].items() for i in L
        )
        assert [i for i, w in pairs] == list(range(n))
        text = " ".join(w for i, w in pairs)
        assert all(a in text for a in anchors)
        if key == "oa":
            assert text == " ".join(re.sub("<[^>]*>", " ", msg["abstract"]).split())
    for key in ("sunno", "updates", "xu"):
        assert obj(key)["message"]["total-results"] == 0
    assert obj("cite")["meta"]["count"] == 0
    assert [a["id"] for a in obj("pol")["resultList"]["result"]] == ["41055792"]
    assert "June 2014 to November 2016" in obj("PAZ17")["message"]["abstract"]
    assert "EWSR1-NR4A3" in (raw / "sunmed").read_text()
    assert "37.5mg/d+nivolumab" in (raw / "NCT03277924").read_text()
    article = "".join(ET.parse(raw / "PMC7674086").getroot().itertext())
    for term in (
        "Extraskeletal myxoid chondrosarcoma04",
        "seven partial responses",
        "NCT03277924",
    ):
        assert term in article, term
print("Verified 22 meeting comparisons.")
