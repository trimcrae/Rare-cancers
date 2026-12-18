"""Validate claim and section assignments, calculations and optional local receipts."""

import csv
import hashlib
import html
import json
import math
import re
import subprocess
import sys
from pathlib import Path

p = Path(__file__).resolve().parent


def read(k, header):
    with (p / k).open() as f:
        r = csv.DictReader(f)
        assert r.fieldnames == header.split()
        rows = list(r)
        assert all(None not in x and all(x.values()) for x in rows)
        return rows


d = json.loads((p / "sources.json").read_text())
a = read(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
b = read("coverage.csv", "record area locator assessment outcome")
assert len(a) == 49 and len(b) == 42
assert all(
    x["id"] == f"presentation-{i:02}"
    and x["root"].startswith("presentation-")
    and x["status"]
    in ["conditional", "compatible", "unresolved", "conflict_as_printed"]
    for i, x in enumerate(a, 1)
)
assert {x["report"] for x in a} == {v["doi"] for v in d["identifiers"].values()}
for i in d["identifiers"]:
    assert {
        x["area"] for x in b if x["record"] == ("PMID:" + i if i.isdigit() else i)
    } == {"text", "results", "tables", "figures", "supplements", "linked sources"}
assert all(x["outcome"] in ["Checked", "Unresolved", "Not applicable"] for x in b)
assert 27 + 19 - 36 == 10 and 24 + 12 + 7 == 43 and round(400 / 22) == 18
assert [round(100 * x / 373, 1) for x in [19, 16]] == [5.1, 4.3]
assert 61 - (3 + 6 + 1) - (4 + 3) == 28 + 16 == 38 + 4 + 2 == 44
nodes = {1, 2, 3, 4}
pre = {5, 6, 7}
post = {3: 14, 4: 23, 8: 128, 9: 14, 10: 61}
assert (
    len(nodes | pre | post.keys()) == 10
    and len(pre | post.keys()) == 8
    and sorted(post.values())[2] == 23
)
assert [round(100 * x / 34) for x in [6, 18, 10]] == [18, 53, 29]
assert 25 + 5 + 1 + 2 + 2 == 35 and round(2500 / 44) == 57
for t in range(11):
    probs = [
        math.comb(6, x) * math.comb(28, t - x) / math.comb(34, t)
        for x in range(min(t, 6) + 1)
    ]
    assert abs(sum(probs) - 1) < 1e-10
    assert all(round(sum(q for q in probs if q <= v), 3) != 0.035 for v in probs)
assert [round(100 * x / 30) for x in [27, 29, 28]] == [90, 97, 93]
assert round(300 / 27) == 11 and 22 + 27 == 49
for k, r in d["items"].items():
    assert (
        k == r["key"]
        and r["url"].startswith("https://")
        and r["checked"]
        and re.fullmatch("[a-f0-9]{64}", r["sha256"])
    )
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        v = (raw / k).read_bytes()
        assert len(v) == r["bytes"] and hashlib.sha256(v).hexdigest() == r["sha256"], k
if len(sys.argv) > 1:

    def txt(k):
        return " ".join(
            html.unescape(re.sub("<[^>]+>", " ", (raw / k).read_text())).split()
        )

    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "1.pdf"), "-"], text=True
    )
    assert "49 cycles of trabectedin" in pdf and "pazopanib" in pdf
    assert "pazopanib" not in txt("PMC6068795.html").lower() and "19/373" in txt(
        "PMC6068795.html"
    )
    assert "Chondrosarcoma 27 3 (11) 2 0 (0)" in txt("PMC3563793.html")
    assert (
        "128 m" in txt("4_tab2")
        and "6/34" in txt("4_tab3")
        and "ESWR1" in txt("4_fig3")
    )
    assert (raw / "2_supp").read_bytes().startswith(b"%PDF")
    for n in range(1, 7):
        doi = json.loads((raw / f"{n}_cross").read_text())["message"]["DOI"].lower()
        if n < 6:
            result = json.loads((raw / f"{n}_core").read_text())["resultList"][
                "result"
            ][0]
            assert result["doi"].lower() == doi == d["identifiers"][result["id"]]["doi"]
        else:
            assert doi in d["identifiers"]
print(
    len(a),
    "checks,",
    len(b),
    "sections,",
    len(d["items"]),
    "receipts. Raw tested",
    len(sys.argv) > 1,
)
