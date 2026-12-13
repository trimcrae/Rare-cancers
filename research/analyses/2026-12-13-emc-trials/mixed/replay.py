"""Check aggregate constraints and optionally verify both original XML files."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "durations.csv").read_text().splitlines()))
times = [int(r["months"]) for r in rows]
reported = [0, 2, 0, 0, 1, 1, 1, 2, 4]
assert len(times) == 13 and sum(x >= 6 for x in times) == 13
assert (
    sum(x > 6 for x in times)
    == sum(reported)
    == len({r["diagnosis"] for r in rows})
    == 11
)
assert sum(int(r["sarcoma"]) for r in rows) == 9
assert sum(int(r["sarcoma"]) for r in rows if int(r["months"]) > 6) == 7
assert [
    int(r["months"]) for r in rows if r["diagnosis"].startswith("Extraskeletal")
] == [15]
cry, pr, sd, pd, missing = [0, 1, 7, 6, 0]
other_pr = 1
assert cry + pr + sd + pd + missing == 14
assert pr == other_pr and cry == missing == 0
print("13 durations in 11 diagnoses, two at six months. Table 4 gives 11.")
print(
    "Chénard-Poirier high cohort. Remaining possibilities for EMC are stable or progressive."
)


def text(x):
    return " ".join("".join(x.itertext()).split())


def check(folder):
    def load(k):
        b = (folder / k).read_bytes()
        assert hashlib.sha256(b).hexdigest() == metadata[k]["sha256"]
        return ET.fromstring(b)

    def table(doc, index):
        tab = doc.findall(".//table-wrap")[index - 1]
        return {
            text(row[0]): [text(x) for x in row[1:]]
            for row in tab.findall(".//tr")
            if len(row)
        }

    metadata = json.loads((HERE / "sources.json").read_text())
    von = load("PMC4978949")
    prose = next(
        text(x)
        for x in von.findall(".//p")
        if "lasting ≥6 months in 11 patients" in text(x)
    )
    nums = re.findall(r"\d+", prose.split("11 patients:")[1].split("All but")[0])
    assert list(map(int, nums)) == times
    assert "extraskeletal myxoid chondrosarcoma (15 months)" in prose
    assert list(map(int, table(von, 4)["≥6 months"][:-1])) == reported
    assert table(von, 4)["≥6 months"][-1] == "11 (22)"
    chen = load("PMC11164811")
    assert table(chen, 1)["Other solid tumor"][3] == "8 (57)c"
    assert "extraskeletal myxoid chondrosarcoma" in text(
        chen.findall(".//table-wrap")[0]
    )
    names = [
        "Complete response",
        "Partial response",
        "Stable disease",
        "Progressive disease",
        "No assessmenta",
    ]
    assert [int(table(chen, 4)[k][3].split()[0]) for k in names] == [
        cry,
        pr,
        sd,
        pd,
        missing,
    ]
    assert "25.1 months (anaplastic thyroid carcinoma)" in text(chen)
    print("Both source articles and component counts verified")


if len(sys.argv) > 1:
    check(Path(sys.argv[1]))
