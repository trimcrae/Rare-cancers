"""With lxml, verify cached public site, correction search and adjacent review passages."""

import hashlib
import json
import sys
from pathlib import Path

i = Path(__file__).with_name("challenge.json")
meta = json.loads(i.read_text())
if not __debug__:
    raise RuntimeError("Run without -O")
if len(sys.argv) == 1:
    assert len(meta) == 9 and all(
        x["status"] == 200 and len(x["sha256"]) == 64 for x in meta.values()
    )
    print("Nine source receipts for the separate publisher and update check.")
    raise SystemExit()
from lxml import etree, html

root = Path(sys.argv[1])


def read(k):
    b = (root / k).read_bytes()
    assert hashlib.sha256(b).hexdigest() == meta[k]["sha256"]
    return b


def obj(k):
    return json.loads(read(k))


assert b"Document is current" in read("crossmark")
assert obj("refmatch")["message"]["total-results"] == 0
assert not obj("crossref")["message"].get("relation")
assert not obj("pm4")["resultList"]["result"][0].get("commentCorrectionList")
assert not etree.fromstring(read("pubmed")).findall(".//CommentsCorrections")
ids = set().union(
    *(set(obj(k)["esearchresult"]["idlist"]) for k in ["recheck", "checkerr"])
)
pub = etree.fromstring(read("all"))
assert (
    set(pub.xpath("./PubmedArticle/MedlineCitation/PMID/text()"))
    == ids
    == {"41895355", "41294677", "41055792", "38259711", "34216030", "29390404"}
)
assert set(pub.xpath(".//CommentsCorrections/PMID/text()")) == {
    "38111543",
    "31020999",
    "29381948",
}
d = html.fromstring(read("publisher"))
paragraphs = [
    " ".join(p.text_content().split())
    for p in d.xpath("//p")
    if "adductor magnus" in p.text_content()
]
a, b = paragraphs
assert (len(a), len(b)) == (2986, 4439)
assert (
    a.replace("Qiu et al. (2014)", "Takagawa et al. (2022)")
    .replace("T7-T9", "T7–T9")
    .replace("T6-T8", "T6–T8")
    == b[:2991]
)
if len(sys.argv) > 2:
    xml = etree.parse(sys.argv[2])
    assert paragraphs == [
        " ".join("".join(p.itertext()).split())
        for p in xml.xpath("//body//p")
        if "adductor magnus" in "".join(p.itertext())
    ]
print("Publisher repetition and targeted update searches verified.")
