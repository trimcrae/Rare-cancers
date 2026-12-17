"""Check the Xie comparisons. Optional source directory contains no public output."""

import csv
import hashlib
import json
import math
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from statistics import mean, median

base = Path(__file__).resolve().parent


def table(key):
    with (base / (key + ".csv")).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def verify():
    checks = table("checks")
    assert [r["id"] for r in checks] == [f"apafen-{i:02d}" for i in range(1, 40)]
    assert all(
        r["report"] == "pmid:32547189" and len(r) == 10 and all(r.values())
        for r in checks
    )
    coverage = table("coverage")
    assert {r["area"] for r in coverage} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert all(r["record"] == "PMID:32547189" and all(r.values()) for r in coverage)
    assert [r["locator"] for r in coverage if r["area"] == "figures"] == [
        f"Figure {i}" for i in range(1, 9)
    ]
    assert [r["number"] for r in table("references")] == list(map(str, range(1, 34)))
    assert len({r["url"] for r in table("passages")}) == 13
    assert [100 * a / 40 for a in (6, 6 + 7)] == [15, 32.5]
    severe = [12, 9, 3, 2]
    assert [round(i / 33 * 100, 1) for i in severe] == [36.4, 27.3, 9.1, 6.1]
    assert (max(severe), sum(severe)) == (12, 26) and max(severe) > 11
    assert round(11 / 28 * 100, 1) == 39.3 and round(11 / 33 * 100, 1) == 33.3
    se = math.log(25.77 / 1.87) / 3.92
    assert 0.003 < math.erfc(math.log(6.94) / (se * math.sqrt(2))) < 0.005
    pooled = math.prod((n - 1) / n for n in [31, 29, 28, 26, 25, 24, 21])
    assert [round(100 * p, 2) for p in (pooled, pooled * 32 / 33)] == [75.91, 73.61]
    # Figure 3. Printed numbers at risk and cumulative deaths at 3-month ticks.
    risk = [33, 30, 27, 23, 20, 16, 15, 14, 6, 5, 2, 2, 2, 2, 2, 1, 0]
    dead = [0, 1, 2, 5, 7, 7, 7, 7, 8, 9, 9, 9, 9, 9, 9, 10, 10]
    assert risk[5] < risk[0] / 2
    # Last contacts among the 23 who were alive at close.
    assert risk[0] - dead[-1] == 23
    assert risk[0] - risk[7] - dead[7] == 12
    lo = hi = Fraction(1)
    bounds = {}
    for i in range(1, len(risk)):
        n, k, d = risk[i - 1], risk[i], dead[i] - dead[i - 1]
        assert 0 <= d <= n - k
        lo *= Fraction(k, n - d)
        hi *= Fraction(k + d, n)
        bounds[3 * i] = (lo, hi)
    for t, v in [(12, 0.75), (21, 0.50), (27, 0.25)]:
        assert bounds[t][0] > v > bounds[t + 3][1]
    assert [round(float(x), 6) for t in (27, 30) for x in bounds[t]] == [
        0.257377,
        0.282655,
        0.102951,
        0.113062,
    ]
    print(
        "Verified packet, safety bounds, survival sensitivity and reverse follow-up ranges"
    )


