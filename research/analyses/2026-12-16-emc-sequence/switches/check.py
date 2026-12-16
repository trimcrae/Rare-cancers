"""Verify the cabozantinib paired figure counts and prior therapy evidence."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from itertools import product
from pathlib import Path

base = Path(__file__).resolve().parent


def article(raw, k):
    from lxml import etree

    return etree.parse(str(raw / k))


def text(n):
    return " ".join(" ".join(n.itertext()).split())


def cue(raw, k):
    if k.endswith("ep"):
        import pymupdf

        with pymupdf.open(raw / k, filetype="pdf") as doc:
            l = [" ".join(p.get_text().split()) for p in doc]
    else:
        l = [
            text(n)
            for n in article(raw, k).xpath("//body//p[not(ancestor::table)]|//body//tr")
        ]
    d = r"myxoid[\s-]*chondro|extraskeletal chondro|NR4A3|\bEMC\b"
    a = r"anlotinib|apatinib|regorafenib|fruquintinib|cabozantinib|XL184|sunitinib|sorafenib|pazopanib"
    f = [
        x
        for x in l
        if re.search(d, x, re.IGNORECASE) and re.search(a, x, re.IGNORECASE)
    ]
    return len(f), sum(
        len({v.lower() for v in re.findall(a, x, re.IGNORECASE)}) >= 2 for x in f
    )


def paired(raw):
    import numpy as np
    import pymupdf
    from PIL import Image

    with Image.open(raw / "279fig1.jpg") as im:
        b = np.array(im).astype(int)
    assert b.shape == (928, 699, 3)
    with pymupdf.open(raw / "af2.pdf") as d:
        p = pymupdf.Pixmap(d, d[0].get_images()[0][0])
        a = np.frombuffer(p.samples, dtype=np.uint8).reshape(2445, 2125, 3).astype(int)
    # Row order and legend text verified visually across the two images.
    prev = None
    for x, threshold, pos in product((366, 367), (70, 82, 95), (91, 92, 93)):
        z = np.where(np.ptp(a[:2170, x, :], axis=1) > threshold)[0]
        groups = np.split(z, np.where(np.diff(z) > 1)[0] + 1)
        assert len(groups) == 54
        rows = []
        palette = np.array(
            [[160, 0, 0], [255, 160, 64], [84, 160, 255], [128, 128, 128]]
        )
        for i, yi in enumerate(groups):
            y = int(yi.mean())
            rgb = np.median(a[y - 3 : y + 4, x], axis=0)
            assert abs(rgb[0] - rgb[2]) > 60
            prior = "yes" if rgb[2] > rgb[0] else "no"
            j = round(20.4 + i * 8.88)
            s = np.median(b[j - 1 : j + 2, pos], axis=0)
            diff = np.max(np.abs(palette - s), axis=1)
            assert diff.min() < 58
            outcome = ("PR", "SD", "PD", "no_scan")[diff.argmin()]
            rows.append((prior, outcome))
        assert prev is None or rows == prev
        prev = rows
    return rows


def check(rows):
    assert len(rows) == 54
    assert Counter(rows) == Counter(
        {
            ("yes", "PR"): 3,
            ("yes", "SD"): 11,
            ("yes", "PD"): 2,
            ("yes", "no_scan"): 3,
            ("no", "PR"): 3,
            ("no", "SD"): 22,
            ("no", "PD"): 7,
            ("no", "no_scan"): 3,
        }
    )
    assert rows[0] == ("no", "PR")
    assert rows[1:3] == [("yes", "PR")] * 2
    assert [round(300 / n, 1) for n in (19, 35)] == [15.8, 8.6]
    assert sum((51, 54, 17, 2)) == 124
    assert [round(n * 100 / 124, 1) for n in [51, 54, 17, 2]] == [41.1, 43.5, 13.7, 1.6]
    assert sum((56, 28, 7, 33)) == 124 and sum((4, 7, 2, 5, 3, 3, 9)) == 33
    assert sum([17, 107]) == sum([18, 106]) == 124
    assert 99 * 28 > 86 * 31 + 3 and (99 - 10) * 28 > 78 * 31
    print("54 published row pairs and both count checks passed")


def sources(raw):
    from zipfile import ZipFile

    import pymupdf
    from lxml import etree

    def j(k):
        return json.loads((raw / k).read_text())

    for k, m in json.loads((base / "sources.json").read_text()).items():
        if "sha256" in m:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"], k
    for i in range(3):
        assert (raw / f"af{i}.pdf").read_bytes() == (
            raw / f"ccr-21-2480_supps{3 - i}.pdf"
        ).read_bytes()
    for k in ("PMC8776602.2.xml", "PMC8776602"):
        s = text(article(raw, k).getroot())
        for q in [
            "single-agent TKI as initial therapy",
            "extraskeletal myxoid chondrosarcoma",
            "experienced a PR after 10 cycles of therapy and remains on study after 99 cycles",
            "Eighteen patients had previously received a VEGFR-targeting TKI and 1 had received bevacizumab",
            "15.8% vs. 8.6%",
            "progressed on single-agent cediranib",
            "after 98 cycles of therapy",
        ]:
            assert q in s, (k, q)
    paper = text(article(raw, "PMC8776602.2.xml").getroot())
    for sentence in [
        "including 2 of the 6 patients with confirmed PRs",
        "patient with UPS who achieved a confirmed PR on cabozantinib",
        "patient 1010016 with ASPS",
        "Patient 1010003, with an EMC",
        "patient 1010003, EMC",
        "21/54 (38.9%) patients completing 6 or more cycles",
    ]:
        assert sentence in paper, sentence
    with pymupdf.open(raw / "protocol.pdf") as d:
        s = " ".join(" ".join(p.get_text() for p in d).split())
        for q in [
            "prior VEGFR-TKI therapy",
            "28-day cycle",
            "Duration of overall response",
            "counting of the cycle days continues",
        ]:
            assert q in s, q
    resp = j("cabok")["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][0]
    assert "86 months and 3 days" in resp["timeFrame"]
    assert resp["denoms"][0]["counts"][0]["value"] == "54"
    assert j("fy")["protocolSection"]["designModule"]["enrollmentInfo"] == {
        "count": 124,
        "type": "ACTUAL",
    }
    assert not any(j(k)["message"]["total-results"] for k in ("ccor", "fcor"))
    for k in ("ca_pub", "fpub"):
        assert not any(
            "errat" in n.get("RefType", "").lower()
            for n in article(raw, k).xpath("//CommentsCorrections")
        )
    a = article(raw, "PMC11456709")
    s = text(a.find("body"))
    for q in [
        "All patients had received TKI treatment",
        "extra skeletal myxoid chondrosarcoma",
        "1 51 34.7%",
        "2 54 40.3%",
        "3 17 9.7%",
        "4 2 1.6%",
        "No 18 14.5% 5.7 (4.2–7.2) Yes 106 85.5%",
    ]:
        assert q in s, q
    with ZipFile(raw / "OS-16-2380-s001.docx") as z:
        ss = [
            text(t)
            for t in etree.fromstring(z.read("word/document.xml")).xpath(
                "//*[local-name()='tbl']"
            )
        ]
    assert (
        "17(13.7%)" in ss[0] and "Cabozantinib" in ss[1] and "No 17 1 Yes 107" in ss[2]
    )
    ids = {
        r["pmcid"]
        for i in range(3)
        for r in j("ep" + str(i))["resultList"]["result"]
        if "pmcid" in r
    }
    with (base / "screen.csv").open() as f:
        recs = list(csv.DictReader(f))
    assert ids == {r["source"].removesuffix("ep") for r in recs}
    for r in recs:
        k = r["source"]
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k
        assert cue(raw, k) == (int(r["both"]), int(r["multiple"])), k
    print("Source evidence checked", len(recs))


if __name__ == "__main__":
    with (base / "pairs.csv").open() as f:
        rows = [(p["prior_VEGF"], p["chart_result"]) for p in csv.DictReader(f)]
    check(rows)
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        assert paired(raw) == rows
        sources(raw)
