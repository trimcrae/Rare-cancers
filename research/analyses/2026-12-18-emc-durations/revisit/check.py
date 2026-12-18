"""Offline validation. Optional raw directory for source replay."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
ids = (here / "plan.txt").read_text().splitlines()[-1].split()
sources = json.loads((here / "sources.json").read_text())
items = sources["items"]


def read(name, cols):
    with (here / name).open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == cols.split()
        rows = list(reader)
        assert all(None not in r and all(r.values()) for r in rows)
        return rows


checks = read(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
coverage = read("coverage.csv", "record area locator assessment outcome")
assert len(checks) == 18 and len(coverage) == 51
assert {r["report"] for r in checks} == {sources["identifiers"][i]["doi"] for i in ids}
for j, r in enumerate(checks, 1):
    assert r["id"] == r["root"] == f"revisitsurg-{j:02}"
    assert r["status"] in ("conditional", "compatible", "unresolved")
for i in ids:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + i} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
assert all(
    r["outcome"] in ("Checked", "Unresolved", "Not applicable") for r in coverage
)
for k, r in items.items():
    assert (
        k == r["key"]
        and r["url"].startswith("https://")
        and len(r["sha256"]) == 64
        and r["checked"]
    )
    if len(sys.argv) > 1:
        b = (Path(sys.argv[1]) / k).read_bytes()
        assert hashlib.sha256(b).hexdigest() == r["sha256"] and len(b) == r["bytes"]
        if k.startswith("PMC"):
            root = ET.fromstring(b)
            i = root.find(".//article-id[@pub-id-type='pmid']").text
            if i in ids:
                expected = [(8, 0), (6, 6), (6, 2), (4, 0), (5, 0)][ids.index(i)]
                assert (
                    tuple(
                        len(root.findall(".//" + tag)) for tag in ("fig", "table-wrap")
                    )
                    == expected
                )
                assert not root.findall(".//supplementary-material")
                text = " ".join(
                    "".join(node.itertext())
                    for tag in ("body", "floats-group")
                    for node in root.findall(tag)
                ).lower()
                assert ("extraskeletal myxoid chondrosarcoma" in text) == (i in ids[:3])

assert 3 - 2 == 1 and 2 / 17 < 0.15 < 3 / 17
for tp, tn, total in [(30, 27, 57), (39, 16, 55), (20, 33, 53), (22, 31, 53)]:
    assert tp + tn == total
    assert [tp + tn - x for x in range(3)] == list(range(total, total - 3, -1))
assert round((52 - 34) * 140 / 240, 1) == 10.5
assert [round((x - 34) * 1.4 / 240 * 59.4) for x in (52, 84)] == [6, 17]
print(len(checks), len(coverage), len(items))
