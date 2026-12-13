"""Python 3.9+, standard library. Offline calculation, or --source to verify primary wording online."""

import hashlib
import json
import sys
import time
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

# Source, population, n, published DSS median in months (None if absent),
# later time in months, reported survival percent, literal Results fragment.
rows = [
    (
        "PMC11545360",
        "all",
        80,
        31.5,
        60,
        62.7,
        "Median disease-specific survival was 31.5 months",
    ),
    (
        "PMC11545360",
        "localized",
        57,
        33,
        60,
        79.8,
        "survival and follow-up periods were both 33 months",
    ),
    (
        "PMC11545360",
        "metastatic",
        23,
        18,
        24,
        53.0,
        "Median disease-specific survival was 18 months",
    ),
    ("PMC11905765", "all", 132, 11, 12, 56.1, "median DSS was 11 months"),
    (
        "PMC11905765",
        "localized",
        98,
        14.5,
        60,
        37.1,
        "median DSS and follow-up period were both 14.5 months",
    ),
    ("PMC11905765", "metastatic", 34, 5, 12, 23.4, "median DSS 5 months"),
    (
        "PMC12398172",
        "all",
        171,
        38,
        60,
        88.6,
        "survival and follow-up periods were 38 months",
    ),
    ("PMC12398172", "localized", 142, None, 60, 91.3, "25.8–71"),
    (
        "PMC12398172",
        "metastatic",
        29,
        41,
        60,
        75.8,
        "survival and follow-up periods were both 41 months",
    ),
    (
        "framexml0",
        "resected",
        31,
        12,
        24,
        51.0,
        "12 months for the patients who underwent surgical resection",
    ),
    (
        "framexml0",
        "unresected",
        31,
        2,
        24,
        19.3,
        "two months for the patients who did not",
    ),
]
sources = {
    d["key"]: d
    for d in json.loads(Path(__file__).with_name("sources.json").read_text())
}
texts = {}


def source(key):
    if key not in texts:
        time.sleep(1.2)
        with urlopen(sources[key]["url"], timeout=30) as resp:
            data = resp.read()
        if hashlib.sha256(data).hexdigest() != sources[key]["sha256"]:
            print(key, "source bytes changed, check the latest version manually")
        root = ET.fromstring(data)
        if key == "framexml0":
            doc = next(
                a
                for a in root.findall("PubmedArticle")
                if a.findtext(".//PMID") == "40613902"
            )
            region = doc.find(".//Abstract")
        else:
            region = next(
                s for s in root.findall("body/sec") if s.findtext("title") == "Results"
            )
        texts[key] = " ".join(" ".join(region.itertext()).split())
    return texts[key]


flags = []
for key, pop, n, med, timepoint, pct, quote in rows:
    if "--source" in sys.argv:
        text = source(key)
        if quote not in text or f"{pct:.1f}%" not in text:
            raise ValueError(f"Check {key} {pop} manually against source")
    # Conservative nearest-month and nearest-0.1-point rounding checks.
    flag = med is not None and med + 0.5 < timepoint and pct - 0.05 > 50
    if flag:
        flags.append(key)
    print(
        key,
        pop,
        n,
        med,
        timepoint,
        pct,
        "conflict" if flag else "no median" if med is None else "inconclusive",
    )
assert [
    flags.count(k) for k in ("PMC11545360", "PMC11905765", "PMC12398172", "framexml0")
] == [3, 1, 2, 1]
