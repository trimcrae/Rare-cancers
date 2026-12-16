"""Offline arithmetic and optional source checks. Standard library only."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
import zlib
from collections import Counter
from pathlib import Path


def arithmetic():
    # Primary Table 1 in order, ending with two bone rows.
    ib = [2, 2, 4, 0, 0, 2, 0, 3, 0, 2, 1]
    ii = [9, 8, 7, 7, 7, 5, 4, 4, 1, 0, 0]
    assert sum(ib) == 16 and sum(ii) == 52 and sum(ib[:-2]) == 13
    assert sum([17, 15, 14, 14, 14, 10, 7, 7, 2]) == 100
    assert round(100 * ii[6] / sum(ii), 2) == 7.69
    assert sum(ii) - 3 == 49 and 45 + 7 == 52
    assert 7 + 3 + 4 == 14 and 1 + 5 + 33 + 7 == 46
    assert 25 + 10 + 5 == 40
    assert 12 + 46 == 58 and 7 - 1 + 1 + 5 == 12
    assert 14 + 46 == 60
    assert sum([9, 7, 7, 6, 6, 5, 4, 3, 3]) == 50
    with open("forest.csv", newline="") as f:
        forest = {
            r["study"]: (int(r["events"]), int(r["total"])) for r in csv.DictReader(f)
        }
    assert len(forest) == 8 and forest["Broto 2020"] == (6, 50)
    assert tuple(map(sum, zip(*forest.values()))) == (87, 325)
    assert tuple(round(n / d * 100) for n, d in forest.values()) == (
        12,
        29,
        8,
        72,
        37,
        79,
        12,
        25,
    )
    assert 50 not in (52, 49, 46, 40, 58, 60, 65, 68)
    assert not any(round(100 * x / 50, 1) == 11.7 for x in range(51))
    for title, n, total, reported in [
        ("phase II RECIST", 6, 46, 13),
        ("combined evaluable STS", 12, 58, 21),
        ("review 138", 12, 59, 20),
        ("review 47 forest", 6, 50, 12),
    ]:
        value = 100 * n / total
        assert round(value) == reported
        print(f"{title}  {n}/{total} = {value:.2f}%")
    assert max(78, 77) < 18 * 12


def figure3(pdf):
    # The frozen PDF stores Figure 3 as object 73, unfiltered RGB after zlib.
    match = re.search(rb"\b73 0 obj(.*?)stream\r?\n", pdf, re.DOTALL)
    assert match and b"/Height 649" in match[1] and b"/Columns 1033" in match[1]
    buf = zlib.decompress(pdf[match.end() :])
    assert len(buf) == 1033 * 649 * 3

    def pixel(x, y):
        start = 3 * (1033 * y + x)
        return tuple(buf[start : start + 3])

    names = ["UPS", "EMC", "ASPS", "SFT", "ES", "CCS", "SS", "AS"]
    legend = {pixel(779, 436 + 19 * i): name for i, name in enumerate(names)}
    legend[(255, 0, 0)] = "AS"  # Brighter red in the bars than in the key
    centers = [round(29.8 + 11.82 * i) for i in range(49)]
    types = [legend[pixel(42, y)] for y in centers]
    assert all([legend[pixel(x, y)] for y in centers] == types for x in (40, 50))
    assert Counter(types) == dict(zip(names, [6, 4, 4, 7, 7, 7, 9, 5]))
    assert [i + 1 for i, n in enumerate(types) if n == "EMC"] == [4, 8, 9, 14]
    for j in (4, 8, 9, 14):
        y = centers[j - 1]
        assert pixel(430, y) == pixel(779, 455)  # beyond 10 month tick at x=421
        end = max(x for x in range(50, 990) if pixel(x, y) == pixel(779, 455))
        # Corroborate the hand-read arrow shafts and star at row 9.
        black = sum(max(pixel(x, y)) < 30 for x in range(end + 5, end + 25))
        blue = sum(
            b > r + 35 and r < 100
            for x in range(end + 6, end + 23)
            for dy in range(-5, 6)
            for r, g, b in [pixel(x, y + dy)]
        )
        assert (black >= 16) == (j != 9) and (blue > 15) == (j == 9)
    print("Figure 3", dict(Counter(types)), "EMC 4/8/14 arrows, 9 star")


def norm(s):
    return " ".join(" ".join(s.itertext()).split()).replace("–", "-")


def archive(raw, manifest):
    for f in manifest["sources"]:
        if f["sha256"]:
            data = (raw / f["file"]).read_bytes()
            assert hashlib.sha256(data).hexdigest() == f["sha256"], f["file"]
    papers = manifest["reports"]
    for k in ["0", "14", "35", "47", "138", "158", "early"]:
        root = ET.parse(raw / papers[k]["file"])
        assert root.findtext('.//article-id[@pub-id-type="doi"]') == papers[k]["doi"]
        if k not in ("0", "early"):
            assert papers["0"]["doi"] in norm(root.find(".//ref-list"))
        tokens = {
            "0": [
                "4 (7)",
                "12 out of 58",
                "months",
                "11.7 (10.9 to 12.4)",
                "1 complete response in 46",
                "13% in phase II",
            ],
            "14": ["4 ESMCS", "1 PR in ESMCS", "33 SDs among 46", "21%"],
            "35": ["ORR: 13%", "5.6 months", "NCT03277924"],
            "47": ["11.7% (10.9-12.4)", "5.9m (3.0-8.1)", "ECM :4 (8%)", "33%", "30%"],
            "138": ["1/4 emCS", "6/13", "20%", "59"],
            "158": ["68 patients", "21%", "24 months"],
            "early": ["one RECIST and two Choi", "four patients with EMC"],
        }
        body = norm(root.getroot())  # JATS may place tables after the article body
        for token in tokens[k]:
            assert token in body, (k, token)
        if k == "0":
            rows = [
                [norm(c) for c in tr]
                for tr in root.findall('.//table-wrap[@id="T1"]//tr')
            ]
            assert [r[1:] for r in rows if r[0].startswith("Extraskeletal")] == [
                ["0", "4 (7)"]
            ]
            assert [r[1:] for r in rows if r[0].startswith("Median age")] == [
                ["38 (25-78)", "43 (19-77)"]
            ]
        if k == "47":
            cells = [norm(c) for c in root.findall(".//table-wrap//tr")[1]]
            assert cells[3] == "50" and cells[6].startswith("11.7%")
    early = ET.parse(raw / "review.xml")
    ref = next(norm(r) for r in early.findall(".//ref") if norm(r).startswith("62."))
    assert "phase II" in ref and "2019" in ref and papers["Ib"]["doi"] in ref
    assert papers["Ib"]["doi"].encode() in (raw / "early.pdf").read_bytes()
    indexed = json.loads((raw / "conference.json").read_text())["message"]["items"]
    titles = {item["DOI"].lower(): item["title"][0] for item in indexed}
    assert "phase II" in titles[papers["prelim"]["doi"].lower()]
    assert "phase I part" in titles[papers["Ib"]["doi"].lower()]
    assert not json.loads((raw / "registry.json").read_text())["hasResults"]
    pm = ET.parse(raw / "pubmed.xml")
    assert len(pm.findall("PubmedArticle")) == 6 and not pm.findall(
        ".//CommentsCorrections"
    )
    figure3((raw / "article.pdf").read_bytes())
    print("Verified source hashes, article anchors, public record and figure")


if __name__ == "__main__":
    manifest = json.loads(Path("sources.json").read_text())
    with open("checks.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len({r["id"] for r in rows}) == len(rows)
    assert all(None not in r and all(r.values()) for r in rows)
    assert all(
        r["report"] in {p["doi"] for p in manifest["reports"].values()} for r in rows
    )
    print("Checks", len(rows), dict(Counter(r["status"] for r in rows)))
    arithmetic()
    if len(sys.argv) == 2:
        archive(Path(sys.argv[1]), manifest)