def figures(d):
    import numpy as np
    from PIL import Image

    with tempfile.TemporaryDirectory() as w:
        subprocess.run(
            [
                "pdfimages",
                "-f",
                "5",
                "-l",
                "7",
                "-j",
                str(d / "pdf"),
                str(Path(w) / "pic"),
            ],
            check=True,
        )

        def pixels(i):
            with Image.open(Path(w) / f"pic-{i:03d}.jpg") as image:
                return np.array(image.convert("RGB"), dtype=np.int16)

        fig = pixels(0)
        ends = []
        palette = np.array(
            [
                [113, 150, 205],
                [56, 167, 161],
                [250, 129, 112],
                [198, 139, 207],
                [184, 136, 90],
            ]
        )
        for x in range(541, 541 + 33 * 120, 120):
            ink = np.flatnonzero(fig[935:3310, x].min(axis=1) < 230) + 935
            mid = fig[(ink.min() + ink.max()) // 2, x]
            ends.append(
                (
                    (ink.max() - 1887.5) / 18.5,
                    np.argmin(((palette - mid) ** 2).sum(axis=1)),
                )
            )
        assert len(ends) == 33
        assert Counter(color for h, color in ends if h >= 30) == {
            0: 3,
            1: 1,
            2: 1,
            4: 1,
        }
        assert 30.4 < min(h for h, _ in ends if h >= 30) < 30.6
        for i, months, t in [(1, 42, 2.37), (2, 48, 1.04)]:
            a = pixels(i)
            assert a.shape[:2] == (3771, 4499)
            mask = (a[:, :, 2] - a[:, :, 0] > 35) & (a[:, :, 0] < 200)

            def convert(x, months=months):
                return (x - 436.5) * months / (4429 - 436.5)

            x = np.flatnonzero(mask[209:298, 430:730].sum(0) > 77) + 430
            assert x[-1] - x[0] < 20 and abs(convert(np.median(x)) - t) < 0.05
            assert mask[209, 440 : int(x.min())].all()
            if i == 1:
                early = np.flatnonzero(mask[174:246, 490:575].sum(0) > 64) + 490
                assert abs(convert(np.median(early)) - 1.06) < 0.04
    print("Verified bar threshold and ordering of early curve falls")


def appendix(d):
    from docx import Document

    assert (d / "oldest").read_bytes() == (d / "waybackraw").read_bytes()
    data = Document(d / "oldest").tables[0]
    rows = [[c.text.strip() for c in row.cells][1:] for row in data.rows[1:]]
    assert len(rows) == 33 and all(len(r) == 12 for r in rows)
    ages = [int(r[1]) for r in rows]
    assert Counter(r[5] for r in rows) == {"1": 10, "2": 19, "3": 1, "4": 2, "5": 1}
    potential = sorted(
        (datetime(2020, 2, 2) - datetime.strptime(r[8], "%Y/%m/%d")).days / 30
        for r in rows
    )
    assert median(potential) == 21.1
    assert [round(potential[i - 1], 2) for i in (12, 20, 24)] == [14.57, 22.10, 22.97]
    assert (round(mean(ages), 2), median(ages), (max(ages) + min(ages)) / 2) == (
        40.91,
        41,
        44.5,
    )
    assert Counter(r[4] for r in rows) == {"0": 9, "1": 4, "2": 20}
    assert Counter(r[6] for r in rows) == {"0": 18, "1": 13, "2": 2}
    assert Counter(r[9] for r in rows) == {"SD": 22, "PR": 8, "PD": 3}
    assert sum(r[0] == "0" and r[6] == "0" for r in rows) == 13
    emc = [r for r in rows if r[0] == "4"]
    assert sorted((r[4], r[6], r[9]) for r in emc) == [
        ("0", "0", "PR"),
        ("2", "0", "PR"),
        ("2", "0", "SD"),
    ]

    def elapsed(r):
        return (
            datetime.strptime(r[11], "%Y/%m/%d") - datetime.strptime(r[8], "%Y/%m/%d")
        ).days

    assert [elapsed(r) for r in rows if r[1] == "17"] == [643]
    assert min(elapsed(r) for r in rows if r[-1] and r[9] == "PR") == 31
    intervals = sorted(elapsed(r) for r in rows if r[10] == "4")
    assert intervals == [32, 89, 171, 188, 327, 336, 383, 389, 487, 545, 636]
    assert median(intervals) == 336 and sum(t > 8 * 31 for t in intervals) == 7
    assert sorted(elapsed(r) for r in emc if r[10] == "4") == [327, 636]
    print("Verified appendix, exposure groups and intervals")


def sources(d):
    items = json.loads((base / "sources.json").read_text())["items"]
    for name, v in items.items():
        assert v.get("checked") and v["url"].startswith("https://")
        if v.get("sha256"):
            assert hashlib.sha256((d / name).read_bytes()).hexdigest() == v["sha256"], (
                name
            )
        else:
            assert v.get("error")

    def read(name):
        return json.loads((d / name).read_bytes())

    def doc(name):
        return ET.parse(d / name)

    def body(name):
        return " ".join("".join(doc(name).getroot().itertext()).split())

    art = doc("PMC7237692")
    assert [len(art.findall(".//" + tag)) for tag in ("fig", "table-wrap", "ref")] == [
        8,
        3,
        33,
    ]
    assert len(doc("s3").findall(".//{*}Key")) == 12
    assert read("changes")["message"]["total-results"] == 0
    assert (
        not doc("pubmed")
        .findall(".//PubmedArticle")[0]
        .findall(".//CommentsCorrections")
    )
    assert (
        read("registration")["protocolSection"]["designModule"]["enrollmentInfo"][
            "count"
        ]
        == 40
    )
    for k in ["00928525", "00464620", "02066285", "01330966", "02389244"]:
        assert read(k)["protocolSection"]["identificationModule"]["nctId"] == "NCT" + k
    assert "G3-4 adverse events (33%)" in body("PMC9697271")
    assert "mPFS of 7 mo, 6-mo PFS: 47%" in body("PMC10971225")
    assert "cells overexpressing ABCC1" in body("PMC2969180")
    edges = table("passages")
    ep = {r["id"] for r in read("epLinks")["citationList"]["citation"]}
    pb = {n.text for n in doc("pubLinks").findall(".//Link/Id")}
    ss = {i["citingPaper"]["externalIds"]["DOI"].lower() for i in read("ss")["data"]}
    oc = read("oc")
    assert (len(ep), len(pb), len(ss), len(oc)) == (11, 9, 10, 11) and pb <= ep
    assert ep == {r["pmid"] for r in edges[:11]} and ss <= {r["doi"] for r in edges}
    assert {r["doi"] for r in edges[11:]} <= ss
    labels = {
        prefix + r[k]
        for r in edges
        for k, prefix in [("pmid", "pmid:"), ("doi", "doi:")]
        if r[k]
    }
    assert all(labels.intersection(z["citing"].lower().split()) for z in oc)
    assert any(
        z.get("DOI", "").lower() == "10.2147/cmar.s253201"
        for z in read("chapter")["message"]["reference"]
    )
    print("Verified cached downloads and forward citation union")
    appendix(d)
    figures(d)


if __name__ == "__main__":
    verify()
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]))
