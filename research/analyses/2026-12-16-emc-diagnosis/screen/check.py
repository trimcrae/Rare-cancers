"""Verify paired decisions and recover vote inputs without redistributing abstracts."""

import csv
import gzip
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[1]


def folder(end):
    return root / ("2026-12-16-emc-" + end)


def read(f):
    with f.open() as fp:
        return list(csv.DictReader(fp))


p = folder("systematic")
v = read(here / "roster.csv")
dec = read(here / "decisions.csv")
votes = read(here / "votes.csv")
s = json.loads((here / "sources.json").read_text())
strong = re.compile(
    r"(?i)extra[\s-]?skeletal.{0,60}?(?:chondro|myxoid|\bCS\b)|\b(?:H?EMC[-‐–]?SS|EMCS?|EM-CHS|NR4A3|CHN[12]?|TAF15[/:\-]+TEC)\b|myxoid.{0,8}?chondro|chondrosarcoma.{0,10}?myxoid|\b9231\b"
)


def clean(x):
    return " ".join(" ".join(x.itertext()).split()) if x is not None else ""


def digest(f):
    with f.open("rb") as st:
        return hashlib.file_digest(st, "sha256").hexdigest()


def evidence(raw):
    from lxml import etree

    inputs = {}
    for k, r in s["items"].items():
        assert digest(raw / k) == r["sha256"]
        if k.endswith(".xml"):
            for e in ET.parse(raw / k).getroot():
                inputs[(k, "PMID:" + e.findtext(".//PMID"))] = clean(
                    e.find(".//Abstract")
                )
        else:
            with gzip.open(raw / k) as stream:
                data = b""
                while block := stream.read(2**20):
                    *items, data = (data + block).split(b"</article>")
                    val = next((v for v in items if b">PPR762588<" in v), None)
                    if val:
                        e = ET.fromstring(
                            val[val.index(b"<article ") :] + b"</article>"
                        )
                        inputs[(k, v[4]["record"])] = clean(e.find(".//abstract"))
                        break
    blocks = []
    for r in v:
        ab = inputs[r["file"], r["record"]]
        assert bool(ab) == (r["abstract"] == "yes")
        blocks.append(f"\n{r['rank']}. {r['title']}\n{ab}\n")
    assert (
        hashlib.sha256("".join(blocks).encode()).hexdigest() == s["reader_input_sha256"]
    )
    pinned = {
        r["key"]: r for r in read(p / "bodies/sources.csv") if r["status"] == "200"
    }
    index = {r["record"]: r["pmcid"] for r in read(p / "inventory.csv")}
    for r in dec:
        key = index.get(r["record"])
        assert (key in pinned) == bool(r["body"])
        if key not in pinned:
            continue
        assert r["body"] == key and digest(raw / key) == pinned[key]["sha256"]
        b = etree.parse(str(raw / key)).find(".//body")
        text = " ".join("".join(b.itertext()).split()) if b is not None else ""
        assert len(strong.findall(text)) == int(r["hits"])


previous = {
    r["record"] for r in read(folder("recurrence") / "screen/crosswalk.csv")
} | {
    r["record"]
    for r in read(folder("survival") / "screen/roster.csv")
    if r["stratum"] not in ["addition", "recheck"]
}
extra = [
    r
    for r in read(folder("survival") / "additions/records.csv")
    if r["disposition"] != "existing_alias"
]
queue = [
    r for r in read(p / "metadata/linked.csv") if "PMID:" + r["pmid"] not in previous
]
assert len(queue) == 1529 and len(extra) == 8
assert len(v) == len(dec) == len({r["record"] for r in v}) == 368
assert len(votes) == 736 and sum(r["abstract"] == "yes" for r in v) == 356
assert set(s["identifiers"]) == {r["record"] for r in v}
for i, (r, d, a) in enumerate(zip(v, dec, extra + queue[:360], strict=True)):
    assert r["title"] == a["title"] and r["record"] == d["record"] == (
        a.get("record") or "PMID:" + a["pmid"]
    )
    assert r["rank"] == d["rank"] == str(i + 1)
    pair = [w for w in votes if w["rank"] == r["rank"]]
    assert [w["reader"] for w in pair] == [
        ["eleven", "methyl"],
        ["language", "model"],
        ["maintenance", "cranial"],
    ][i % 3]
    assert d["code_pair"] == "".join(w["code"] for w in pair) and d[
        "material_pair"
    ] == "".join(w["material"] for w in pair)
    assert d["route"] and d["rationale"]
assert Counter(d["code_pair"] for d in dec) == {
    "UU": 183,
    "DD": 165,
    "DU": 6,
    "UD": 11,
    "UL": 2,
    "LL": 1,
}
assert Counter(d["material_pair"] for d in dec) == {
    "NN": 245,
    "??": 87,
    "N?": 18,
    "?N": 17,
    "MM": 1,
}
assert (
    sum(len(set(d["material_pair"])) + len(set(d["code_pair"])) > 2 for d in dec) == 51
)
assert sum(bool(r["body"]) for r in dec) == 308
assert sum(int(r["hits"] or 0) > 0 for r in dec) == 224
assert sum(int(r["hits"] or 0) > 0 and r["code_pair"] == "DD" for r in dec) == 94
assert dec[230]["route"] == "primary"
if len(sys.argv) > 1:
    evidence(Path(sys.argv[1]))
print("Verified 368 pairs and 308 body routes")
