"""Verify the source restrictions. The overlap decision requires reading the reports."""

import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

sources = json.loads(Path(__file__).with_name("sources.json").read_text())
p = argparse.ArgumentParser()
p.add_argument("--cache", type=Path)
args = p.parse_args()


def raw(k):
    if args.cache:
        b = (args.cache / k).read_bytes()
        assert hashlib.sha256(b).hexdigest() == sources[k]["sha256"]
        return b
    with urlopen(sources[k]["url"], timeout=35) as response:
        return response.read()


def data(k):
    return json.loads(raw(k))


for k in ("c4", "c5", "c13", "c20"):
    assert [t["@id"].split("/")[-1] for t in data(k)["items"]] == [
        "1050288547184207232"
    ]
assert [
    x.text.split("-I")[-1]
    for x in ET.fromstring(raw("n2")).findall("./channel/item/link")
] == ["1050288547184207232"]
for k, n in (("cr0", 23), ("cr1", 16)):
    r = data(k)["message"]["reference"]
    assert len(r) == n and all(x.get("unstructured") for x in r)
    assert any(x.get("DOI", "").lower() == "10.1002/cncr.11162" for x in r)
    assert not any("chiba" in x["unstructured"].lower() for x in r)
print("2002 citation recovered. Both later reference lists cite Kawaguchi.")
