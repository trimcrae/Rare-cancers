"""Replay a target-record test. Retrieve fresh CiNii pages with --fetch."""

import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from urllib.request import urlopen
from xml.etree import ElementTree as ET

SOURCES = json.loads(Path(__file__).with_name("sources.json").read_text())
TARGET = "https://cir.nii.ac.jp/crid/1390564238033849472"
STANDARD = "extraskeletal myxoid chondrosarcoma"
VARIANT = "extraskeletal myxoid chondrosaroma"


def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--fetch", action="store_true")
    mode.add_argument("--cache", type=Path)
    args = p.parse_args()

    def read(key):
        source = SOURCES[key]
        if args.cache:
            b = (args.cache / key).read_bytes()
        else:
            with urlopen(source["url"], timeout=40) as r:
                b = r.read()
        if hashlib.sha256(b).hexdigest() != source["sha256"]:
            if args.cache:
                raise ValueError("Cache changed " + key)
            print(
                key, "different bytes. Live results can change, including timestamps."
            )
        return b

    for key, query in (
        ("standard", STANDARD),
        ("standard2", STANDARD),
        ("typo", VARIANT),
    ):
        params = parse_qs(urlsplit(SOURCES[key]["url"]).query)
        assert params.pop("start", ["1"]) == (["201"] if key == "standard2" else ["1"])
        assert params == {"q": [query], "count": ["200"], "format": ["json"]}

    assert sum([4, 1, 2, 3, 1]) == 11 and sum([4, 3, 2, 3, 1]) == 13
    assert sum([12, 16, 13, 2]) == 43 and sum([7, 6, 6, 6, 5, 2, 2, 1, 8]) == 43
    assert sum([70, 13, 9]) == 92
    if not (args.fetch or args.cache):
        print("Query specifications and manual count arithmetic only")
        return

    def results(*keys):
        found = {}
        for key in keys:
            page = json.loads(read(key))
            assert int(page["opensearch:startIndex"]) == len(found) + 1
            for item in page.get("items", []):
                found[item["@id"]] = item
            total = int(page["opensearch:totalResults"])
        assert len(found) == total, "Check for duplicate records or changed pagination"
        return found

    normal = results("standard", "standard2")
    variant = results("typo")
    japanese = results("c_mie3")
    print("Standard and variant totals", len(normal), len(variant))
    print(
        "Target present in standard, variant, Japanese",
        [TARGET in group for group in (normal, variant, japanese)],
    )
    assert len(normal) == 361 and len(variant) == 3
    assert TARGET not in normal and TARGET in variant and TARGET in japanese
    for row in variant[TARGET], japanese[TARGET]:
        assert VARIANT in row["dc:subject"]
        assert any(
            x["@value"].lower() == "10.15106/j00764.2011288556"
            for x in row["dc:identifier"]
            if x["@type"] == "cir:DOI"
        )
    xml = ET.fromstring(read("n21xml"))
    body = " ".join(" ".join(xml.find("body").itertext()).lower().split())
    assert "4 extra-skeletal chondrosarcoma" in body
    assert body.count("chondrosarcoma") == 1 and "myxoid" not in body
    assert "13 patients underwent lung rfa" in body


if __name__ == "__main__":
    main()
