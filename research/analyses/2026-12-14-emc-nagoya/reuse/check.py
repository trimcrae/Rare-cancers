"""Link direct references to citation contexts. No claim of completeness."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

base = Path(__file__).resolve().parent
rows = list(csv.DictReader((base / "screen.csv").open()))
refs = json.loads((base / "sources.json").read_text())
dois = {r["doi"] for r in rows}
ids = {r["PMID"] for r in rows}
assert len(rows) == len(dois) == len(ids) == 14 and "38115234" not in ids
assert sum(r["material"] == "abstract only" for r in rows) == 7
for row in rows:
    for key in ("crossref_key", "article_key"):
        if row[key]:
            assert refs[row[key]]["status"] == 200
    assert row["crossref_key"] or row["article_key"]
print("C-CAT citations: 14 distinct, seven with full text or accepted manuscript")
if len(sys.argv) == 1:
    sys.exit()
raw = Path(sys.argv[1])


def read(k):
    return json.loads((raw / k).read_text())


def text(e):
    return " ".join("".join(e.itertext()).split())


for k, v in refs.items():
    if v.get("sha256"):
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"]
assert read("target")["message"]["is-referenced-by-count"] == 15
ep = {x["id"] for x in read("euro")["citationList"]["citation"]}
ss = {x["citingPaper"]["externalIds"]["DOI"].lower() for x in read("scites")["data"]}
oc = {re.search(r"doi:(\S+)", x["citing"]).group(1).lower() for x in read("open")}
pm = set(read("pmcites")["linksets"][0]["linksetdbs"][0]["links"])
assert (
    len(ep) == 12
    and "38115234" in ep
    and len(ss) == 12
    and len(oc) == 7
    and len(pm) == 5
)
mapping = {r["PMID"]: r["doi"] for r in rows}
assert {mapping[p] for p in (ep | pm) - {"38115234"}} | ss | oc == dois
med = {
    a.findtext("MedlineCitation/PMID"): a
    for k in ("union", "more", "addmed")
    for a in ET.parse(raw / k).findall("PubmedArticle")
}
for row in rows:
    a = med[row["PMID"]]
    assert a.findtext(".//ArticleId[@IdType='doi']").lower() == row["doi"]
    key = row["crossref_key"]
    if key:
        d = read(key)["message"]
        assert d["DOI"].lower() == row["doi"]
        assert any(
            r.get("DOI", "").lower() == "10.1111/cas.16050" for r in d["reference"]
        )
    source = row["article_key"]
    if source.startswith("PMC"):
        paper = ET.parse(raw / source)
        match = [
            r.get("id")
            for r in paper.findall(".//ref")
            if "Mochizuki" in text(r) and "16050" in text(r)
        ]
        assert len(match) == 1, source
        contexts = [
            text(p)
            for p in paper.findall(".//body//p")
            if any(x.get("rid") == match[0] for x in p.findall(".//xref"))
        ]
        assert contexts and all("trabectedin" not in c.lower() for c in contexts)
    if not source:
        abstract = text(a.find(".//Abstract"))
        assert not re.search(
            r"trabectedin|eribulin|pazopanib|extraskeletal", abstract, re.IGNORECASE
        )
for i, item in enumerate(read("ghjson")["file"]):
    if item["access"] == "open":
        assert item["sha256"] == refs["gh" + str(i)]["sha256"]
s = subprocess.check_output(["pdftotext", "-layout", str(raw / "gh0"), "-"], text=True)
main = s.split("66.       Mochizuki")[0]
assert "alterations [66]" in main and "Mochizuki" in s
print("Citing sources, direct references and context checks passed")
