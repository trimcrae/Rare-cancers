"""Test published margins and attribution limits, with optional cache checks."""

import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent


def table(name):
    with (base / (name + ".csv")).open() as f:
        return list(csv.reader(f))[1:]


data = table("counts")


def values(k, a, b):
    return [
        [int(s) for s in z[3:] if s] for z in data if z[0] == k and a <= int(z[1]) <= b
    ]


def col(k, a, b):
    return [sum(v) for v in zip(*values(k, a, b), strict=True)]


def one(k, a, b):
    return [v[0] for v in values(k, a, b)]


n = one("t1", 29, 30)
assert n == one("t5", 27, 28) == col("t2", 7, 9) == [37, 45]
assert col("t2", 14, 15) == n and col("t6", 15, 17) == [13, 32]
assert col("t3", 2, 5) == [35, 42]
gaps = [s - x for s, x in zip(n, col("t3", 2, 5), strict=True)]
assert gaps == values("t3", 5, 5)[0] == [2, 3]
assert one("t1", 13, 15) == [13, 46, 23] and one("t5", 12, 14) == [47, 13, 22]
assert sum(one("t1", 21, 24)) == 81
assert [sum(x) for x in values("t2", 7, 9)] == one("t5", 16, 18)[::-1] == [34, 28, 20]
assert values("t6", 8, 10) == [[7, 13], [5, 10], [1, 9]]
assert one("t5", 3, 4)[0] > sum(n) // 2 and one("t1", 3, 3) == [60]
# Construct 107 people as 84 lung, 23 others. Let x be lung plus bone.
for x in range(10):
    lung = set(range(84))
    bone = set(range(x)) | set(range(84, 93 - x))
    liver = set(range(93 - x, 104 - x))
    other = set(range(104 - x, 107)) | set(range(15 - x))
    assert len(lung | bone | liver | other) == 69 + 38
    assert list(map(len, [lung, bone, liver, other, lung & bone])) == [84, 9, 11, 18, x]
assert 24 + 38 != 64
ci = table("cinii")
assert len({r[0] for r in ci}) == len(ci) == 188
assert sum("n5" in r[3].split() for r in ci) == 7
cites = table("citing")
assert len(cites) == 14 and sum(bool(x[2]) for x in cites) == 10
print("CiNii 188, citing papers 14, response gaps", gaps, "elderly lung-bone range 0–9")
if len(sys.argv) == 1:
    sys.exit()
from lxml import etree, html

raw = Path(sys.argv[1])


def read(k):
    return json.loads((raw / k).read_text())


def text(x):
    return " ".join("".join(x.itertext()).split())


for k, d in json.loads((base / "sources.json").read_text()).items():
    if "sha256" in d:
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == d["sha256"]
for i in range(14):
    key = "n" + str(i)
    assert {r[0]: r[1] for r in ci if key in r[3].split()} == {
        z["@id"]: z["title"] for z in read(key)["items"]
    }
assert read("n0")["items"][0]["@id"] == read("n6")["items"][0]["@id"]
assert all(
    read("r" + str(i) + str(j))["hits"]["total"] == 0
    for i in range(4)
    for j in range(2)
)
assert read("mie2")["hits"]["total"] == 0
assert {r["id"] for r in read("mie0")["hits"]["hits"]} == {12324, 12325}
for key in ["t1", "t2", "t3", "t5", "t6"]:
    doc = html.parse(str(raw / key))
    for k, i, cat, u, v in data:
        if k != key:
            continue
        cells = [text(x) for x in doc.xpath("//main//tr")[int(i)].xpath("td|th")]
        assert cells[: 3 if v else 2] == ([cat, u, v] if v else [cat, u])
assert not etree.parse(str(raw / "pubmed")).xpath("//CommentsCorrections")
assert read("upd")["message"]["total-results"] == 0
assert {x["id"] for x in read("cited")["citationList"]["citation"]} == {
    x[0] for x in cites
}
for row in cites:
    if row[2]:
        d = etree.parse(str(raw / row[2]))
        assert any(
            "s10585-019-09980-3" in text(x) or "31209624" in text(x)
            for x in d.xpath("//ref")
        )
d = etree.parse(str(raw / "PMC13256064"))
p = text(d.find("body"))
assert (
    "24 had unresectable STS alone, 69 had distant metastasis alone, and 38 had both"
    in p
)
assert (
    "primary site involved64lung metastasis84liver metastasis11bone metastasis9other metastases18"
    in text(d.xpath("//table-wrap")[0])
)
print("Raw hashes, cohort counts, references and table margins checked")
author = {
    x.findtext("given-names") + " " + x.findtext("surname")
    for x in d.xpath("//article-meta//contrib/name")
}
assert len(author & set(read("n0")["items"][0]["dc:creator"])) == 9
assert "upon reasonable request" in text(d.getroot())
review = text(etree.parse(str(raw / "PMC9014307")).find("body"))
assert "A partial response was seen in one myxofibrosarcoma." in review
