"""Check a conditional reconstruction of crude aggregate odds in PMC9231369."""

import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
with (HERE / "table2.csv").open(encoding="utf-8") as f:
    rows = {
        k: (label, *map(float, numbers))
        for k, label, *numbers in list(csv.reader(f))[1:]
    }


def compatible(key):
    """Enumerate all positive integer 2x2 tables through 95, including rounding ties."""
    _, target, low, high, p = rows[key]
    for m in range(2, 94):
        for a in range(1, m):
            # For fixed first row and reference non-events d, OR decreases with b.
            for d in range(1, 95 - m):
                q = a * d / (m - a)
                start = max(1, math.ceil(q / (target + 0.005) - 1e-10))
                stop = min(95 - m - d, math.floor(q / (target - 0.005) + 1e-10))
                for b in range(start, stop + 1):
                    odds = q / b
                    se = math.sqrt(1 / a + 1 / (m - a) + 1 / b + 1 / d)
                    z = math.exp(1.959963984540054 * se)
                    if abs(odds / z - low) > 0.005 or abs(odds * z - high) > (
                        0.05 if key == "dose" else 0.005
                    ):
                        continue
                    pv = math.erfc(abs(math.log(odds) / se) / math.sqrt(2))
                    yield m, a, b + d, b, abs(pv - p) <= 0.005


def verify_files(folder, sources):
    for filename, meta in sources.items():
        if meta["status"] == 200:
            data = (folder / filename).read_bytes()
            assert len(data) == meta["bytes"]
            assert hashlib.sha256(data).hexdigest() == meta["sha256"], filename

    def read(name):
        return json.loads((folder / name).read_text())

    xml = ET.parse(folder / "PMC9231369")
    text = "".join(xml.getroot().itertext())
    assert "Data available within the article." in text
    assert text.lower().count("extraskeletal myxoid chondrosarcoma") == 1
    assert (
        "Ninety-five patients with STS were included for statistical analysis." in text
    )
    assert not xml.findall(".//supplementary-material")
    assert "lung" not in "".join(xml.find("body").itertext()).lower()
    t1, t2 = xml.findall(".//table-wrap")[:2]
    assert "3-month progression (n = 95)" in "".join(t2.find("caption").itertext())
    assert "4.21 [1.47–12.12]" in "".join(t2.itertext())
    assert "3.3 months (95% CI 2.6–5.1)" in text
    subtypes = "".join(t1.findall(".//tr")[6].itertext())
    counts = list(map(int, re.findall(r"(\d+) \(\d+%\)", subtypes)))
    assert counts == [28, 14, 12, 8, 7, 6, 13]
    foot = "".join(t1.find("table-wrap-foot").itertext())
    assert "Extraskeletal myxoid chondrosarcoma" in foot
    publisher = re.sub(r"<[^>]+>", " ", (folder / "mdpi").read_text())
    assert "28 (30%) 14 (15%) 12 (13%) 8 (9%) 7 (8%) 6 (6%) 13 (13%)" in publisher
    assert "Extraskeletal myxoid chondrosarcoma" in publisher
    assert "Data available within the article." in publisher
    assert all(
        "(n = 95)" in "".join(fig.itertext()) for fig in xml.findall(".//fig")[1:]
    )
    parsed = {}
    for tr in t2.findall(".//tr"):
        cells = ["".join(v.itertext()).strip() for v in tr]
        if len(cells) == 5 and re.match(r"\d", cells[1]):
            parsed[cells[0]] = list(map(float, re.findall(r"\d+\.\d+", cells[1]))) + [
                float(cells[2])
            ]
    for label, *stats in rows.values():
        assert parsed[label] == stats, label
    assert set(parsed) - {v[0] for v in rows.values()} == {"/1 mg/kg increase"}
    manifest = ET.parse(folder / "pmc_list")
    assert manifest.findtext("{*}IsTruncated") == "false"
    names = {x.text.split("/")[-1] for x in manifest.findall("{*}Contents/{*}Key")}
    assert names == {f"PMC9231369.1.{s}" for s in ("txt", "xml", "json", "pdf")} | {
        f"pharmaceutics-14-01224-g00{i}.jpg" for i in range(1, 5)
    }
    pre = read("pre_meta")["message"]
    assert pre["relation"]["is-preprint-of"][0]["id"] == "10.3390/pharmaceutics14061224"
    assert "95 STS and 23 BS" in pre["abstract"]
    assert len(read("hal_api")["response"]["docs"][0]["files_s"]) == 1
    assert not read("crossref")["message"]["relation"]
    assert read("updates")["message"]["total-results"] == 0
    assert not read("figshare")
    assert read("datacite")["meta"]["total"] == 0
    print(
        "Source digests, text, attachment list, metadata and univariate Table 2 verified. Figure artwork requires visual review."
    )


