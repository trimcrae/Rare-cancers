"""Recount printed panels independently. Optional archive mode needs PyMuPDF."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from itertools import groupby
from math import comb, dist
from pathlib import Path

HASHES = {
    "pdf": "9836df1c87f2f8145ee70becde0d33c7ac68f1cd8b8059260b7212b7a4e499a4",
    "sup1": "0a60664455751c65dcc427a37d1211269223bd628aa351fa78925270592e7854",
    "protocol": "be66c681423698e67e1f03e3a1572c345bbcec07f76a6ad54f167c6084f4106d",
    "paper": "ecb14f2a07617b25636b0dc8b87becdf096a47b679ef5a5f4d4026f3540cfe7e",
    "registry": "9cf2193f63ac010196bd82f3b210e2e38b0980b5495b55695f068f385d53092f",
    "fig1": "e02e3b8f560549e3ff47d7f38d170977465534305942edae3c27ed549688281c",
}


def archive(raw, rows):
    import pymupdf

    for name, digest in HASHES.items():
        assert hashlib.sha256((raw / name).read_bytes()).hexdigest() == digest
    paper = ET.parse(raw / "paper")
    first, second = list(paper.iter("table"))[:2]

    def table(t):
        return [
            ["".join(c.itertext()).strip() for c in r]
            for r in t.iter("tr")
            if len(r) == 2
        ]

    t = table(first)
    diagnoses = dict(
        t[t.index(["Diagnosis", ""]) + 1 : t.index(["Prior lines of therapy", ""])]
    )
    assert sum(int(a.split()[0]) for a in diagnoses.values()) == 55
    assert diagnoses["Extraskeletal myxoid chondrosarcoma"] == "3"
    assert diagnoses["Leiomyosarcoma, total (uterine; nonuterine)"] == "11 (8; 3)"
    assert dict(t)["Anti-VEGF therapy/TKI therapy"] == "19"
    assert [
        v.split()[0]
        for k, v in table(second)
        if k
        in (
            "Complete response",
            "Partial response",
            "Stable disease",
            "Progressive disease",
        )
    ] == ["0/54", "6/54", "33/54", "9/54"]
    prose = "".join(paper.getroot().itertext())
    assert "15.8% vs. 8.6%" in prose and "one-sided P = 0.35" in prose
    reg = json.loads((raw / "registry").read_bytes())
    m = reg["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][0]
    assert m["title"].startswith("Objective Response")
    assert m["denoms"][0]["counts"][0]["value"] == "54"
    assert m["classes"][0]["categories"][0]["measurements"][0]["value"] == "11.1"

    def pdf(name):
        return pymupdf.open(stream=(raw / name).read_bytes(), filetype="pdf")

    with pdf("protocol") as protocol:
        text = " ".join(" ".join(page.get_text() for page in protocol).split())
        for phrase in [
            "at least one cycle of therapy",
            "objective disease progression prior to the end of cycle 1",
            "unknown (not assessable, insufficient data)",
            "those who received no study medication",
            "response categories 4-9",
        ]:
            assert phrase in text, phrase
    with pdf("pdf") as main, pdf("sup1") as supp:
        a = pymupdf.Pixmap(main, 16)
        b = pymupdf.Pixmap(supp, 26)
        assert (a.width, a.height, b.width, b.height) == (875, 1161, 2125, 2445)

        def classify(im, x, start, end, palette):
            def colored(y):
                return sum(im.pixel(x, y)) < 615

            for on, ys in groupby(range(start, end), key=colored):
                if on:
                    run = list(ys)
                    rgb = im.pixel(x, run[len(run) // 2])
                    key = min(palette, key=lambda k: dist(rgb, palette[k]))
                    assert dist(rgb, palette[key]) < 45, (key, rgb)
                    yield key

        resp = {
            "PR": (165, 0, 0),
            "SD": (250, 160, 60),
            "PD": (85, 160, 250),
            "no_scan": (128, 128, 128),
        }
        two = {"1": (0, 0, 130), "0": (250, 63, 65)}
        for field, im, x, lo, hi, palette in [
            ("fig1a", a, 116, 17, 618, resp),
            ("s1b_prior_vegf", b, 366, 110, 2170, two),
            ("fig1d", a, 597, 447, 617, {"U": two["1"], "N": two["0"]}),
        ]:
            found = list(classify(im, x, lo, hi, palette))
            assert found == [r[field] for r in rows if r[field]], (field, found)
        # S1B *PR appears as white text inside colored bars. Count white
        # pixels inside mixed columns before the first wide background gap.
        # Check for a wide separation between blank bars and printed marks.
        marks = []
        for on, ys in groupby(
            range(110, 2170), key=lambda y: sum(b.pixel(366, y)) < 615
        ):
            if not on:
                continue
            core = list(ys)[2:-2]
            whites = gap = 0
            for x in range(366, 1580):
                if min(b.pixel(x, y)[1] for y in core) > 220:
                    gap += 1
                    if gap >= 12:
                        break
                else:
                    gap = 0
                    whites += sum(min(b.pixel(x, y)) > 220 for y in core)
            assert whites < 50 or whites > 300
            marks.append(str(int(whites > 300)))
        assert marks == [r["s1b_pr_star"] for r in rows]
        # Sample within C's 21 evenly spaced bars, avoiding white stars.
        c = {
            "EMC": (0, 0, 130),
            "ASPS": (0, 0, 0),
            "Syn": (160, 4, 80),
            "LMS": (0, 125, 160),
            "PNET": (125, 125, 125),
            "LPS": (193, 187, 11),
            "UPS": (120, 5, 155),
            "Spindle": (0, 87, 0),
            "Myoepith": (194, 94, 0),
        }
        for i, r in enumerate(rows[:21]):
            rgb = a.pixel(599, round(35 + 15.15 * i))
            assert dist(rgb, c[r["fig1c"]]) < 50, (i, rgb)
    print("Raw hashes, registry, tables, protocol, panel colors verified")


def main():
    with Path(__file__).with_name("bars.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert [int(r["position"]) for r in rows] == list(range(1, 55))
    assert all(r["s1b_pr_star"] == str(int(r["fig1a"] == "PR")) for r in rows)
    assert [i for i, r in enumerate(rows, 1) if r["fig1c"]] == list(range(1, 22))
    assert Counter(r["fig1a"] for r in rows) == {
        "PR": 6,
        "SD": 33,
        "PD": 9,
        "no_scan": 6,
    }
    assert Counter(r["fig1c"] for r in rows if r["fig1a"] == "PR") == {
        "ASPS": 2,
        "UPS": 2,
        "EMC": 1,
        "LMS": 1,
    }
    assert [r["position"] for r in rows if r["fig1c"] == "EMC"] == ["1"]
    assert rows[0]["s1b_prior_vegf"] == "0"
    assert Counter(r["fig1d"] for r in rows if r["fig1d"]) == {"U": 7, "N": 4}
    assert [r["fig1d"] for r in rows if r["fig1d"] and r["fig1a"] == "PR"] == ["U"]
    for prior, n, pct in [("1", 19, 15.8), ("0", 35, 8.6)]:
        group = Counter(r["fig1a"] for r in rows if r["s1b_prior_vegf"] == prior)
        assert group.total() == n and group["no_scan"] == group["PR"] == 3
        assert (group["SD"], group["PD"]) == ((11, 2) if prior == "1" else (22, 7))
        assert round(100 * group["PR"] / n, 1) == pct
        print("Prior VEGF", prior, n, group, pct)
    tail = sum(comb(19, k) * comb(35, 6 - k) for k in range(3, 7)) / comb(54, 6)
    assert round(tail, 2) == 0.35
    print("Exact one-sided conditional tail", tail)
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]), rows)


if __name__ == "__main__":
    main()
