"""Optional original-byte replay requires lxml and the responses named in sources.json."""

import hashlib
import json
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())
article = "10.1017/S1460396914000284"
review = "10.1007/s00432-025-06316-5"
locations = ["qiu", "qiupdf", "web3", "webpdf"]
assert all("sha256" in sources[k] for k in locations)
assert all(
    x["url"].startswith("https://")
    and x["checked"].startswith("2026-12-14")
    and ("sha256" in x or "error" in x)
    for x in sources.values()
)
print("Qiu: four current and archived article/PDF responses logged.")
if len(sys.argv) == 1:
    raise SystemExit
from lxml import html

root = Path(sys.argv[1])
for k, src in sources.items():
    if "sha256" in src:
        assert hashlib.sha256((root / k).read_bytes()).hexdigest() == src["sha256"], k


def obj(k):
    return json.loads((root / k).read_text())


def page(k):
    return html.fromstring((root / k).read_bytes())


def metadata(k, key):
    x = page(k).xpath('//meta[@name="citation_' + key + '"]/@content')[0]
    return " ".join(html.fromstring(x).text_content().split())


abstracts = {metadata(k, "abstract") for k in locations}
assert len(abstracts) == 1
s = abstracts.pop()
assert (
    "10-year history" in s and "ten courses" in s and "repeated surgical excision" in s
)
assert not re.search("pulmonary|lung|partial response", s, re.IGNORECASE)
for k in locations:
    assert metadata(k, "doi") == article
    assert metadata(k, "firstpage") == "493" and metadata(k, "lastpage") == "497"
    assert "spinal cord radiation tolerance" in metadata(k, "keywords")
assert obj("arch3")["archived_snapshots"]["closest"]["timestamp"] == "20200325014732"
assert [x["externalIds"]["DOI"] for x in obj("ss")["citations"]] == [review]
assert len(obj("oc")) == 1 and review in obj("oc")[0]["citing"]
assert (
    obj("qiumeta")["message"]["is-referenced-by-count"]
    == obj("qiuoa")["cited_by_count"]
    == 1
)
assert [obj(k)["esearchresult"]["count"] for k in ["pm2", "pm3"]] == ["0", "2"]
assert obj("ep2")["hitCount"] == 5
assert all(obj(k)["response"]["numFound"] == 0 for k in ["ia", "ia2", "ia3"])
assert (
    len(obj("fig")) == len(obj("osf")["data"]) == obj("datacite")["meta"]["total"] == 0
)


def titles(k):
    return [
        " ".join(e.text_content().split())
        for e in page(k).xpath(
            '//a[contains(@href,"institutionalPublicationPublicView")]'
        )
    ]


assert [len(titles(k)) for k in ["ros", "ros2", "ros3"]] == [3, 1, 1]
assert all(
    "chondrosarcoma" not in t.lower()
    for k in ["ros", "ros2", "ros3"]
    for t in titles(k)
)
batches = [obj(k)["message"]["items"] for k in ["crs", "crs2", "cr3", "cr4"]]
assert list(map(len, batches)) == [15, 35, 100, 87]
flagged = {
    s["DOI"]
    for batch in batches
    for s in batch
    if "myxoid chondrosarcoma" in str(s.get("title")).lower()
    and any(
        r.get("family", "").lower() in {"qiu", "hare", "chen"}
        for r in s.get("author", [])
    )
}
assert flagged == {article.lower(), "10.1002/dc.10271"}
print("Four versions agree on the abstract. Two citation indexes point to one review.")
