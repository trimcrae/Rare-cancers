"""Offline checks plus optional direct source and PDF render checks."""

import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

p = argparse.ArgumentParser()
g = p.add_mutually_exclusive_group()
g.add_argument("--cache", type=Path)
g.add_argument("--fetch", action="store_true")
a = p.parse_args()
s = json.loads(Path(__file__).with_name("sources.json").read_text())
assert all(
    s[k]["http"] == 200 and len(s[k]["sha256"]) == 64
    for k in ("jo", "pdf", "xml", "vxml", "pm", "cr", "cr2", "e1", "e3")
)
assert s["vxml"]["doi"] == "10.1302/1358-992X.2020.11.005"
assert s["jo"]["doi"] == "10.55730/1300-0144.5422"
print("Two source identifiers, nine required retrieval receipts.")


def raw(k):
    b = (
        (a.cache / k).read_bytes()
        if a.cache
        else urlopen(
            Request(
                s[k]["url"],
                headers={"User-Agent": "EMC-evidence-review/1.0 (public research)"},
            ),
            timeout=40,
        ).read()
    )
    if a.cache or k in ("xml", "pdf", "jo"):
        assert hashlib.sha256(b).hexdigest() == s[k]["sha256"], k
    return b


def norm(t):
    return "".join(t.replace("−", "-").replace("–", "-").split())


if a.cache or a.fetch:
    import pymupdf

    x = ET.fromstring(raw("xml"))
    m = ET.fromstring(raw("vxml"))
    assert m.find('.//article-id[@pub-id-type="doi"]').text == s["vxml"]["doi"]
    title = "surgical outcomes of extraskeletal myxoid chondrosarcoma"
    assert (
        x.findtext(".//article-title").lower()
        == m.findtext(".//article-title").lower()
        == title
    )
    abstract = " ".join("".join(m.find(".//abstract").itertext()).split())
    for phrase in [
        "13 patients",
        "between 2006 and 2018",
        "53.6 ± 15",
        "28 to 73",
        "52.8 ± 19.9",
        "24 to 96",
        "6 patients had lung metastasis",
        "7 patients",
        "61 (50.5–71.4)",
        "51.8%",
        "11 cm",
        "For any figures or tables",
    ]:
        assert phrase in abstract, phrase
    assert not m.findall(".//fig") and not m.findall(".//table-wrap")
    assert not x.findall(".//supplementary-material")
    assert not ET.fromstring(raw("pm")).findall(".//CommentsCorrections")
    assert not json.loads(raw("cr2"))["message"]["items"]
    assert not json.loads(raw("cr"))["message"].get("update-to")
    for k in ("e1", "e3"):
        assert [r["id"] for r in json.loads(raw(k))["resultList"]["result"]] == [
            "36326382"
        ]
    pj = pymupdf.open(stream=raw("jo"), filetype="pdf")
    pm = pymupdf.open(stream=raw("pdf"), filetype="pdf")
    assert len(pj) == 9 and len(pm) == 7
    for i, page in enumerate(pm):
        assert page.get_text() == pj[i + 2].get_text()
        assert page.get_pixmap().samples == pj[i + 2].get_pixmap().samples
    tables = x.findall(".//table-wrap")
    assert len(tables) == 3
    for i, (t, n) in enumerate(zip(tables, [13, 44, 28])):
        body = t.findall(".//tbody/tr")
        assert len(body) == n
        page = norm(pj[i + 4].get_text())
        for row in body:
            value = norm("".join(row.itertext()))
            assert value in page, value
    print(
        "Seven common page renders, XML rows, earlier abstract and update checks passed."
    )
