"""Verify the constraints offline or check original bytes with a cache path."""

import base64
import csv
import hashlib
import json
import sys
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as et

here = Path(__file__).resolve().parent
with (here / "timeline.csv").open() as handle:
    rows = list(csv.DictReader(handle))
start, end, before, stop, after = rows
m1, m2 = ([int(n) for n in r["landmark"].split("-")] for r in [start, end])
gap = (m2[0] - m1[0]) * 12 + m2[1] - m1[1]
assert gap == 32
# Months only. No unobserved day within those months is assumed.
day_bounds = ((date(*m2, 1) - date(*m1, 31)).days, (date(*m2, 30) - date(*m1, 1)).days)
assert day_bounds == (943, 1002)
assert start["number"] == "2" and start["diameter_mm_each"] == f"<{10 * 0.5:g}"
assert (
    start["clock"] == end["clock"] != before["clock"] == stop["clock"] == after["clock"]
)
assert [i for i, r in enumerate(rows) if r["diameter_mm_each"]] == [0]
assert before["imaging"] == after["imaging"] == "radiograph" and not stop["imaging"]
t0, t1, t2 = (int(r["landmark"]) for r in [before, stop, after])
assert t2 - t0 == 28 and t2 - t1 == 12 and t1 - t0 == 16
src = json.loads((here / "sources.json").read_text())
assert all(
    r["url"] and r["checked"] and ("error" in r or len(r["sha256"]) == 64)
    for r in src.values()
)
print(
    "Calendar landmarks:",
    gap,
    "months apart. Figure interval:",
    t2 - t0,
    "months. Treatment:",
    t1 - t0,
    "months. No paired numbers in the transcription.",
)
if len(sys.argv) == 1:
    raise SystemExit
from lxml import html

root = Path(sys.argv[1])


def data(k):
    return (root / k).read_bytes()


def js(k):
    return json.loads(data(k))


def tree(k):
    return html.fromstring(data(k).decode("utf-8", errors="replace"))


def text(x):
    return " ".join(x.text_content().split())


for key, r in src.items():
    if "sha256" in r:
        raw = data(key)
        assert (
            len(raw) == r["bytes"] and hashlib.sha256(raw).hexdigest() == r["sha256"]
        ), key
# Public Wayback index SHA-1 digests are an extra check that the original
# snapshot was served, rather than an archival navigation wrapper.
links = {
    "preview": "cdxabs",
    "cjframed": "framecdx",
    "issue2006": "tocindex",
    "idxcj3wb2005": "idxcj3",
}
links.update({f"idxcj2wb{y}": "idxcj2" for y in [2003, 2004, 2005, 2006]})
for key, idx in links.items():
    stamped = src[key].get("final", src[key]["url"])
    ts = stamped.split("/web/")[1].split("id_/")[0]
    digest = base64.b32encode(hashlib.sha1(data(key)).digest()).decode()
    assert any(r[1] == ts and r[5] == digest and r[4] == "200" for r in js(idx)[1:]), (
        key
    )
pm = et.fromstring(data("pmid"))
assert pm.findtext("./PubmedArticle/MedlineCitation/PMID") == "7606973"
ids = {a.attrib["IdType"]: a.text for a in pm.findall(".//ArticleId")}
cr = js("cross")["message"]
assert ids["doi"] == cr["DOI"] == "10.1378/chest.108.1.281"
assert cr["page"] == "281-282" and len(cr["reference"]) == 5
assert (
    ids["pii"].replace("(", "").replace(")", "").replace("-", "")
    == cr["alternative-id"][0]
)
preview = tree("preview")
for name, value in {
    "doi": cr["DOI"],
    "pii": cr["alternative-id"][0],
    "volume": "108",
    "issue": "1",
    "firstpage": "281",
    "lastpage": "282",
}.items():
    assert preview.xpath(f'//meta[@name="citation_{name}"]/@content') == [value]
ab = pm.findtext(".//AbstractText")
assert "pulmonary metastatic" in ab and "16 months of therapy" in ab
assert ab in text(preview)
for y in [2003, 2004, 2005, 2006]:
    assert ab in text(tree(f"idxcj2wb{y}"))
for num, terms in [
    (
        10,
        [
            "October, 1988",
            "two small round nodules in the left lower lung",
            "less than 0.5 cm in diameter",
            "June, 1991",
            "Chest radiograph and CT scan unexpectedly revealed multiple round, bilateral",
        ],
    ),
    (
        20,
        [
            "Figure 2.",
            "at the start of interferon",
            "28 months after the beginning",
            "12 months after the discontinuation",
        ],
    ),
    (30, ["independent reviews of the pathologic material"]),
]:
    s = text(preview.xpath(f'//article//section[@id="cesec{num}"]')[0])
    assert all(t in s for t in terms)
    if num == 10:
        assert s.endswith("bilateral")
assert "Chest 1995 108: 281-282" in text(tree("issue2006"))
assert "/cgi/reprint/108/1/281" in tree("issue2006").xpath("//a/@href")
assert "/cgi/reprintframed/108/1/281?" in tree("idxcj3wb2005").xpath("//frame/@src")
assert "/cgi/reprint/108/1/281.pdf" in tree("cjframed").xpath("//a/@href")
assert js("idxcj0") == [] and js("oldavailability")["archived_snapshots"] == {}
nb = et.fromstring(data("nhood"))
articles = {
    p.findtext("./MedlineCitation/PMID"): p.findtext(".//MedlinePgn") for p in nb
}
assert [articles[p] for p in ("7606971", "7606973", "7606974")] == [
    "277-80",
    "281-2",
    "283-4",
]
print(
    "Verified source hashes, archive digests, issue pages, abstract, caption, presentation and reprint limits."
)
