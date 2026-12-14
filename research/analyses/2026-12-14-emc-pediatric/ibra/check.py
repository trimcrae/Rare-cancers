"""Audit case matching in PubMed sets and the linked Malaysian journal archives."""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urljoin
from xml.etree import ElementTree as ET

data = json.loads(Path(__file__).with_name("sources.json").read_text())
sets = {k: set(v["ids"]) for k, v in data.items() if "ids" in v}
for k, v in [("site", "siterecords"), ("team", "teamrecords"), ("eca", "altids")]:
    assert sets[k] == set(data[v]["titles"])
assert len(sets["site"]) == 9 and len(sets["team"]) == 36
assert sets["site"] & sets["team"] == sets["equery"] == {"25550031"}
assert len(set.union(*sets.values())) == 45
issues = [k for k in data if re.fullmatch(r"mj[op]arch\d{1,2}", k)]
proceedings = [k for k in data if re.fullmatch(r"mjparch\d+pdf\d+", k)]
assert len(issues) == 34 and len(proceedings) == 10
print(
    "45 unique PubMed records, one shared by the author and regional searches. 34 issue pages and 10 proceedings PDFs."
)
if len(sys.argv) == 1:
    raise SystemExit
from lxml import html

cache = Path(sys.argv[1])


def read(k):
    b = (cache / k).read_bytes()
    assert hashlib.sha256(b).hexdigest() == data[k]["sha256"], k
    return b


for k, info in data.items():
    if info.get("http") != 200:
        continue
    raw = read(k)
    if k in sets:
        assert set(json.loads(raw)["esearchresult"]["idlist"]) == sets[k]
    if "titles" in info:
        papers = ET.fromstring(raw).findall(".//PubmedArticle")
        assert info["titles"] == {
            p.findtext(".//PMID"): "".join(p.find(".//ArticleTitle").itertext())
            for p in papers
        }
        for p in papers:
            t = " ".join(
                " ".join(x.itertext())
                for x in p.findall(".//ArticleTitle") + p.findall(".//Abstract")
            )
            if re.search(
                r"myxoid chondrosarcoma|NR4A3|extra.?skeletal", t, re.IGNORECASE
            ):
                assert p.findtext(".//PMID") == "25550031"
assert json.loads(read("uniData"))["data"]["total_count"] == 0
assert "No Results" in html.fromstring(read("uniPub")).text_content()


def links(k):
    for a in html.fromstring(read(k)).xpath("//a[@href]"):
        yield urljoin(data[k]["url"], a.get("href")), a.text_content().strip()


found = {
    url
    for k in ["mjoarch", "mjparch"]
    for url, desc in links(k)
    if re.search("201[1-6]", url + " " + desc)
}
assert found == {data[k]["url"] for k in issues}
pdfs = set()
cases = set()
for k in issues:
    for url, desc in links(k):
        if ".pdf" not in url.lower():
            continue
        if re.search(
            r"abstract|proceeding|\bposter\b", url + " " + desc, re.IGNORECASE
        ):
            pdfs.add(url)
        if re.search(r"chondrosarcoma", desc, re.IGNORECASE):
            cases.add(url)
assert pdfs == {data[k]["url"] for k in proceedings}
assert cases == {v["url"] for k, v in data.items() if k.startswith("check")}


def pdf(k):
    return " ".join(
        subprocess.check_output(["pdftotext", str(cache / k), "-"])
        .decode()
        .lower()
        .split()
    )


for k in proceedings:
    text = pdf(k)
    assert len(text) > 500 and not re.search(
        "chondro.?sarcoma|extra.?skeletal|nr4a3|metastasectomy|lobectomy", text
    )
    if k == "mjparch14pdf1":
        abstract = text.split("p37. right heel")[1].split("p38.")[0]
        assert all(
            term in abstract
            for term in ["clear cell sarcoma", "23-year-old", "right lower lobe"]
        )
for k, age in [("checkmjoarch4", 36), ("checkmjoarch7", 40), ("checkmjoarch8", 62)]:
    assert re.search(str(age) + r"[- ]year[- ]old", pdf(k))
print(
    "Source hashes, PubMed records, local issues, adult cases and conference text checks passed."
)
later = [k for k in data if re.fullmatch(r"mj[op]arch1\d\d", k)]
assert len(later) == 71
hits = {
    url
    for k in later
    for url, desc in links(k)
    if re.search(r"myxoid\s+chondrosarcoma|NR4A3", desc, re.IGNORECASE)
}
print(hits)
assert hits == {data["ankle"]["url"]}
a = pdf("ankle")
for term in [
    "twenty-five-year-old",
    "left ankle",
    "focal positive",
    "33 fractions",
    "20 months",
    "no recurrence",
]:
    assert term in a, term
