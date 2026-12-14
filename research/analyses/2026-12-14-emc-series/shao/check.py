"""Check limits on inference and verify the archived preview and meeting reports."""

import base64
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

src = json.loads(Path(__file__).with_name("sources.json").read_text())
assert sum([16, 3, 3, 1, 1]) == 24
remaining = 40 - 24 - 8 - 4 - 2
assert [(s, remaining - s) for s in range(1, remaining)] == [(1, 1)]
# Every possible site of the lone adolescent leaves a valid allocation of 39 adults.
sites = [24, 8, 4, 2, 1, 1]
for i in range(len(sites)):
    counts = [n - int(i == j) for j, n in enumerate(sites)]
    assert min(counts) >= 0 and sum(counts) == 39
assert 44 - 26 == 18
print(
    "Two residual sites. All six site groups remain possible for the adolescent. Conditional 18 months between the two reported landmarks."
)
if len(sys.argv) < 2:
    raise SystemExit
from lxml import html

root = Path(sys.argv[1])


def read(k):
    b = (root / k).read_bytes()
    assert hashlib.sha256(b).hexdigest() == src[k]["sha256"], k
    return b


def norm(v):
    return " ".join(v.split())


for k, r in src.items():
    if "sha256" in r:
        read(k)
b = read("preview")
cdx = json.loads(read("w2"))[1]
assert cdx[1] in src["preview"]["url"] and cdx[2] in src["preview"]["url"]
assert base64.b32encode(hashlib.sha1(b).digest()).decode() == cdx[5]
page = html.fromstring(b.decode("utf8"))
sect = {n.get("id"): norm(n.text_content()) for n in page.xpath("//section[@id]")}
assert "3 affiliated hospitals from 2006 to 2014" in sect["s0010"]
for phrase in [
    "from 16 to 72 years",
    "16 (40%) were in the thigh",
    "3 cases each in the groin and buttock",
    "1 case each in the knee and foot",
    "Eight tumors arose in the upper limb",
    "4 in the trunk",
    "2 in the head and neck",
]:
    assert phrase in sect["s0020"], phrase
assert "All patients except 1 were adults" in sect["s0040"]
pm = ET.fromstring(read("pm"))
assert "Apart from an adolescent" in pm.findtext(".//AbstractText")
assert "sacrococcygeal region, and perineum" in pm.findtext(".//AbstractText")
ages = {"Adolescent", "Child", "Infant", "Child, Preschool", "Infant, Newborn"}
assert not {t.text for t in pm.findall(".//DescriptorName")} & ages
refs = json.loads(read("cross"))["message"]["reference"]
assert len(refs) == 58 and refs[21]["author"] == "Han"
assert "mesenchymal" in refs[19]["article-title"]
assert json.loads(read("figsh")) == [] and not json.loads(read("da"))["data"]
papers = {
    r.findtext(".//PMID"): r
    for k in ["pubarticle", "addpub", "dmp"]
    for r in ET.fromstring(read(k)).findall("PubmedArticle")
}
assert "15-year-old" in papers["22315646"].findtext(".//AbstractText")
assert "mesenchymal" in papers["25838713"].findtext(".//ArticleTitle")
for n, term in enumerate(
    [
        "pulmonary nodules",
        "Loss",
        "Agaram",
        "1/1 EMC",
        "TAF15-NR4A3",
        "extraskeletal myxoid chondrosarcoma",
    ],
    25,
):
    t = norm(
        subprocess.check_output(
            ["pdftotext", "-raw", str(root / f"exact{n}"), "-"]
        ).decode()
    )
    assert term in t, (n, term)
    if n == 25:
        for word in [
            "Four of 128",
            "metastasectomy of pulmonary nodules and is currently disease free",
            "Lung mets, 26 mo",
            "DOD 61 mo",
        ]:
            assert word in t, word
a = papers["23588370"].findtext(".//AbstractText")
assert "26 and 74 months and are alive with disease at 44 and 74 months" in a
assert "36 months and died of disease at 61 months" in a
print("Preview digest, PubMed sources, Crossref entries and six meeting PDFs verified.")
