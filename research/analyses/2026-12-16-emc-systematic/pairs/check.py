"""Audit explicit percentage pairs and candidate median-landmark co-mentions."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "search"))
from blind import items
from fractioncheck import pairs
from testfind import candidate

here = Path(__file__).resolve().parent


def read(p):
    return list(csv.DictReader((here / p).open()))


records = [r for r in read("../search/records.csv") if r["route"] == "PubMed"]
times = read("survival.csv")
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    tests = []
    flags = []
    for n, (pmid, title, a) in enumerate(items(raw.parents[1] / "search/raw"), 1):
        assert records[n - 1]["pmid"] == pmid
        s = title + " " + a
        if candidate(s):
            flags.append(str(n))
        for start, end, num, den, pct, label in pairs(s):
            tests.append(
                {
                    "rank": str(n),
                    "pmid": pmid,
                    "start": str(start),
                    "end": str(end),
                    "numerator": num,
                    "denominator": den,
                    "percent": pct,
                    "result": label,
                }
            )
    assert flags == [r["rank"] for r in times]
    if "--create" in sys.argv:
        with (here / "pairs.csv").open("w") as out:
            w = csv.DictWriter(out, fieldnames=list(tests[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(tests)
    assert tests == read("pairs.csv")
    for k, m in json.loads((here / "sources.json").read_text()).items():
        if m.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"]
    xml = ET.parse(raw / "PMC7237692")
    article = " ".join("".join(xml.getroot().itertext()).split())
    for q in [
        "11/33 (39.3%)",
        "28 patients ceased apatinib",
        "17/28 (60.7%)",
        "11 (39.3%) because of severe toxicity or deterioration",
        "3/33 (9.1%)",
        "6/33 (18.2%)",
    ]:
        assert q in article, q
    assert "11 out of 16 (68.9%)" in (raw / "imaging").read_text()
    for file in ("imgcorr", "recheck"):
        if file in json.loads((here / "sources.json").read_text()):
            assert (
                json.loads((raw / file).read_bytes())["message"]["total-results"] == 0
            )
data = read("pairs.csv")
assert len(data) == 54 and len(times) == 31
for r in data:
    assert records[int(r["rank"]) - 1]["pmid"] == r["pmid"]
    assert (
        pairs(f"{r['numerator']}/{r['denominator']} ({r['percent']}%)")[0][-1]
        == r["result"]
    )
assert [r["rank"] for r in data if r["result"] == "outside"] == [
    "42",
    "136",
    "152",
    "152",
    "152",
    "206",
    "278",
    "282",
]
assert [d for d in range(11, 41) if round(1100 / d, 1) == 39.3] == [28]
assert 17 + 11 == 28 and 14 + 6 + 8 == 28 and round(1100 / 16, 2) == 68.75
for t, s, m in [(60, 51.8, 61), (6, 100, 12.5), (4, 65, 5.2), (6, 40, 5.2)]:
    assert (t < m) == (s > 50)
print(
    len(data),
    "pair matches in",
    len({r["pmid"] for r in data}),
    "records and",
    len(times),
    "median candidates",
)
