"""Illustrative aggregate bounds for IMMUNOSARC I. No assumed patient links."""

import hashlib
import json
import re
import subprocess
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def check():
    # Only phase II, allowing all unknowns to count as failures.
    low, high = 64 - 52, 52
    known = 1 + 5 + 33
    assert known + 7 == 46 and known - 1 == 38
    assert F(high, known - 1 - low) == 2
    # Phase Ib includes two evaluable bone cases with at most two favorable results.
    assert 14 - 12 == 2 and 7 + 3 - 2 == 8
    assert F(high, known + 8 - 1 - low) == F(26, 17)
    # Full 12 and 52 denominators. Even a risk ratio rounding to 13 cannot
    # accommodate the number who met the endpoint in phase II alone.
    feasible = [
        (i, j)
        for i in range(low + 1)
        for j in range(1, high + 1)
        if 12.5 <= F(i * high, j * low) < 13.5
    ]
    assert feasible == [(3, 1), (6, 2), (9, 3), (12, 4)]
    # All complete-case tables under either possible phase Ib split and dropping
    # one of 65 participants from any of the three response-status categories.
    ratios = []
    odds = []
    zero_denominator = False
    for ib, absent in product((8, 9), ("benefit", "progressed", "unevaluable")):
        yes = known + ib - (absent == "benefit")
        no = 58 - known - ib - (absent == "progressed")
        for a, b in product(range(low + 1), repeat=2):
            c, d = yes - a, no - b
            if min(c, d) < 0 or a + b > low or c + d > high or not a + b:
                continue
            ratios.append(F(a * (c + d), (a + b) * c))
            if not b and a and d:
                zero_denominator = True
            if b and c:
                odds.append(F(a * d, b * c))
    assert max(ratios) == F(45, 34)
    assert max(odds) == F(22, 7)
    assert zero_denominator
    emc_median, cutoff = 461.42, 570.15
    assert emc_median < cutoff
    # Median of four forces at least the two smaller scores below the cutoff.
    print(
        "Max crude low/high benefit RR, phase II alone 2.0, with Ib",
        float(F(26, 17)),
        "complete cases",
        float(max(ratios)),
    )


def inspect(raw):
    from lxml import etree

    def obj(k):
        return json.loads((raw / k).read_text())

    def norm(s):
        return " ".join(s.split())

    def text(el):
        return norm(" ".join(el.itertext()))

    def pdf(k):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(raw / k), "-"], text=True
        ).split("\f")

    for key, meta in json.loads((HERE / "sources.json").read_text()).items():
        if "sha256" in meta:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == meta["sha256"]
            ), key
    cr = obj("cr22")["message"]
    assert cr["DOI"] == "10.1200/jco.2022.40.16_suppl.11549"
    index = obj("oa22")["abstract_inverted_index"]
    abstract = norm(re.sub("<.*?>", " ", cr["abstract"]))
    alt = " ".join(w for _, w in sorted((i, w) for w, ii in index.items() for i in ii))
    for s in [
        "NCT03277924",
        "65 soft-tissue sarcoma",
        "64 pts analyzed, 52",
        "570.15",
        "461.42 (n = 4)",
        "relative risk (RR): 13",
        "3.0-56.9",
        "response or stable disease vs patients with progressive disease as best response",
    ]:
        assert s in abstract, s
        assert s in alt, s
    assert obj("crupdate")["message"]["total-results"] == 0
    trial = etree.parse(str(raw / "trial"))
    body = text(trial.find("body"))
    for s in [
        "seven partial responses among 14 evaluable",
        "three had stable disease and four had progressive disease",
        "1 complete response in 46 evaluable",
        "5 partial responses (11%), 33 stabilizations (72%) and 7 progressions (15%)",
        "12 evaluable STS",
        "12 out of 58",
        "Extraskeletal myxoid chondrosarcoma 0 4 (7)",
        "Chondrosarcoma* 1 (6) 0",
    ]:
        assert s in body, s
    report = pdf("moura")
    assert "N=64" in report[9] and "65 STS patients" in report[16]
    assert "Extraskeletal myxoid chondrosarcoma 4 (6%) 3 (8%) 3 (9%)" in norm(
        report[44]
    )
    assert "ezh2" not in "".join(report).lower()
    assert len(obj("mdata")) == 9
    for i in range(6, 10):
        with ZipFile(raw / f"f{i}x") as z:
            s = text(etree.fromstring(z.read("word/document.xml")))
            assert "ezh2" not in s.lower()
    assert not obj("ct")["hasResults"]
    assert len(etree.parse(str(raw / "pub22a")).xpath("//PubmedArticle")) == 7
    assert obj("ssd")["externalIds"]["PubMed"] == "24703573"
    cited = obj("ssc")["data"]
    contexts = [s for item in cited for s in item["contexts"]]
    assert (
        len(cited) == 92
        and sum(bool(p["contexts"]) for p in cited) == 36
        and len(contexts) == 55
    )
    assert not re.search(
        r"lung|pulmon|chest|pleural|baseline|figure 2",
        " ".join(contexts),
        re.IGNORECASE,
    )
    assert (
        obj("s16")["data"][0]["citingPaper"]["externalIds"]["PubMedCentral"]
        == "5455204"
    )
    assert len(obj("s16")["data"]) == 1 and len(obj("op2016")) == 1
    assert len(obj("ssPaper")["response"]["results"]["result"]) == 10
    assert obj("openco")["response"]["header"]["total"]["$"] == 2
    print("Cached trial, correlative reports and citation search checked")


if __name__ == "__main__":
    check()
    if len(sys.argv) > 1:
        inspect(Path(sys.argv[1]))
