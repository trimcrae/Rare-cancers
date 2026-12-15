"""Check the table, figure transcriptions and accessible primary records."""

import csv
import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path

root = Path(__file__).resolve().parent


def read(name):
    return json.loads((root / name).read_bytes())


tab = list(csv.reader((root / "table.csv").open()))[1:]
main = tab[:-1]
assert len(main) == 13 and len({x[1] for x in main}) == 13
assert [sum(int(x[i]) for x in main) for i in (2, 3, 4)] == [550, 940, 512]
sizes = [sum(bool(x[i]) for x in tab) for i in range(5, 10)]
assert sizes == [13, 12, 14, 11, 11]
assert [sum(int(x[3]) for x in main if x[i]) for i in (5, 6)] == [940, 831]
assert [sum(int(x[4]) for x in main if x[i]) for i in (8, 9)] == [478, 444]
assert [x[0] for x in tab if x[7] and float(x[7]) > 0] == [
    "Lee",
    "Soyfer",
    "Lindsay",
    "Asha",
]
assert 512 - 18 == 494 and 494 - 50 == 444 and 550 - 52 + 15 == 513
reports = read("reports.json")
assert set(reports[0]["authors"]) <= set(reports[2]["authors"])
for i in [0, 2, 4]:
    assert set(reports[i + 1]["authors"]) <= set(reports[i]["authors"])


def fits(n, k, p):
    return abs(100 * k - p * n) * 2 <= n


assert [k for k in range(51) if fits(50, k, 16)] == [8]
groups = [(10, 25), (24, 20), (16, 14)]
for n, p in groups:
    assert not any(fits(n, k, p) for k in range(n + 1))
cases = [
    [(m, k) for m in range(1, n + 1) for k in range(m + 1) if fits(m, k, p)]
    for n, p in groups
]
solutions = [v for v in product(*cases) if sum(x[1] for x in v) == 8]
assert solutions == [((8, 2), (20, 4), (14, 2))]
print(
    "Displayed rows",
    sizes,
    "Treated subtotal 512. Asha subset possibilities for 8 events:",
    solutions,
)
if len(sys.argv) < 2:
    sys.exit()
import numpy as np
from lxml import etree, html
from PIL import Image

raw = Path(sys.argv[1])
for k, d in read("sources.json").items():
    if "sha256" in d:
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == d["sha256"]


def js(k):
    return json.loads((raw / k).read_bytes())


med = etree.parse(str(raw / "med")).xpath("//PubmedArticle")
assert [a.findtext(".//PMID") for a in med] == ["27111504", "32588468", "36914598"]
names = [
    {(s.findtext("LastName"), s.findtext("Initials")) for s in a.xpath(".//Author")}
    for a in med
]
assert len(names[0]) == 11 and names[0] < names[1]


def abstract(a):
    return " ".join(" ".join(a.xpath(".//AbstractText//text()")).split())


assert "2011 to 2015" in abstract(med[0]) and "2011 to 2016" in abstract(med[1])
assert all("0.5-8.1" in abstract(a) for a in med[:2])
assert not any("myxoid" in abstract(a).lower() for a in med)
for i in range(3):
    for j, prefix in enumerate(("cr", "mcr")):
        m = js(prefix + str(i))["message"]
        assert reports[2 * i + j] == {
            "doi": m["DOI"],
            "title": m["title"][0],
            "year": m["published"]["date-parts"][0][0],
            "authors": [a["family"] for a in m["author"]],
        }
    assert not js("oa" + str(i))["open_access"]["is_oa"]
    assert js(["update0r", "update1", "update2"][i])["message"]["total-results"] == 0
for s in [abstract(med[2]), js("cr2")["message"]["abstract"]]:
    assert "16% of patients overall, including 25%, 20%, and 14%" in s
    assert all("n=" + str(n) in s for n, p in groups)
doc = html.parse(str(raw / "pmc121"))
data = [
    [" ".join(y.text_content().split()) for y in r.xpath("./td")]
    for r in doc.xpath('//*[@id="T1"]//tr[td]')
]
papers = {
    r.findtext(".//PMID"): r
    for r in etree.parse(str(raw / "allmed")).xpath("//PubmedArticle")
}
for row, c in zip(main, data, strict=True):
    assert row[0] in c[0] and row[0] == papers[row[1]].findtext(".//Author/LastName")
    assert re.match(r"(\d+)\s*\((\d+)\)", c[1]).groups() == tuple(row[2:4])
assert "14 patients treated with SABR" in data[-1][1]
assert "Fifteen patients underwent SBRT to 74 lesions" in abstract(papers["21277105"])
assert "82% at two years" in abstract(papers["29808081"])
assert "63.3%" in data[8][8]
assert "No patients experienced grade 3" in data[10][-1]
assert all(re.search(r"Chondrosarcoma\s*3 patients", data[i][4]) for i in [9, 10])
assert "217 patients" in abstract(etree.parse(str(raw / "gut")))
for i, n in enumerate(sizes, 1):
    key = f"rsbrt-9-587-g00{i}.jpg"
    assert doc.xpath(f'//*[@id="F{i}"]//img')[0].get("src").endswith(key)
    a = np.asarray(Image.open(raw / key).convert("L"))
    y = np.where((a[:, int(0.82 * a.shape[1]) :] < 135).sum(axis=1) >= 3)[0]
    runs = np.split(y, np.where(np.diff(y) > 1)[0] + 1)
    assert sum(len(r) >= 4 and r[0] > 60 for r in runs) == n + 1
print(
    "Verified raw files, table denominators and label row counts. Figure values require visual review."
)
