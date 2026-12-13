"""Recheck the study denominators and optionally both publisher displays."""

import csv
import hashlib
import html
import io
import json
import re
import sys
import urllib.request
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).parent
SOURCES = json.loads((HERE / "sources.json").read_text())


def inventory():
    with (HERE / "citations.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len({row["doi"] for row in rows}) == 13
    counts = Counter(row["text_check"] for row in rows)
    assert counts == {"no repeat found": 6, "repeat": 2, "unresolved": 5}
    for row in rows:
        assert all(SOURCES[k]["sha256"] for k in row["receipts"].split())
    print("Indexed citations", dict(counts))


def indexes(folder):
    def load(key):
        return json.loads((folder / key).read_bytes())

    with (HERE / "citations.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    expected = {
        "OpenAlex": {
            x["doi"].split("doi.org/")[-1] for x in load("oaCites")["results"]
        },
        "EuropePMC": {x["id"] for x in load("epCites")["citationList"]["citation"]},
        "SemanticScholar": {
            x["externalIds"]["PubMed"] for x in load("ssCites")["citations"]
        },
        "OpenCitations": {
            re.search(r"doi:([^ ]+)", x["citing"])[1] for x in load("ocCites")
        },
        "PubMed": set(load("pmCites")["linksets"][0]["linksetdbs"][0]["links"]),
    }
    for db, values in expected.items():
        column = "doi" if db in ("OpenAlex", "OpenCitations") else "pmid"
        assert {x[column] for x in rows if db in x["indexes"].split()} == values, db
    for key in ("crCite", "crUpdatesR", "crUpdatesW"):
        assert load(key)["message"]["total-results"] == 0
    assert {x["id"] for x in load("epExact")["resultList"]["result"]} == {"41055792"}
    print("Citation memberships and Crossref update counts checked")


def arithmetic():
    # Ordinary unweighted Kaplan–Meier with at most 12 at risk.
    # At the first event time d/n >= 1/12. Rounded 7% would require < 7.5%.
    minimum = min(Fraction(d, n) for n in range(1, 13) for d in range(1, n + 1))
    assert minimum == Fraction(1, 12) > Fraction(75, 1000)
    print("First positive free-margin recurrence estimate >= 1/12 (8.33%)")


def tables(data):
    rows = re.findall(r"<tr\b[^>]*>(.*?)</tr>", data.decode(), re.DOTALL)
    cells = [
        [
            html.unescape(re.sub("<[^>]+>", "", col)).strip()
            for col in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row, re.DOTALL)
        ]
        for row in rows
    ]
    assert cells[0][1] == "Local recurrence-free survival (LRFS)"
    assert cells[1][2:6] == ["n", "Events", "%LRFS", "p"]
    pos = next(i for i, row in enumerate(cells) if row[0] == "Surgical margins")
    assert cells[pos][1:6] == ["free", "12", "4", "58%", "0.004"]
    assert cells[pos + 1][1:5] == ["affected", "14", "13", "7%"]
    print("Giner Table 2 labels and event counts checked")


def plot(data):
    from statistics import median

    from PIL import Image

    im = Image.open(io.BytesIO(data)).convert("RGB")
    assert im.size == (2031, 1353)
    # Panel B. Pixel origin top left. Axis labels y=99 (1) and y=545 (0).
    # At x=1790 both curves have reached their last horizontal segment.
    heights = {"free": [], "affected": []}
    for y in range(90, 541):
        red, _, blue = im.getpixel((1790, y))
        if blue - red > 100:
            heights["free"].append(y)
        elif red - blue > 100:
            heights["affected"].append(y)
    for key, target in [("free", 0.58), ("affected", 0.07)]:
        center = median(heights[key])
        share = (545 - center) / (545 - 99)
        assert abs(share - target) < 0.01
        print(f"{key}, approximate late curve height {share:.1%}")


def live(key):
    with urllib.request.urlopen(SOURCES[key]["url"], timeout=30) as response:
        return response.read()


if __name__ == "__main__":
    inventory()
    arithmetic()
    if len(sys.argv) > 1:
        if sys.argv[1] == "--online":
            tables(live("f17t2"))
            plot(live("curve.png"))
        else:
            folder = Path(sys.argv[1])
            for k, record in SOURCES.items():
                if "sha256" in record:
                    assert (
                        hashlib.sha256((folder / k).read_bytes()).hexdigest()
                        == record["sha256"]
                    ), k
            print("All cached response hashes checked")
            indexes(folder)
            tables((folder / "f17t2").read_bytes())
            plot((folder / "curve.png").read_bytes())