def audit():
    # Figure 1 and Figure 3 artwork transcribed from PDF pages 2 and 7.
    assert 124 - 3 - 2 - 1 == 118 and 118 - 23 == 95
    assert sum([28, 14, 12, 8, 7, 6, 13]) == 88
    assert sum([12, 8, 7, 6]) == 33
    assert 40 + 52 == 92
    hits = {k: list(compatible(k)) for k in rows}

    def totals(k):
        return {(m + n, a + b) for m, a, n, b, _ in hits[k]}

    assert len(hits["trough"]) == 4
    assert totals("trough") == {(92, e) for e in (40, 41, 51, 52)}
    assert totals("trough") & totals("bone") & totals("node") == {(92, 41), (92, 51)}
    assert [(a, b) for m, a, n, b, _ in hits["trough"] if (m, n) == (40, 52)] == [
        (24, 17)
    ]
    # Independent check with a single shared comparator in a 3-level predictor.
    hist = [
        (m, a, n, b, c, d, p, q)
        for m, a, c, d, p in hits["lms"]
        for n, b, e, f, q in hits["syn"]
        if m <= 28 and n <= 14 and c <= 53 and (c, d) == (e, f)
    ]
    assert hist == [(28, 14, 13, 4, 51, 23, True, True)]
    # Shared denominator is an assumption to test, not imposed in compatible().
    expected = {
        "dose": (41, 22, 51, 19),
        "trough": (40, 24, 52, 17),
        "bone": (29, 18, 63, 23),
        "node": (33, 20, 59, 21),
        "ps": (23, 15, 69, 26),
        "bmi": (44, 25, 48, 16),
        "albumin": (78, 34, 14, 7),
        "nlr": (38, 12, 54, 29),
    }
    for key, spec in expected.items():
        cases = [
            x
            for x in hits[key]
            if x[0] + x[2] == 92 and x[1] + x[3] == 41 and (key != "nlr" or x[0] <= 40)
        ]
        assert cases == [(*spec, True)], key
    assert (92, 41) not in totals("prev")
    assert [
        x
        for x in hits["prev"]
        if x[0] <= 36
        and x[2] <= 59
        and x[1] + x[3] <= 41
        and x[0] + x[2] - x[1] - x[3] <= 51
    ] == [(35, 15, 56, 25, True)]
    assert [x for x in hits["grade"] if x[0] <= 35 and x[2] <= 30] == [
        (34, 21, 28, 10, True)
    ]
    print(
        "D15: four matches through N=95, all at 92. At 40/52 the sole event pair is 24/17. Histology separately fits 41/92. Prior therapy needs a different margin."
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O for assertions.")
    audit()
    receipts = json.loads((HERE / "sources.json").read_text())
    assert all(
        x["url"].startswith("https://") and x["checked"].startswith("2026-12-15")
        for x in receipts.values()
    )
    if len(sys.argv) > 1:
        verify_files(Path(sys.argv[1]), receipts)
