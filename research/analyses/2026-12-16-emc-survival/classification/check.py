"""Replay published counts and, optionally, inspect the source archive."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

base = Path(__file__).resolve().parent
d = json.loads((base / "sources.json").read_text())
a = "10.1007/s00428-021-03160-z"
b = "10.5858/arpa.2020-0336-oa"
rows = list(csv.DictReader((base / "checks.csv").open()))
assert [r["id"] for r in rows] == [f"classification-{i:02}" for i in range(1, 19)]
assert [r["report"] for r in rows] == [a] * 14 + [b] * 4
assert {r["stream"] for r in rows if r["status"] == "conflict_as_printed"} == {
    "mixed_context"
}
assert 95 / 10 == 9.5 and 7 * 12 == 84 and 87 - 84 == 3 and 48 < 5 * 12 < 87
assert 2 + 1 + 1 == 4
citations = [3, 3, 9, 10]
assert len(set(citations)) == 3
assert 147 - 142 == 5 and 62 + 2 == 64
assert round(6400 / 142, 2) == 45.07 and round(6200 / 142, 2) == 43.66
assert set(d["reports"]) == {a, b}
for k in ("doi95", "pan-old.pdf", "pan.pdf", "pan.xml"):
    assert "403" in d["files"][k]["error"]
print("18 rows. Two reports. No direct EMC outcome assigned.")
if len(sys.argv) == 1:
    sys.exit()
root = Path(sys.argv[1])
for k, v in d["files"].items():
    if "sha256" in v:
        f = (root / k).read_bytes()
        assert hashlib.sha256(f).hexdigest() == v["sha256"] and len(f) == v["bytes"], k


def xml(key):
    return ET.parse(root / key)


def norm(e):
    return " ".join("".join(e.itertext()).split())


def body(key):
    return norm(xml(key).find(".//body"))


papers = xml("pm-xml").findall("PubmedArticle")
for paper, doi, pid, n in zip(
    papers, [a, b], ["34331570", "33147323"], ["32", "95"], strict=True
):
    assert paper.findtext("MedlineCitation/PMID") == pid
    assert paper.findtext('.//ArticleIdList/ArticleId[@IdType="doi"]').lower() == doi
    assert not paper.findall(".//CommentsCorrections")
    c = json.loads((root / f"cr{n}").read_text())["message"]
    assert c["DOI"].lower() == doi and not c.get("update-to") and not c.get("relation")
t = norm(papers[1].find(".//Abstract"))
for pattern in ["147 patients", "64 of 142", "45%", "62 cases", "2 cases", "NR4A3"]:
    assert pattern in t
assert not re.search(r"chondrosarcoma|\bEMC\b", t, re.IGNORECASE)
case = xml("case.xml")
assert case.findtext('.//article-id[@pub-id-type="doi"]') == a
t = body("case.xml")
for phrase in [
    "87 months",
    "48 months",
    "60 Gy",
    "95 × 50 × 40",
    "primarily diagnosed as EMC",
    "a case of BRS",
    "gene rearrangements was not available",
    "three fusions",
    "four fusions",
    "[3, 3, 9, 10]",
]:
    assert phrase in t, phrase
assert t.count("DDTI3") == 3 and "DDIT3" in t and t.count("ZC3H7B-BCOR") == 2
g = xml("gene")
assert g.findtext('.//str[@name="symbol"]') == "DDIT3"
assert "CHOP" in [e.text for e in g.findall('.//arr[@name="alias_symbol"]/str')]
assert xml("ddti").find("result").get("numFound") == "0"
assert "KMT2D-BCOR" in body("ref9")
assert not re.search("KMT2D|MLL2", body("ref11"))
assert all(q in body("ref11") for q in ["MAML3", "ZC3H7B"])
media = case.findall(".//media")
assert len(media) == 3
for i, m in enumerate(media, 1):
    file = f"s{i}.pptx"
    assert d["files"][file]["url"].endswith(m.get("{http://www.w3.org/1999/xlink}href"))
    with ZipFile(root / file) as z:
        assert (
            "ppt/media/image1.png" in z.namelist()
            and "ppt/slides/slide1.xml" in z.namelist()
        )
x = xml("c10026688")
r = x.findall(".//table-wrap")[1].findall(".//tr")[4]
assert (
    "RGAG1" in norm(r)
    and "NED (84)" in norm(r)
    and r.find(".//xref").get("rid") == "R41"
)
assert "Vasella" in norm(x.find('.//ref[@id="R41"]'))
assert "RGAG1" in body("c9913298")
for k, n in [("32", 2), ("95", 6)]:
    linked = xml("pmc-cites" + k).findall(".//Link/Id")
    assert len(linked) == n
    for e in linked:
        name = "c" + e.text
        if name == "c7943209":
            text = (root / (name + "-html")).read_text()
            assert 'href="#R51"' in text and b in text.lower()
        else:
            text = body(name)
            assert (
                "Vasella" in norm(xml(name).find(".//ref-list"))
                if k == "32"
                else "Dermawan" in norm(xml(name).find(".//ref-list"))
            )
        assert not re.search("DDTI3|NR4A3|chondrosarcoma", text, re.IGNORECASE)
print("Receipt hashes and selected report, supplement and citation checks passed.")
