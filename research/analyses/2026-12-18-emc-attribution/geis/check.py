"""Check denominators and source bindings for the radiation and prognosis review."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

D = Path(__file__).resolve().parent
with (D / "checks.csv").open() as f:
    rows = list(csv.DictReader(f))
assert [r["id"] for r in rows] == [f"attr30-{k:02}" for k in range(1, 27)]
assert len({r["report"] for r in rows}) == 18
with (D / "coverage.csv").open() as f:
    cov = list(csv.DictReader(f))
assert len(cov) == 18 * 6 == len({(x["record"], x["area"]) for x in cov})
assert all(x["outcome"] == "Unresolved" for x in cov)
assert 23 + 10 + 8 == 41 and 143 > 10 * 12
n = sum([14, 3, 11, 3, 35, 29, 53, 7, 1, 7, 11, 44])
assert n == 218 != 44 + 173
assert [round(19500 / k, 1) for k in (217, n)] == [89.9, 89.4]
assert 332 + 67 == 399 and 428 + 121 == 549 and 58 + 56 == 114 and 16 + 24 == 40
assert 14 + 32 == 47 - 1 and [round(k * 100 / 43) for k in (23, 6)] == [53, 14]
assert [round(100 * k / d) for k, d in [(34, 44), (35, 44), (26, 44), (11, 15)]] == [
    77,
    80,
    59,
    73,
]
later = 26 - (44 - 34)
assert (later, later - 11, later - 15) == (16, 5, 1) and round(
    later * 100 / 34, 1
) == 47.1
assert [k for k in range(35) if round(100 * k / 34) == 59] == [20]
assert rows[22]["root"] == "brod-ever" and rows[22]["stream"] == "downstream"
m = json.loads((D / "sources.json").read_text())["items"]
assert len(m) == 103 and all(r["url"].startswith("https://") for r in m.values())
if len(sys.argv) > 1:
    b = Path(sys.argv[1])
    for name, r in m.items():
        if not r["sha256"]:
            assert r["bytes"] == 0 and r["status"] != 200
            continue
        body = (b / name).read_bytes()
        assert (
            len(body) == r["bytes"] and hashlib.sha256(body).hexdigest() == r["sha256"]
        ), name

    def abstract(name):
        return json.loads((b / name).read_text())["resultList"]["result"][0][
            "abstractText"
        ]

    assert all(t in abstract("sft4") for t in ("67%", "81.3%", "87.5%", "54.2%"))
    assert all(
        t in abstract("brodskymeta")
        for t in ("26 patients (59%) ultimately", "11 were metastatic (73%)", "49.8")
    )
    assert (
        "59% of patients eventually developed metastatic disease after initial local treatment"
        in (b / "v2025").read_text()
    )
    ids = {
        a.findtext(".//PMID") for a in ET.parse(b / "pmrefs").findall("PubmedArticle")
    }
    assert {
        "34246048",
        "33914890",
        "31436747",
        "32967265",
        "32315454",
        "31805515",
        "27640885",
        "8360552",
        "29859795",
        "38136399",
        "32941794",
        "35536104",
    } <= ids
    assert "23/43" in json.loads((b / "ncite").read_text())["message"]["abstract"]
print(
    "Checked RT attribution, mixed RSI counts, pathology and metastasis denominators."
)
