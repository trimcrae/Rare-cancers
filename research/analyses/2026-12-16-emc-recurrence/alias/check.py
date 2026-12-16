"""Keep PubMed retrieval separate from European indexing and cohort eligibility."""

import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
book = json.loads((here / "sources.json").read_text())
item = book["identifiers"]["missing"]
assert "34700853" in item["pubmed_url"]
assert sum([7, 51, 7]) == 65 and round(700 / 65, 1) == 10.8
assert sum([42, 10, 4, 4]) == 60
assert 79 + 5 == 9 + 64 + 11 == 84
if len(sys.argv) > 1:
    root = Path(sys.argv[1])
    for k, m in book["items"].items():
        if "sha256" in m:
            assert hashlib.sha256((root / k).read_bytes()).hexdigest() == m["sha256"]

    def load(key):
        return json.loads((root / key).read_bytes())

    assert len(ET.parse(root / "full").getroot()) == 0
    assert "error" in load("summary")["result"]["34700853"]
    (one,) = load("epmc")["resultList"]["result"]
    records = {r["id"]: r for r in load("family")["resultList"]["result"]}
    assert (
        one["pmid"] == "34700853"
        and one["doi"] == item["doi"] == load("crossref")["message"]["DOI"]
    )
    assert records["34700853"]["abstractText"] == one["abstractText"]
    later = records["39303998"]
    assert later["doi"] == book["identifiers"]["later"]["doi"]
    first = " ".join(one["abstractText"].split())
    for v in [
        "1984 and 2018",
        "65 patients",
        "mixed hyaline and myxoid",
        "42, 65%",
        "10 (15%)",
        "4 (6%) with a hyaline",
        "4 (6%) patients had a mesenchymal",
        "51 patients (78%)",
    ]:
        assert v in first, v
    assert first.count("7 patients (6%)") == 2
    for v in [
        "1981 and 2023",
        "79, 94%",
        "5 (6%)",
        "Nine patients (11%)",
        "64 (76%)",
        "11 patients (13%)",
    ]:
        assert v in later["abstractText"], v
    assert all("extraskeletal" not in r["abstractText"].lower() for r in (one, later))
print("One abstract recovered separately, with no confirmed EMC denominator")
