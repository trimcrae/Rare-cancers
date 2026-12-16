"""Offline checks plus optional verification against a local source archive."""

import csv
import hashlib
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
rows = list(csv.DictReader((here / "checks.csv").open()))
assert len(rows) == len({r["id"] for r in rows}) == 15
assert all(len(r) == 10 and all(r.values()) for r in rows)
assert 55 == 26 + 29 and 5 + 2 + 3 + 19 == 29
assert [round(100 * x / y, 1) for x, y in [(19, 26), (3, 29)]] == [73.1, 10.3]
months = [64, 74, 53]
assert [m // 12 for m in months] == [5, 6, 4]
# Case data order = EMC, hand synovial, foot synovial.
scan = [0, 0, 0]
path = [1, 0, 0]
assert [(x, y) for x, y in zip(scan, path, strict=True)] == [(0, 1), (0, 0), (0, 0)]
assert 69 + 87 + 32 + 12 == 200 == 278 - 42 - 36
assert 104 == 111 - 7 and 48 + 15 == 63
# Davies abstract, rounded two-place performance, 21 false negatives.
possible = []
for tp in range(1, 104 - 21):
    for fp in range(1, 104 - tp - 21):
        tn = 104 - 21 - tp - fp
        values = [tp / (tp + 21), tn / (tn + fp), tp / (tp + fp), tn / (tn + 21)]
        if [round(x, 2) for x in values] == [0.64, 0.93, 0.93, 0.67]:
            possible.append((tp, fp, tn))
assert possible == [(37, 3, 43), (38, 3, 42)]
for tp, fp, tn, fn, expected in [
    (26, 2, 17, 19, [57.8, 89.5, 67.2]),
    (39, 8, 11, 6, [86.7, 57.9, 78.1]),
]:
    assert tp + fn == 45 and tn + fp == 19
    assert [round(100 * x, 1) for x in [tp / 45, tn / 19, (tp + tn) / 64]] == expected
assert (39 - 26) + (8 - 2) == 19


def verify(root):
    sources = json.loads((here / "sources.json").read_text())["items"]
    for key, m in sources.items():
        if "sha256" in m:
            assert (
                hashlib.sha256((root / key).read_bytes()).hexdigest() == m["sha256"]
            ), key

    def read(file):
        return (root / file).read_text()

    def plain(file):
        s = re.sub(
            r"<(script|style)\b[^>]*>.*?</\1>",
            " ",
            read(file),
            flags=re.IGNORECASE | re.DOTALL,
        )
        return " ".join(html.unescape(re.sub("<[^>]+>", " ", s)).split())

    a = ET.parse(root / "PMC13005408")
    t1, t2 = [
        [
            [" ".join("".join(c.itertext()).split()) for c in r]
            for r in list(t.iter("tr"))[1:]
        ]
        for t in a.iter("table-wrap")
    ]
    assert [r[0] for r in t1] == [r[0] for r in t2] == ["1", "2", "3"]
    assert [int(r[-1]) for r in t1] == months
    assert [int(r[-2] == "Yes") for r in t1] == scan
    assert [int(r[5] == "Yes") for r in t2] == path
    assert [r[6] for r in t2] == ["No"] * 3
    assert [r[5].split()[0] for r in t1] == ["Extraskeletal", "Synovial", "Synovial"]
    assert [r[-2] for r in t2] == ["100, 20.5/100", "80, 29.5/100", "97, N/A"]
    for file in ["PMC13005408", "publisher"]:
        s = plain(file)
        for loc in [
            "second and third metacarpal",
            "third and fourth metacarpal",
            "19-year-old woman",
            "22-year-old woman",
            "27% to 73%",
            "interphalangeal joint of the hallux",
            "metatarsophalangeal joint",
            "two more debulking",
        ]:
            assert loc in s, (file, loc)
    assert "278 patients underwent tumor reconstructions of the hip or knee" in plain(
        "ref31"
    )
    assert not re.search(r"\bhand\b|27%|73%", plain("ref31"), re.IGNORECASE)
    assert "29 treatment-related complications occurred in 19 patients" in plain(
        "rohde"
    )
    assert "3 of the 29 patients treated with surgery alone" in plain("rohde")
    assert all("73%" in plain(f) and "Rohde" in plain(f) for f in ["2near", "3near"])
    assert "104 cases" in plain("17pub")
    for text in [
        "2 extraskeletal myxoid",
        "26 2 28 Negative 19 17 36",
        "39 8 47 Negative 6 11 17",
    ]:
        assert text in plain("PMC5180207")
    assert "myxoid chondrosarcoma in the back" in plain("famMRhtml")
    assert "myxoid chondrosarcoma (Grade 2) Buttock" in plain("main.xml")
    assert (
        json.loads(read("upd"))["message"]["total-results"]
        == json.loads(read("link"))["meta"]["count"]
        == 0
    )


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print(f"{len(rows)} hand checks, archive verified = {len(sys.argv) > 1}")
