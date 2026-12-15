"""Bologna surgery checks. Add the response-cache folder for source and PDF verification."""

import csv
import hashlib
import json
import sys
from itertools import accumulate
from pathlib import Path
from statistics import mean, stdev

base = Path(__file__).resolve().parent


def read(name):
    with (base / (name + ".csv")).open() as f:
        return list(csv.reader(f))[1:]


dots = [list(map(int, r)) for r in read("diagram")]
a = [row[2] for row in dots]
b = [row[3] for row in dots]
assert len(dots) == 170 - 30 - 22 - 12 - 35 == 71
assert (sum(a), sum(b)) == (139, 21)
assert [x for x in dots if x[2] == 0] == [[4, 6, 0, 1]]
assert sum(y > 0 for y in b) == 12
assert round(mean(a), 3) == 1.958 and round(stdev(a), 3) == 1.808
assert (sum(sorted(a)[:5]), sum(sorted(a)[-5:])) == (4, 37)
assert len([x for x in a if x == 1]) >= 5
margins = read("margin")
m = {int(i): list(map(int, r)) for i, label, *r in margins}


def total(ids):
    return [sum(v) for v in zip(*(m[i] for i in ids), strict=True)]


assert m[1] == total([20, 21]) == total(range(35, 39)) == [160, 139, 21]
assert m[21][1:] == [34, 11]
assert round(100 * m[21][1] / 139, 1) == 24.5
assert round(100 * m[21][2] / 21, 1) == 52.4
assert total(range(8, 14)) == [160, 141, 21]
assert m[8][0] - m[8][2] == 96
assert round(100 * 96 / 139, 1) == 69.1
assert total([44, 45]) == [146, 128, 18]


def bounds(n, m, k):
    return (max(0, k + m - n), min(k, m))


assert bounds(139, 95, 66) == (22, 66)
assert bounds(139, 95, 66 + 28) == (50, 94)
assert bounds(139, 33, 9) == (0, 9)


def least(n):
    return next(
        i for i, v in enumerate(accumulate(sorted(a, reverse=True)), 1) if v >= n
    )


print(
    "Surgery: 71 diagrams, 70 with red, one blue only. Patient lower limits if figure accurate:",
    least(22),
    least(50),
)
assert len(read("screen")) == 22
if len(sys.argv) == 1:
    sys.exit()
from figure import counts
from lxml import etree

raw = Path(sys.argv[1])


def txt(x):
    return " ".join("".join(x.itertext()).split())


for key, meta in json.loads((base / "sources.json").read_text()).items():
    if "sha256" in meta:
        assert hashlib.sha256((raw / key).read_bytes()).hexdigest() == meta["sha256"]
pdf = (raw / "tetpdf").read_bytes()
for t, shift in [(160, -2), (170, -1), (180, 0), (190, 1), (200, 2)]:
    assert counts(pdf, t, shift) == dots
d = etree.parse(str(raw / "PMC7230600"))
t1 = d.xpath('//table-wrap[label="Table 1"]')[0].xpath(".//tr")
assert sum(int(txt(x[2]).split()[0]) for x in t1[7:27]) == 71
assert "Myxoid Chondrosarcoma5 (7.0)" in txt(t1[10])
assert "All patients had at least 1 malignant nodule" in txt(d.find("body"))
assert "3.2 ± 1.8" in txt(d.find("body"))
t2 = d.xpath('//table-wrap[label="Table 2"]')[0].xpath(".//tr")
for i, label, *r in margins:
    tr = t2[int(i)]
    assert [txt(tr[0]), *[txt(x).split()[0] for x in tr[1:4]]] == [label, *r]
s = etree.parse(str(raw / "PMC11544818"))
assert "Extra-skeletal Myxoid Chondrosarcoma5" in txt(
    s.xpath('//table-wrap[label="Table 2"]')[0]
)
assert "Pre-SBRT surgery, n patients 52" in txt(
    s.xpath('//table-wrap[label="Table 1"]')[0]
)


def articles(key):
    return {
        a.findtext("MedlineCitation/PMID"): a
        for a in etree.parse(str(raw / key)).findall("PubmedArticle")
    }


papers = articles("pub")


def names(k):
    return {
        (x.findtext("LastName"), x.findtext("Initials"))
        for x in papers[k].xpath(".//AuthorList/Author")
    }


assert len(names("32340113") & names("33639455")) == 10
assert len(names("32340113") & names("39518034")) == 3
assert "From June 1988 to July 2019, 164 patients" in txt(
    papers["33639455"].find(".//Abstract")
)
assert set(articles("matches")) == {x[0] for x in read("screen")}
assert not papers["32340113"].xpath(".//CommentsCorrections")
assert json.loads((raw / "updates").read_text())["message"]["total-results"] == 0
print("Source, PDF extraction and overlap checks passed")
