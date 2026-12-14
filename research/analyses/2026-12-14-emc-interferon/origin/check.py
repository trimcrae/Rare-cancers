"""Reproduce the bounded citation, query and clinical checks without record linkage."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
meta = json.loads((root / "sources.json").read_text())
with (root / "terms.csv").open() as f:
    reader = csv.reader(f)
    next(reader)
    flags = {r[0]: r[1:] for r in reader}
with (root / "screen.csv").open() as f:
    records = {r["pmid"]: r for r in csv.DictReader(f)}


def ids(k):
    return {i for i, r in records.items() if k in r["queries"].split()}


def matched(i):
    return {k for k, r in flags.items() if r[i] == "1"}


q = ["q0", "q1", "add0", "add1", "comp0", "comp1", "comp2"]
assert [len(ids(k)) for k in q + ["ep", "oc"]] == [14, 50, 2, 50, 9, 17, 4, 10, 17]
assert len(set.union(*(ids(k) for k in q[:4]))) == 85
assert len(set.union(*(ids(k) for k in q[4:]))) == 25
assert (
    len(records) == 119
    and sum(bool(r["primary_full_route"]) for r in records.values()) == 27
)
assert {"34381680", "35812465"} <= ids("comp0") & ids("comp1")
assert "34381680" in ids("q1") - ids("add1")
assert "35812465" in ids("add1") - ids("q1")
a, b, c, d = [matched(i) for i in range(4)]
assert (
    a <= b
    and len(flags) == 385
    and list(map(len, [a, b, c, d, d - b, c - b - d])) == [171, 213, 359, 21, 11, 161]
)
assert "PMC8339337" in c & d - b and "PMC9263521" in a & c - d
assert len((c | d) - b) == 172

print(
    "119 records across mapped searches. 172 extra PMC hits. Reciprocal omissions in the two phrase searches."
)
if len(sys.argv) == 1:
    raise SystemExit
import pymupdf
from lxml import etree

raw = Path(sys.argv[1])
for k, v in meta.items():
    if "sha256" in v:
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k


def obj(k):
    return json.loads((raw / k).read_text())


def xml(k):
    return etree.parse(str(raw / k))


def norm(s):
    return " ".join(s.split())


def text(e):
    return norm("".join(e.itertext())) if e is not None else ""


def result(k):
    s = obj(k)["esearchresult"]
    assert int(s["count"]) == len(s["idlist"])
    return set(s["idlist"])


for k in q:
    assert result(k) == ids(k)
for i in range(4):
    assert {"PMC" + s for s in result("test" + str(i))} == matched(i)
assert ids("ep") == {m["id"] for m in obj("ep")["citationList"]["citation"]}
assert ids("oc") == set(
    re.findall(r"pmid:(\d+)", " ".join(o["citing"] for o in obj("oc")))
)
assert len(obj("oc")) == 19
arts = {
    a.findtext("./MedlineCitation/PMID"): a
    for k in ["a0", "b0", "c0", "co"]
    for a in xml(k).xpath("/PubmedArticleSet/PubmedArticle")
}
assert set(arts) == set(records)
for i, r in records.items():
    a = arts[i]
    assert r["title"] == text(a.find(".//ArticleTitle"))
    assert bool(int(r["abstract_in_record"])) == bool(text(a.find(".//Abstract")))
    if r["primary_full_route"]:
        assert (
            a.findtext('./PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]')
            == r["primary_full_route"]
        )
assert "10 years and 2 years" in text(arts["3731040"].find(".//Abstract"))
assert obj("sim")["metadata"]["access-restricted-item"] == "true"
for k in ["PMC8339337", "PMC9263521", "PMC10726336"]:
    assert len(re.findall("<Key>", (raw / ("files" + k)).read_text())) == (
        10 if k == "PMC10726336" else 7
    )
    with pymupdf.open(raw / (k + "-" + k + ".1.pdf"), filetype="pdf") as pdf:
        pages = [norm(p.get_text()) for p in pdf]
    if k == "PMC8339337":
        assert "remission" in pages[0] and "stable lung nodules" in pages[2]
    if k == "PMC9263521":
        assert "stable lung lesions" in pages[0] and "2 months" in pages[0]
    if k == "PMC10726336":
        assert "4-months" in pages[1] and "29 months" in pages[2]
x, y = [xml(k) for k in ["PMC8339337", "PMC9263521"]]


def byline(d):
    return set(d.xpath("//front//contrib/name/surname/text()"))


assert byline(x).isdisjoint(byline(y))
for doc in [x, y]:
    assert "Hamad Medical Corporation" in text(doc.find(".//article-meta"))
    body = text(doc.find(".//body")).lower()
    for s in [
        "acute pancreatitis",
        "ewsr1",
        "pazopanib",
        "stable lung",
        "partial metabolic response",
        "spongiosum",
    ]:
        assert s in body, s
assert "failed to detect any specific gene fusions" in text(y.find(".//body"))
assert "70 months" in text(xml("PMC7492874").find(".//body"))
hip = text(xml("PMC10726336").find(".//body"))
for s in [
    "marginal increase",
    "remained unchanged",
    "stable pulmonary disease",
    "5-, 12- and 18 months",
    "29 months postsurgery",
    "2 cm low attenuation lesion in the right groin",
]:
    assert s in hip, s
print(
    "Verified search sets, source hashes, titles, follow-up intervals and site-specific wording."
)
