"""Reconcile printed tables. Add a local raw directory to repeat the text screen."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from statistics import median


def text(z):
    if hasattr(z, "getroot"):
        z = z.getroot()
    return " ".join(" ".join(z.itertext()).split())


def extract(x):
    groups = []
    for q in x.xpath("//table")[:4]:
        g = []
        for row in q.xpath(".//tr")[1:-1]:
            v = [text(z) for z in row if isinstance(z.tag, str)]
            g.append(
                (
                    float(v[1].split("/")[0]),
                    v[1][-1],
                    int(v[2]),
                    int(re.search(r"\((\d+)\)", v[-4])[1]),
                    v[-2][:2],
                )
            )
        groups.append(g)
    return groups


def verify(raw, screen):
    import pymupdf
    from lxml import etree, html

    for k, z in json.loads(Path("sources.json").read_text()).items():
        if "sha256" in z:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == z["sha256"], k
    x = etree.parse(str(raw / "pp5"))
    h = html.fromstring((raw / "ppmdpi").read_bytes())
    groups = extract(x)
    assert groups == extract(h)
    assert [len(q) for q in groups] == [9, 11, 8, 14]
    assert [sum(r[2] <= 1 for r in q) for q in groups] == [9, 9, 3, 5]
    assert [sum(r[2] <= 2 for r in q) for q in groups] == [9, 11, 4, 11]
    rows = [row for group in groups for row in group]
    assert Counter(r[1] for r in rows) == {"M": 29, "F": 13}
    ages = sorted(r[0] for r in rows)
    assert ages[20:22] == [14.8, 15.4] and sum(a >= 14 for a in ages) == 24
    for group, expect in cycles.items():
        assert sorted(r[3] for r in rows if r[-1] == group) == expect
    assert "Extrasceletal chondrosarcoma NIVO (2) 3 PD" in text(x.getroot())
    assert "1/1 with extraskeletal chondrosarcoma" in text(x.getroot())
    assert "pilot study were published in 2020" in text(
        x
    ) and "10.21873/anticanres.14738" in text(x.getroot())
    assert "soft tissue sarcoma (n=1)" in text(
        etree.parse(str(raw / "pedpub")).getroot()
    )
    for key in ["pppdf", "ppcurr"]:
        p = " ".join(
            subprocess.check_output(
                ["pdftotext", "-layout", str(raw / key), "-"], text=True
            ).split()
        )
        for s in [
            "37.7% (15/42)",
            "7 (range = 3–21)",
            "(ECOG > 2)",
            "(ECOG ≤ 2)",
            "Extrasceletal",
            "14/24",
            "13.6 years",
        ]:
            assert s in p, s
    assert not json.loads((raw / "pupd").read_text())["message"]["total-results"]
    assert json.loads((raw / "pcorr").read_text())["esearchresult"]["idlist"] == [
        "38473329"
    ]
    for z in screen:
        k = z["record"]
        path = raw / (k if z["type"] == "xml" else k + "pdf")
        assert hashlib.sha256(path.read_bytes()).hexdigest() == z["sha256"]
        if z["type"] == "xml":
            root = etree.parse(str(path))
            parts = [
                text(p)
                for p in root.xpath(
                    "//body//p[not(ancestor::table-wrap)]|//body//tr|//body//caption"
                )
            ]
        else:
            with pymupdf.open(path, filetype="pdf") as doc:
                parts = [p.get_text().replace("\n", " ") for p in doc]
        dg = r"\bnr4a[23]|\bEMCS?\b|\besmcs?\b|extra[- ]?skeletal|myxoid chondr|chon[- ]?dro[- ]?sar|myxoid chs|myxoid cs"
        rx = r"nivo[a-z]*|immunosarc|sunitinib|03277924|Martin.Broto"
        cues = [p for p in parts if re.search(dg, p, re.IGNORECASE)]
        assert int(z["diagnosis"]) == bool(cues)
        assert int(z["therapy"]) == any(re.search(rx, p, re.IGNORECASE) for p in parts)
        assert int(z["choi_and_diagnosis"]) == any(
            re.search(r"\bchoi\b", p, re.IGNORECASE) for p in cues
        )
        if k == "PMC9853527":
            assert any(
                "Extraskeletal myxoid chondrosarcoma" in p and "102" in p and "73" in p
                for p in parts
            )
        if k == "PMC7563993":
            assert any("one RECIST and two Choi" in p for p in parts)


cycles = {
    "CR": [7, 7, 8, 9, 12, 13, 16, 26, 26, 26, 27, 27, 48, 50, 51],
    "SD": [1, 12, 18, 20],
    "PD": [1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 6, 6, 9, 10, 11, 17, 27],
}
with Path("screen.csv").open() as f:
    records = list(csv.DictReader(f))
assert len({r["record"] for r in records}) == len(records) == 227
assert Counter(r["type"] for r in records) == {"pdf": 3, "xml": 224}
assert sum(r["diagnosis"] == r["therapy"] == "1" for r in records) == 87
assert {r["record"] for r in records if int(r["choi_and_diagnosis"])} == {
    "PMC7563993",
    "PMC7674086",
    "PMC10417069",
    "PMC9862566",
}
assert [(len(v), min(v), median(v), max(v)) for v in cycles.values()] == [
    (15, 7, 26, 51),
    (4, 1, 15, 20),
    (23, 1, 3, 27),
]
assert round(100 * 15 / 42, 1) == 35.7
assert sum(v < 3 or v > 21 for v in cycles["PD"]) == 9
if len(sys.argv) > 1:
    verify(Path(sys.argv[1]), records)
print("227 records screened, 42 treatment rows reconciled")
