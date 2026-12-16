"""Conditional bounds. Uses only aggregate data, with no actual patient reconstruction."""

import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from pathlib import Path


def arithmetic():
    pairs = [
        (k, n)
        for n in range(1, 25)
        for k in range(n + 1)
        if 129 * n <= 200 * k < 131 * n
    ]
    assert pairs == [(11, 17), (13, 20), (15, 23)]
    assert 17 * 100 / 20 == 85 and 1 + 17 + 2 == 20
    # 12 remain event-free before the first censoring, then 3 censored before next event.
    for final, early, expected in [
        (22, 20, (4, 6)),
        (23, 21, (4, 6)),
        (26, 24, (5, 5)),
    ]:
        emax = final - 12
        feasible = []
        for events in range(emax + 1):
            for censored in range(early - events + 1):
                r = early - events - censored
                if events + r == 0:
                    continue
                if F(r, r + events) < F(295, 1000) and F(early - events, early) >= F(
                    285, 1000
                ):
                    feasible.append((r, censored))
        assert (max(t[0] for t in feasible), min(t[1] for t in feasible)) == expected
        print(early, "at most still followed, at least censored", expected)
    # Existence at the bound for 18 months alone. C denotes an early censoring, E an event.
    for n, s in [(20, "C" * 6 + "E" * 10), (21, "C" * 5 + "E" * 8 + "C" + "E" * 3)]:
        p = F(1)
        for i, step in enumerate(s):
            if step == "E":
                p *= F(n - i - 1, n - i)
        assert n - len(s) == 4 and p == F(2, 7)
    assert [round(1200 / n, 1) for n in [22, 23]] == [54.5, 52.2]
    print("Rounded 65% candidates", pairs)


def originals(raw):
    data = json.loads(Path(__file__).with_name("sources.json").read_text())
    for k, row in data.items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == row["sha256"], k
    msg = json.loads((raw / "PAZ17").read_text())["message"]
    abstract = " ".join(re.sub("<[^>]+>", " ", msg["abstract"]).split())
    for s in [
        "20/24 pts",
        "17 (75%)",
        "13 months",
        "29% pts progression-free at 18 months",
        "65% CBR",
        "NCT02066285",
        "3 too early",
    ]:
        assert s in abstract, s

    def xml(k):
        return " ".join("".join(ET.parse(raw / k).getroot().itertext()).split())

    for s in [
        "26 patients entered",
        "23 met",
        "22 patients",
        "27 months",
        "NCT02066285",
    ]:
        assert s in xml("PAZ"), s
    assert "solitary fibrous tumour" in xml("axitinib")
    assert "prolonged disease stabilisation" in xml("PMC5568712")
    assert "29% of patients free of progression at 18 months" in xml("PMC6280406")
    assert len(json.loads((raw / "citing").read_text())["results"]) == 3
    assert (
        json.loads((raw / "work").read_text())["doi"]
        .lower()
        .endswith(msg["DOI"].lower())
    )

    def pdf(k):
        return [
            " ".join(t.split())
            for t in subprocess.check_output(["pdftotext", "-layout", raw / k, "-"])
            .decode()
            .split("\f")
        ]

    p = pdf("v8.pdf")
    assert "median PFS of 13 months. [39]" in p[63] and "11062-11062" in p[87]
    page = pdf("PAZsup")[5]
    for text in [
        "EWSR1+: 20 (0) 16 (0) 7 (3)",
        "TAF15+: 3 (0) 1 (0) 1 (0)",
        "Stable disease: 16 (0) 13 (0) 7 (0)",
    ]:
        assert text in page, text
    print(
        "Source hashes and text anchors checked. Mature curve heights use the linked prior analysis."
    )


if __name__ == "__main__":
    arithmetic()
    if len(sys.argv) > 1:
        originals(Path(sys.argv[1]))
