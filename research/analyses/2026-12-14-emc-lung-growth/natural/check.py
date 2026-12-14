"""Verify follow-up arithmetic and optionally inspect the archived primary reports."""

import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
DATES = [
    (2009, 9),
    (2012, 10),
    (2013, 8),
    (2014, 8),
    (2015, 10),
    (2016, 4),
    (2017, 7),
    (2018, 5),
]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--cache", type=Path)
    args = p.parse_args()
    rows = json.loads((ROOT / "sources.json").read_text())

    def read(k):
        src = rows[k]
        if args.cache:
            raw = (args.cache / k).read_bytes()
        else:
            with urlopen(src["url"], timeout=30) as r:
                raw = r.read()
        if hashlib.sha256(raw).hexdigest() != src["sha256"]:
            raise ValueError("Check for changes in " + k)
        return ET.fromstring(raw)

    dates = DATES
    if args.cache or args.fetch:
        e = read("PMC6065618")
        captions = ["".join(p.itertext()) for p in e.findall(".//fig/caption")][1:]
        dates = [
            (int(y), int(m))
            for m, y in [re.search(r"(\d+)/(\d{4})", s).groups() for s in captions]
        ]
        s = " ".join(" ".join(e.itertext()).split())
        assert (
            "September of 2009" in s
            and "eight years follow-up of metastatic EMC" in s
            and "four years shows" in s
        )
        dates = [
            (2009, 9),
            *dates,
            (int(e.findtext(".//pub-date/year")), int(e.findtext(".//pub-date/month"))),
        ]
        assert dates == DATES
        for k, words in {
            "PMC7492874": [
                "50 months",
                "70 months",
                "126 months",
                "four years",
                "PMC6065618",
            ],
            "PMC5293497": [
                "extraskeletal chondrosarcoma, n=3",
                "27 (56.2%) of 48",
                "≥14 days apart",
                "No patient received chemotherapy during the period of measurement",
            ],
            "PMC13017976": [
                "18 patients with 59 sessions",
                "3 extraskeletal chondrosarcomas",
                "two with extraskeletal chondrosarcoma",
                "65 months after the initial RFA",
                "77 osteosarcomas",
            ],
        }.items():
            s = " ".join("".join(read(k).itertext()).split())
            for w in words:
                assert w in s, (k, w)
        print("Original reports match source hashes and selected passages.")
    m = [y * 12 + n for y, n in dates]
    spans = [m[-2] - n for n in m[:3]]
    assert spans == [94, 57, 47] and m[-1] - m[1] == 67
    print(
        "Month differences to final image, from presentation, solitary nodule and multiple nodules",
        spans,
    )
    print(
        "Conservative upper bound allowing unknown days and follow-up through publication",
        m[-1] - m[1] + 1,
        "months, below",
        8 * 12,
    )


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    main()
