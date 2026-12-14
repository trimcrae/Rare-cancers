"""Check diagnostic groups, source statements and the paired clinical reports."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
meta = json.loads((ROOT / "sources.json").read_text())
with (ROOT / "screen.csv").open() as f:
    rows = list(csv.DictReader(f))
ids = [a["pmid"] for a in rows]
assert len(ids) == len(set(ids)) == 24
assert ids == list(meta["hits"]["records"])
assert set(ids) - set(meta["children"]["hits"]) == {"30709441"}
assert len(meta["children"]["hits"]) == 33
assert all(r["status"] in ["E", "U", "A", "P"] for r in rows)
assert "adolescent female" in meta["hits"]["records"]["22804337"]
print("24 PubMed and 33 Europe PMC results, 23 shared.")
if len(sys.argv) == 1:
    raise SystemExit


def raw(k):
    b = (Path(sys.argv[1]) / k).read_bytes()
    assert hashlib.sha256(b).hexdigest() == meta[k]["sha256"], k
    return b


def flat(e):
    return " ".join("".join(e.itertext()).split())


def paper(k):
    return ET.fromstring(raw(k))


def table(k, n):
    t = paper(k).findall(".//table-wrap")[n - 1]
    return [[flat(td) for td in r] for r in t.findall(".//tr")]


import pymupdf


def page(k, n):
    with pymupdf.open(stream=raw(k), filetype="pdf") as d:
        return " ".join(d[n - 1].get_text().split())


assert "M/15" in page("ibrahim", 3)
assert "adolescent female" in page("ibrahim", 4)
assert "adolescent female" in json.loads(raw("boydC"))["message"]["title"][0]
pub = {a.findtext(".//PMID"): a for a in paper("hits").findall("PubmedArticle")}
assert list(pub) == ids
assert "15-year-old female" in flat(pub["22804337"].find(".//Abstract"))
assert "nonmetastatic" in flat(pub["30776935"].find(".//Abstract"))
assert "Apart from an adolescent" in flat(pub["27402218"].find(".//Abstract"))
for text in (page("rhpdf", 4), flat(paper("PMC12285907").find("body"))):
    assert "upper lobe of the right lung" in text
    assert (
        text.index("9 mm")
        < text.index("completed chemotherapy")
        < text.index("relapsed locally sixteen months")
        < text.index("lost to follow-up")
    )
assert "NR4A3 rearrangement was not evaluated" in page("rhpdf", 5)
assert "not investigated NR4A3" in flat(paper("PMC6485760"))
data = table("PMC3371325", 2)
assert data[1] == ["MEC"] and data[12] == ["EMC"]
assert [r[0] for r in data[2:12] + data[13:] if int(r[1][2:4]) < 18] == ["6", "7", "8"]
assert "lung" in data[9][-1]
mol = table("PMC3371325", 4)
assert mol[7][:3] == ["6", "+", "−"]
ages = [int(r[1].split("/")[0]) for r in table("PMC4015728", 1)[2:]]
assert (len(ages), min(ages), max(ages)) == (26, 33, 81)
assert "plasmacytoid / rhabdoid morphology in half" in flat(paper("PMC4015728"))
print("Boyd, pulmonary history and diagnostic comparator sources verified.")
