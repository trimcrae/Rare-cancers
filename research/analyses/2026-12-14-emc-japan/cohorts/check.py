"""Offline table and label checks. Optional original-source check with Pillow."""

import argparse
import csv
import hashlib
import html
import io
import json
import re
from itertools import pairwise
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
sources = json.loads((ROOT / "sources.json").read_text())
parser = argparse.ArgumentParser(description=__doc__)
group = parser.add_mutually_exclusive_group()
group.add_argument("--cache", type=Path)
group.add_argument("--fetch", action="store_true")
args = parser.parse_args()
with (ROOT / "table4.csv").open() as f:
    treatments = list(csv.reader(f))[1:]


def counts(rows):
    return tuple(sum(int(r[k]) for r in rows) for k in (2, 3, 4))


assert len(treatments) == 18
assert counts(treatments) == (11, 13, 8)
assert counts([r for r in treatments if "cisplatin" in r[1]]) == (0, 2, 1)
assert counts([r for r in treatments if r[1] == "Doxorubicin + cisplatin"]) == (0, 1, 1)
assert counts([r for r in treatments if r[0] == "doxorubicin"]) == (3, 5, 2)
assert len([r for r in treatments if r[0] == "doxorubicin"]) == 6
# Two of 29 received Adriamycin and cisplatin, 27 of 29 had lung metastases.
assert (max(0, 27 + 2 - 29), min(27, 2)) == (0, 2)
assert 7 + 2 + 2 + 1 + 1 + 1 + 4 + 2 == 20
assert sources["newpdf"]["sha256"] == sources["revpub"]["sha256"]
# Honda Figure 5, manually read panel labels. Months after starting treatment.
volumes = [401, 373, 293, 173, 120, 62, 52, 22, 16, 9, 5, 4]
assert all(a > b for a, b in pairwise(volumes))
print(
    "Japan registry possible overlap 0–2. Drilon platinum courses PD and two SD categories: 0,2,1."
)
print("Last plotted volume divided by first (%)", 100 * volumes[-1] / volumes[0])
# Left edges of open-arrow caps, row y = 177 in the original JPEG.
caps = [
    147,
    158,
    167,
    178,
    186,
    195,
    205,
    214,
    227,
    240,
    254,
    267,
    279,
    297,
    312,
    329,
    346,
    367,
    386,
    408,
]
assert len(caps) == 20 and min(b - a for a, b in pairwise(caps)) >= 8
if not (args.cache or args.fetch):
    raise SystemExit


def read(k):
    meta = sources[k]
    if args.cache:
        raw = (args.cache / k).read_bytes()
    else:
        raw = urlopen(meta["url"], timeout=35).read()
    if hashlib.sha256(raw).hexdigest() != meta["sha256"]:
        assert not args.cache and k in {
            "h1",
            "hmark",
            "revmark",
            "pubmed",
            "hfig6",
            "hfig7",
        }
        print("Live HTML or metadata changed. Check manually:", k)
    return raw


def content(k):
    return " ".join(html.unescape(re.sub("<[^>]+>", " ", read(k).decode())).split())


def flat(tag):
    return " ".join("".join(tag.itertext()).split())


def picture():
    from PIL import Image

    img = Image.open(io.BytesIO(read("hfig"))).convert("L")
    assert img.size == (646, 230)

    def groups(a, b, y, t):
        s = "".join("X" if img.getpixel((x, y)) < t else "-" for x in range(a, b))
        return [a + m.start() for m in re.finditer("X+", s)]

    assert groups(140, 430, 177, 164) == caps
    for t in (140, 160, 175, 195):
        assert len(groups(140, 430, 177, t)) == 20
        for y in [180, 185, 190]:
            assert len(groups(140, 430, y, t)) == 40
            assert len(groups(51, 140, y, t)) == 5


s = content("h1")
for k in ("hfig6", "hfig7"):
    assert "6 years after the original diagnosis" in content(k)
for phrase in (
    "120 mg/body/course",
    "100 mg/body after three courses",
    "after two courses",
    "Systemic CT showed no metastasis",
    "6 years after the original diagnosis",
    "No metastatic lesions were observed on systemic CT at 7 years",
    "complete response for more than 7 years",
    "only a trace",
    "19 courses",
):
    assert phrase in s, phrase
assert s.count("19 courses") == 2
assert "RECIST" not in s
picture()


def pdf_columns():
    import pymupdf

    with pymupdf.open(stream=read("revpub"), filetype="pdf") as doc:
        assert len(doc) == 20
        p = doc[11]
        w, h = p.rect.width, p.rect.height
        for left in (0, w / 2):
            col = p.get_text(clip=(left, 0, left + w / 2, h))
            assert (
                "120mg/m2weeklyduringRT,butwasreducedto100mg/m2aftertwocycles"
                in "".join(col.split())
            )


pdf_columns()
review = ET.fromstring(read("12504171"))
paragraphs = [
    flat(p)
    for p in review.findall(".//body//p")
    if "Intra-arterial cisplatin" in flat(p)
]
assert len(paragraphs) == 2
for r in paragraphs:
    assert "Honda et al. (2023)" in r
    assert (
        "120 mg/m2 weekly during RT, but was reduced to 100 mg/m2 after two cycles" in r
    )
    assert "19 courses" in r
assert (
    paragraphs[0].split("Honda et al. (2023)")[1][:780]
    == paragraphs[1].split("Honda et al. (2023)")[1][:780]
)
for key in ["hmark", "revmark"]:
    assert "Document is current" in content(key)
assert not ET.fromstring(read("pubmed")).findall(".//CommentsCorrections")
d = ET.fromstring(read("2779719"))
tbl = d.find('.//table-wrap[@id="T4"]')
extracted = []
for tr in tbl.findall(".//tbody/tr"):
    row = [flat(cell) for cell in tr]
    if len(row) >= 4 and row[-4] not in (
        "All lines of therapy",
        "Other agents",
        "Doxorubicin-containing",
    ):
        extracted.append([row[-4], *[value or "0" for value in row[-3:]]])
assert extracted == [r[1:] for r in treatments], extracted
reg = flat(ET.fromstring(read("12398172")).find("body"))
for item in [
    "27 patients had lung metastases",
    "two received adriamycin-cisplatin",
    "16 patients (55.2%)",
]:
    assert item in reg
supp = flat(ET.fromstring(ZipFile(io.BytesIO(read("sm"))).read("word/document.xml")))
assert "localized" in supp and "134" in supp and "cisplatin" not in supp.lower()
assert "combined with ifosfamide" in flat(ET.fromstring(read("3879193")))
assert "7 patients received a combination regimen" in flat(
    ET.fromstring(read("7308468"))
)
trial = ET.fromstring(read("4946242"))
t1 = [[flat(x) for x in r] for r in trial.find(".//table-wrap").findall(".//tbody/tr")]
assert [(r[0], r[3]) for r in t1 if "cisplatin" in r[-1]] == [("6", "MCS")]
assert [r[0] for r in t1 if len(r) > 3 and r[3] == "EMCS"] == ["1", "2"]
print(
    "Original source checks passed including complete Drilon regimen table and Honda Figure 5."
)
