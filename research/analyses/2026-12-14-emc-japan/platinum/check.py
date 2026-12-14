"""Repeat public-query accounting and verify treatment language in the primary reports."""

import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

root = Path(__file__).parent
s = json.loads((root / "sources.json").read_text())
p = argparse.ArgumentParser()
g = p.add_mutually_exclusive_group()
g.add_argument("--cache", type=Path)
g.add_argument("--fetch", action="store_true")
args = p.parse_args()
sets = {k: {i["id"] for i in s[k]["records"]} for k in ["tit", "abs"]}
assert (
    len(sets["tit"]) == 13
    and len(sets["abs"]) == 5
    and len(sets["tit"] | sets["abs"]) == 15
)
assert {
    i["id"]
    for i in s["tit"]["records"]
    if "myxoid chondrosarcoma" in i.get("title", "").lower()
} == {
    "41055792",
    "36720511",
    "40885991",
    "26848421",
    "29657686",
    "25550031",
    "21941486",
    "27418251",
    "18951519",
}
print(
    "15 distinct records from two queries, nine with the disease phrase in the title."
)
if not (args.cache or args.fetch):
    raise SystemExit


def raw(k):
    r = s[k]
    data = (
        (args.cache / k).read_bytes()
        if args.cache
        else urlopen(r["url"], timeout=45).read()
    )
    if args.cache or k.startswith("PMC"):
        assert hashlib.sha256(data).hexdigest() == r["sha256"], k
    return data


for k, expected_ids in sets.items():
    result = json.loads(raw(k))
    assert {i["id"] for i in result["resultList"]["result"]} == expected_ids
    assert result["hitCount"] == len(expected_ids)


def read(k):
    return " ".join(" ".join(ET.fromstring(raw(k)).itertext()).split()).lower()


for key, words in {
    "pub25550031": [
        "right lower lobe",
        "ifosfamide, carboplatin, and etoposide",
        "8 more courses",
        "in remission radiologically",
    ],
    "PMC3177793": [
        "one cycle of cisplatin and adriamycin",
        "rapid growth of the left flank mass",
    ],
    "PMC4727951": ["carboplatin and paclitaxel is planned"],
    "PMC13818668": ["peritoneal mesothelial", "cisplatin and doxorubicin"],
    "PMC6485760": ["lung metastasis occurred 5 months postexcision"],
}.items():
    body = read(key)
    for w in words:
        assert w in body, (key, w)
print("Clinical wording and query outputs verified.")
