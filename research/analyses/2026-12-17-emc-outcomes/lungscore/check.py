"""Replay linked report and plot checks. Pass raw cache path for receipt and pixel checks."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

P = Path(__file__).resolve().parent


def rows(name):
    with (P / (name + ".csv")).open(encoding="utf-8") as f:
        ans = list(csv.DictReader(f))
        assert all(None not in r and all(r.values()) for r in ans)
        return ans


m = json.loads((P / "sources.json").read_text())["items"]
reports = dict(
    zip(
        [
            "PMID:32340113",
            "PMID:9711893",
            "10.2736/jjvd.22.105",
            "PMID:22446404",
            "PMID:41090518",
        ],
        [32, 9, 19, 25, 5],
        strict=True,
    )
)
checks = rows("checks")
assert [c["id"] for c in checks] == [f"lungscore-{i:02}" for i in range(1, 48)]
assert {r["report"] for r in checks} == {k.lower() for k in reports}
assert [c["report"] for c in checks if c["status"] == "publicly_corrected"] == [
    "pmid:41090518"
]
assert all(
    k in m and m[k].get("sha256")
    for r in rows("passages")
    for k in r["receipt"].split()
)
assert Counter(x["record"] for x in rows("references")) == reports
for k, n in reports.items():
    assert [
        int(x["reference"]) for x in rows("references") if x["record"] == k
    ] == list(range(1, n + 1))
    assert {x["area"] for x in rows("coverage") if x["record"] == k} == {
        "figures",
        "tables",
        "linked sources",
        "supplements",
        "text",
        "results",
    }
traces = defaultdict(list)
for r in rows("roc"):
    traces[r["panel"]].append(tuple(int(r[k]) for k in ("fp0", "tp0", "fp1", "tp1")))
targets = {"clinical": 0.6951, "CT": 0.7828, "combined": 0.9188, "size": 0.7590}
assert traces.keys() == targets.keys()
for p, ss in traces.items():
    x = y = total = 0
    for a, b, c, d in ss:
        assert a == x < c and y <= b <= d <= 139
        total += (c - a) * (b + d)
        x, y = c, d
    auc = total / (2 * 139 * 21)
    assert x == 21 and round(auc, 4) == targets[p]
    print(p, round(auc, 5))
assert min(abs(targets["CT"] - v) for v in (0.75, 0.81)) > 1 / 139 + 0.005
# Ordinary rounded lesion proportions, no sampling weights.
assert [
    (tp, tn)
    for tp in range(140)
    for tn in range(22)
    if round(tp / 139, 2) == 0.64 and round(tn / 21, 2) == 0.81
] == [(89, 17)]
assert (139 - 89, 21 - 17, 139 - 89 + 17) == (50, 4, 67)
assert (139 - 44, 21 - 15) == (95, 6)
assert max(b for a, b, _, _ in traces["size"] if a == 6) == 94
assert round(95 * 15 / (44 * 6), 2) == 5.40 and round((95 / 101) / (44 / 59), 2) == 1.26
assert round(105 * 11 / (34 * 10), 2) == 3.40
assert [round(i * 100 / 71, 1) for i in [47, 16, 8]] == [66.2, 22.5, 11.3]
assert 28 - (12 + 15) == 1 and 112 + 12 + 15 == 139 and 112 + 21 == 133
assert round((11 / 3 - 1) * 100) == 267
it = rows("interactions")
assert Counter(i["panel"] for i in it) == {"A": 8, "B": 8, "C": 8}
assert len({(i["panel"], i["feature"], i["present"]) for i in it}) == 24
for i in it:
    assert float(i["low"]) < float(i["OR"]) < float(i["high"])
    assert (float(i["low"]) > 1) == (i["present"] == "yes") and float(i["high"]) > 1

# Airway chronology and spirometry
assert [81 - y for y in [67, 71, 76]] == [14, 10, 5]
assert [round((b / a - 1) * 100) for a, b in [(0.76, 1.60), (0.60, 1.30)]] == [111, 117]
assert round(0.76 / 0.383, 2) == 1.98 and 78 / 2 == 39
assert (date(1993, 2, 9) - date(1993, 2, 4)).days == 5
assert (date(1997, 7, 15) - date(1993, 2, 9)).days > 1461
# Table 2 grouped dogs. Ages in months. Index last.
ages = [132, 168, 204, 144, 36, 18, 36, 72, 20, 84, 156, 5]
assert min(ages[:-1]) == 18 and max(ages) == 204
assert [round(sum(ages[:n]) / (12 * n), 3) for n in (11, 12)] == [8.106, 7.465]
assert [round(i / 12 * 100) for i in [10, 3, 2]] == [83, 25, 17]
assert 6 + 4 + 1 == len(ages) - 1 and 15 + 5 == 20


def normalized(e):
    return " ".join("".join(e.itertext()).split())


def integrate(im):
    # Independent red-line extraction. Ignore vertical jumps and text.
    yy = {}
    for x in range(160, 927):
        pix = []
        for y in range(90, 620 if x < 200 else 465):
            r, g, b = im.getpixel((x, y))[:3]
            if r - max(g, b) > 30:
                pix.append(y)
        if pix and max(pix) - min(pix) <= 4:
            yy[x] = sum(pix) / len(pix)
    ylist = [(772 - y) / 680 for y in yy.values()]
    n = len(ylist)
    print(
        n,
        sum(ylist) / n,
        (sum(ylist) - n * 2 / 680) / 768,
        (sum(ylist) + 768 - n + n * 2 / 680) / 768,
    )
    assert n >= 745
    assert 0.755 < (sum(ylist) - n * 2 / 680) / 768
    assert (sum(ylist) + 768 - n + n * 2 / 680) / 768 < 0.805


def raw_check(raw):
    for key, v in m.items():
        if v.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == v["sha256"]
            ), key
    for k in ["updates", "jpup", "kojup", "dogup", "mup"]:
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
    for k, n in [("PMC7230600", (5, 4, 32)), ("PMC13666548", (3, 0, 5))]:
        doc = ET.parse(raw / k)
        assert (
            tuple(len(doc.findall(".//" + tag)) for tag in ["fig", "table-wrap", "ref"])
            == n
        )
        assert not doc.findall(".//supplementary-material")
    assert "Correction added on May 21, 2026" in normalized(doc.getroot())
    assert "4th Edition, Volume 5" in (raw / "who").read_text()
    article = ET.parse(raw / "PMC7230600")
    table = article.findall(".//table-wrap")

    def lines(t):
        return [[normalized(cell) for cell in row] for row in t.findall(".//tr")]

    assert any(
        "Myxoid Chondrosarcoma" in r[1] and "5 (7.0)" in r[-1] for r in lines(table[1])
    )
    for row in [
        ["160", "139", "21"],
        ["59", "44", "15"],
        ["30", "28", "2"],
        ["133", "112", "21"],
    ]:
        assert row in [[v.split(" ")[0] for v in r[1:4]] for r in lines(table[2])], row
    reg = [r for r in lines(table[3]) if len(r) == 4 and r[1] and r[1] != "OR"]
    assert len(reg) == 14
    for term, est, ci, p in reg:
        lo, hi = map(float, re.split("[-–]", ci))
        assert 1 < lo < float(est) < hi and float(p.strip("<")) < 0.05, term
    abstracts = {
        e.findtext(".//PMID"): normalized(e)
        for k in ["pub", "pmref", "pm4"]
        for e in ET.parse(raw / k).iter("PubmedArticle")
    }
    for key, s in [
        ("12599237", "88% at 10 years"),
        ("1451062", "all patients but one"),
        ("7900708", "No objective responses"),
        ("15842543", "mesenchymal chondrosarcoma"),
        ("17676526", "resembled extraskeletal"),
        ("21469760", "skin cancer"),
    ]:
        assert s.lower() in abstracts[key].lower(), key
    for k, n, terms in [
        (
            "jp",
            3,
            ["0.76", "1.60", "0.60", "1.30", "78 gy", "february 4", "february 9"],
        ),
        ("dog", 7, ["synaptophysin ++", "nse ++", "fig. 4d", ">75%"]),
        ("koj", 5, ["7.8 years", "10/12", "origin of this", "20 months"]),
        ("mpdf", 3, ["article format has been updated", "8.9 cm"]),
    ]:
        st = subprocess.check_output(
            ["pdftotext", "-layout", str(raw / k), "-"]
        ).decode()
        assert st.count("\f") == n
        for s in terms:
            assert s in " ".join(st.lower().split()), s
    from PIL import Image

    with tempfile.TemporaryDirectory() as path:
        subprocess.run(
            [
                "pdfimages",
                "-f",
                "8",
                "-l",
                "8",
                "-png",
                str(raw / "pdf"),
                str(Path(path) / "f"),
            ],
            check=True,
        )
        im = Image.open(Path(path) / "f-000.png").convert("RGB")
    integrate(im)
    for p, ss in traces.items():
        channel = {"clinical": 2, "CT": 0, "combined": 1, "size": 2}[p]
        x0, y0, w, h = (255, 1601, 565, 565) if p == "size" else (159, 772, 768, 680)
        hits = []
        for a, b, c, d in ss:
            for i in range(a, c):
                x = round(x0 + w * (i + 0.5) / 21)
                y = round(y0 - h * (b + (d - b) * (i + 0.5 - a) / (c - a)) / 139)
                hits.append(
                    any(
                        rgb[channel] - max(rgb[:channel] + rgb[channel + 1 :]) > 15
                        for rgb in (
                            im.getpixel((i1, j1))
                            for i1 in range(x - 1, x + 2)
                            for j1 in range(y - 3, y + 4)
                        )
                    )
                )
        print("Native midpoint matches", p, sum(hits), len(hits))
        assert sum(hits) >= 19


if len(sys.argv) > 1:
    raw_check(Path(sys.argv[1]))
print("OK", len(checks), "checks", len(rows("coverage")), "coverage rows")
