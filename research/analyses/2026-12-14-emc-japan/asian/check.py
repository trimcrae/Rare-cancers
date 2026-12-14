"""Offline metadata and arithmetic, with optional source byte and text verification."""

import argparse
import hashlib
import io
import json
from datetime import date
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile

p = argparse.ArgumentParser()
g = p.add_mutually_exclusive_group()
g.add_argument("--cache", type=Path)
g.add_argument("--fetch", action="store_true")
args = p.parse_args()
src = json.loads(Path(__file__).with_name("sources.json").read_text())
a, b = ({r["identifier"] for r in src[k]["records"]} for k in ("xc", "xk"))
assert (len(a), len(b), len(a | b)) == (47, 12, 59)
assert len(src["citing"]["records"]) == 12
entries = [r for k in ("xc", "xk") for r in src[k]["records"]]
pmcs = [r["pmc"] for r in entries if r["pmc"]]
assert all("sha256" in src[k] or "sha256" in src[k + "h"] for k in pmcs)
for name in ("PMC9330136", "PMC3487864", "PMC12376927", "PMC10756670"):
    rec = src[name]
    assert any(
        rec["identifier"] == r["identifier"]
        and rec["doi"] == r["doi"]
        and r["pmc"] == name
        for r in entries
    )
print(
    "China/Taiwan or Chinese and Korean search rows",
    len(a),
    len(b),
    "PMC links",
    len(pmcs),
)


# Figure 1 in He et al., visual extraction. Day of month unknown.
def gap(y, m, Y, M):
    return 12 * (Y - y) + (M - m)


assert gap(2015, 4, 2019, 12) == 56 and gap(2020, 6, 2021, 1) == 7
assert gap(2021, 1, 2021, 10) == 9


def bounds(y, m, Y, M):
    from calendar import monthrange

    return (date(Y, M, 1) - date(y, m, monthrange(y, m)[1])).days, (
        date(Y, M, monthrange(Y, M)[1]) - date(y, m, 1)
    ).days


assert bounds(2021, 1, 2021, 10) == (243, 303)
assert bounds(2009, 8, 2009, 10) == (31, 91)
assert round(100 * (55 / 41 - 1), 1) == 34.1
print(
    "He month labels differ by 56, 7, 9 months. Last interval 243–303 days. Zhou 41 to 55 mm, +34.1%."
)
if not (args.cache or args.fetch):
    raise SystemExit(0)


def raw(k):
    rec = src[k]
    if args.cache:
        b = (args.cache / k).read_bytes()
    else:
        b = urlopen(rec["url"], timeout=30).read()
    assert hashlib.sha256(b).hexdigest() == rec["sha256"], k
    return b


def check(k, *phrases):
    root = ET.fromstring(raw(k))
    text = " ".join("".join(root.itertext()).split())
    for v in phrases:
        assert v in text, v
    return root


x = check(
    "PMC9330136",
    "right ankle over 6 years",
    "showed no lung metastasis",
    "translocation of NR4A3",
    "doxorubicin and ifosfamide",
    "After five cycles chemotherapy",
    "pulmnoary",
    "CT scan of the chest showed the pulmonary metastasis",
    "died of respiratory failure",
)
for k in ("f1", "f4", "pdf", "ppdf", "lai", "jip"):
    raw(k)
with ZipFile(io.BytesIO(raw("s1"))) as archive:
    doc = ET.fromstring(archive.read("word/document.xml"))
    labels = [
        "".join(row.find("./{*}tc").itertext()).strip()
        for row in doc.findall(".//{*}tr")
    ]
    assert [v for v in labels if v and v != "Source"] == [
        "Recurrence(Right foot and tibia, pre-treatment)",
        "Metastases (Axillary lymph nodes)",
        "Recurrence (Right foot and tibia, post-treatment)",
        "Metastases (Femoral)",
    ]
with ZipFile(io.BytesIO(raw("s2"))) as archive:
    assert (
        ET.fromstring(archive.read("xl/workbook.xml"))
        .find(".//{*}sheets")[0]
        .get("name")
        == "Gene List"
    )
check(
    "PMC3487864",
    "August 2009",
    "41 × 33 mm",
    "on October",
    "55 × 48 mm",
    "no films were available",
    "32 months after operation",
)
check(
    "PMC12376927",
    "Adjuvant radiotherapy was given after surgery",
    "postoperative adjuvant chemotherapy",
    "original surgical area received a complete course of radiotherapy",
    "radiotherapy was administered following wound healing",
)
check("PMC10756670", "Anlotinib", "18-month follow-up after surgery")
if args.cache:
    for k in ("xc", "xk"):
        ids = [
            m.findtext("./MedlineCitation/PMID")
            for m in ET.fromstring(raw(k)).findall("PubmedArticle")
        ]
        assert ids == json.loads(raw("p" + k[1]))["esearchresult"]["idlist"]
        assert ids == [x["identifier"].split()[-1] for x in src[k]["records"]]
print(
    "Four reports, two timeline/scan images and two supplements verified by hash. Figure readings remain manual."
)
check(
    "PMC12376927",
    "The final diagnosis was extraosseous chondrosarcoma (common type, grade II)",
    "65-year-old",
    "67-year-old",
    "good prognosis was achieved through surgery and postoperative chemotherapy",
)
check(
    "PMC11496084",
    "Extraskeletal mesenchymal chondrosarcoma",
    "adriamycin",
    "right lower lung",
)
if args.cache:
    for k in ("xc", "xk"):
        for r in ET.fromstring(raw(k)).findall("PubmedArticle"):
            if r.findtext("MedlineCitation/PMID") in {
                "35910216",
                "40831041",
                "22925697",
                "38162483",
            }:
                assert not r.findall(".//CommentsCorrections")
    x = ET.fromstring(raw("xc"))
    a = next(
        t
        for t in x.findall("PubmedArticle")
        if t.findtext("MedlineCitation/PMID") == "41644428"
    )
    assert "2例（2/14）远处转移" in "".join(a.itertext())
    print("Additional source labels verified.")
