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
assert len(checks) == 15 and len(coverage) == 18
assert {r["report"] for r in checks} == {"pmid:" + i for i in ids}
for j, r in enumerate(checks, 1):
    assert r["id"] == r["root"] == f"observed-{j:02}"
    assert r["status"] in (
        "conflict_as_printed",
        "conditional",
        "compatible",
        "unresolved",
    )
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
        if k in ("PMC3487864", "PMC9330136"):
            article = ET.fromstring(b)
            i = article.find(".//article-id[@pub-id-type='pmid']").text
            assert i in ids
            assert (
                article.find(".//article-id[@pub-id-type='doi']").text
                == sources["identifiers"][i]["doi"]
            )
            assert [
                len(article.findall(".//" + x)) for x in ("fig", "table-wrap", "ref")
            ] == [[7, 0, 20], [5, 1, 36]][ids.index(i)]
        if k in ids:
            assert json.loads(b)["hitCount"] == [18, 0][ids.index(k)]
        if k == "PMC3372920":
            assert "nonsignificant higher frequency" in " ".join(
                ET.fromstring(b).itertext()
            )

from math import comb


# Sun Table 2. Vary paired amplification overlap across its marginal bounds.
def paired(overlap):
    n = 8 + 17 - 2 * overlap
    return 2 * sum(comb(n, j) for j in range(9 - overlap)) / 2**n


assert 40 + 13 + 1 + 1 == 55
assert [round(100 * x / 55) for x in (8, 17)] == [15, 31]
assert paired(8) < 0.05 < paired(0) < 0.53
assert 54 - 34 == 20
print(len(checks), len(coverage), len(items))
