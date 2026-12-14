"""Check the numerical and bibliographic extractions and optionally the cached sources."""

import csv
import hashlib
import io
import json
import re
import sys
from itertools import groupby, pairwise
from math import prod
from pathlib import Path
from urllib.request import urlopen

root = Path(__file__).parent
ledger = json.loads((root / "sources.json").read_text())
records = list(csv.DictReader((root / "records.csv").open()))
assert len(records) == len({r["crid"] for r in records}) == 44
assert sum(r["standard"] == "1" for r in records) == 33
assert all(r["doi"] for r in records if r["standard"] == "0")
a, b = (3, 3, 2), (2.5, 2.5, 1)
assert prod(a) == 18 and prod(b) == 6.25
print(
    "Okada nominal percent changes",
    *(round(100 * (op(b) / op(a) - 1), 2) for op in [max, prod]),
)
assert 12 * 3 + 1 - 4 == 33
print("Yasuda approximate months from first lung metastasis to death", 37 - 4)
volumes = [401, 373, 293, 173, 120, 62, 52, 22, 16, 9, 5, 4]
assert len(volumes) == 12 and all(v > w for v, w in pairwise(volumes))
assert volumes[-1] / volumes[0] < 0.01
assert (volumes[-1] + 0.5) / (volumes[0] - 0.5) > 0.01
print("Honda final plotted fraction", 4 / 401, "conditional months", 84 - 24)
if len(sys.argv) == 1:
    sys.exit(0)
import pymupdf
from PIL import Image

folders = sys.argv[1:]


def load(k):
    s = ledger[k]
    if folders == ["--fetch"]:
        data = urlopen(s["url"], timeout=40).read()
    else:
        data = next(
            (Path(d) / k).read_bytes() for d in folders if (Path(d) / k).is_file()
        )
    if folders != ["--fetch"] or k in ("fig5", "p3", "i8", "i21"):
        assert hashlib.sha256(data).hexdigest() == s["sha256"], k
    return data


def text(k):
    return " ".join(re.sub("<[^>]*>", " ", load(k).decode()).split())


assert "ブリプラチン注 (シスプラチン注射液)" in load("cisp").decode()
for k in ["i8", "i21"]:
    assert load(k).startswith(b"\x89PNG")
assert "術後4ヵ月で左肺" in text("d21") and "初回手術から3年1ヵ月後" in text("d21")
im = Image.open(io.BytesIO(load("fig5"))).convert("L")
assert im.size == (646, 230)
for y in range(180, 191):
    for t in (150, 170):
        assert (
            sum(
                black
                for black, _ in groupby(
                    im.getpixel((x, y)) < t for x in range(140, 424)
                )
            )
            == 40
        )
s = text("html9890794")
for phrase in [
    "complete response for more than 7 years",
    "At 24 months",
    "only about 2 cm",
    "19 courses",
    "at 7 years after the start of treatment",
]:
    assert phrase in s, phrase
assert s.count("6 years after the original diagnosis") == 2
with pymupdf.open(stream=load("p3"), filetype="pdf") as doc:
    for n, key in enumerate(["多発肺転移", "頭蓋骨転移", "TAF15-NR4A3"]):
        assert key in "".join(doc[n].get_text().split())
if folders != ["--fetch"]:
    for k, source in ledger.items():
        if source.get("sha256"):
            load(k)
    japanese = {
        i["@id"]: i
        for k in ("gata", "sei", "short", "you")
        for i in json.loads(load(k))["items"]
    }
    standard = {
        i["@id"]
        for k in ("standard", "standard2")
        for i in json.loads(load(k))["items"]
    }
    assert len(japanese) == 73 and len(standard) == 361
    assert {r["crid"] for r in records} == {
        key
        for key, i in japanese.items()
        if key in standard
        or any(t["@type"] == "cir:DOI" for t in i.get("dc:identifier", []))
    }
    assert all(japanese[r["crid"]]["title"] == r["title"] for r in records)
    assert set(japanese[records[15]["crid"]]["dc:creator"]) <= set(
        japanese[records[11]["crid"]]["dc:creator"]
    )
print("Source checks passed")
