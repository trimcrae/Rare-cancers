"""GEIS-32 design, interval comparisons and partial identification in the mixed cohort."""

import csv
import hashlib
import json
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from scipy.optimize import brentq
from scipy.stats import binom, binomtest, t

here = Path(__file__).resolve().parent


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def tail(p, first, gate, n, threshold):
    """Joint probability of continuing and finishing at or above threshold."""
    return sum(
        binom.pmf(i, first, p) * binom.sf(threshold - i - 1, n - first, p)
        for i in range(gate, first + 1)
    )


def limits(x, n):
    first, gate = (9, 1) if x == 4 else (18, 8)
    # Hypothetical inversion, placing all early futility stops below completions.
    stage = [
        brentq(lambda p, k=k, target=target: tail(p, first, gate, n, k) - target, 0, 1)
        for k, target in [(x, 0.025), (x + 1, 0.975)]
    ]
    prop = binomtest(x, n)
    p = x / n

    def interval(vals):
        return "–".join(f"{v * 100:.3f}" for v in vals)

    return {
        "population": {
            22: "EMC evaluated",
            23: "EMC modified",
            24: "EMC planned",
            26: "EMC started",
            31: "Typical SFT evaluated",
            35: "Malignant or dedifferentiated SFT evaluated",
        }[n],
        "fraction": f"{x}/{n}",
        "percent": f"{100 * p:.3f}",
        "printed": {22: "1–36", 31: "34–69", 35: "34–69"}.get(n, "Sensitivity only"),
        "exact": interval(prop.proportion_ci(0.95, method="exact")),
        "wilson": interval(prop.proportion_ci(0.95, method="wilson")),
        "binary_t": interval(
            t.interval(0.95, n - 1, p, (p * (1 - p) / (n - 1)) ** 0.5)
        ),
        "stage": interval(stage),
    }


rows = [limits(4, n) for n in (22, 23, 24, 26)] + [limits(18, n) for n in (31, 35)]
if "--write" in sys.argv:
    with (here / "intervals.csv").open("w") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
assert rows == read("intervals.csv")
assert [round(tail(p, 9, 1, 24, 3), 5) for p in (0.05, 0.25)] == [0.09313, 0.90284]
assert [round(tail(p, 18, 8, 46, 23), 5) for p in (0.4, 0.6)] == [0.09521, 0.90036]
assert round(binom.cdf(4, 22, 0.366), 5) == 0.05308
assert round(binom.pmf(18, 31, 0.7), 5) == 0.05355
assert (
    binomtest(4, 22).proportion_ci().low > 0.05 > binomtest(4, 23).proportion_ci().low
)
assert 26 + 36 + 34 == 96 and 22 + 35 + 31 == 88
assert 6 + 29 + 37 == 14 + 58 == 72 and 72 + 52 == 124 and 17 + 107 == 18 + 106 == 124
# All possible splits of 14 single-agent patients between 37 lung and 35 bone/both.
assert {37 - i for i in range(38) if 0 <= 14 - i <= 35} == set(range(23, 38))
assert {37 - i for i in range(38) if 0 <= 18 - i <= 87} == set(range(19, 38))
assert len(read("checks.csv")) == 24 and len(read("coverage.csv")) == 23
assert len({x["report"] for x in read("checks.csv")}) == 8
print(
    "GEIS design and six interval comparisons, site bounds and eight records verified"
)
if len(sys.argv) == 1 or "--write" in sys.argv:
    sys.exit()
base = Path(sys.argv[1])
for key, r in json.loads((here / "sources.json").read_bytes())["items"].items():
    data = (base / key).read_bytes()
    assert (
        len(data) == int(r["bytes"]) and hashlib.sha256(data).hexdigest() == r["sha256"]
    ), key
for number, total in [("02066285", 96), ("06202599", 124), ("03886311", 200)]:
    obj = json.loads((base / ("NCT" + number)).read_bytes())
    assert (
        set(obj) == {"protocolSection", "derivedSection", "hasResults"}
        and not obj["hasResults"]
    )
    p = obj["protocolSection"]
    assert p["identificationModule"]["nctId"] == "NCT" + number
    assert p["designModule"]["enrollmentInfo"]["count"] == total
    if total == 96:
        assert (
            "exact 95% confidence intervals"
            in p["descriptionModule"]["detailedDescription"]
        )
    if total == 124:
        assert (
            p["statusModule"]["completionDateStruct"]["date"]
            < p["statusModule"]["studyFirstSubmitDate"]
        )
    if total == 200:
        assert p["designModule"]["enrollmentInfo"]["type"] == "ESTIMATED"
abstracts = {
    r.findtext(".//PMID"): "".join(r.find(".//Abstract").itertext())
    for r in ET.parse(base / "trialpapers").findall("PubmedArticle")
    if r.find(".//Abstract") is not None
}
for k, tok in [
    ("31331701", "95% CI 1-36"),
    ("30578023", "95% CI 34-69"),
    ("32066540", "95% CI 34-69"),
    ("39356980", "January 2002 to July 2023"),
]:
    assert tok in abstracts[k]
for k, nct in [("PMC11456709", "NCT06202599"), ("PMC10206273", "NCT# 03886311")]:
    assert nct in "".join(ET.parse(base / k).getroot().itertext())
assert ET.parse(base / "PMC12504171").find('.//ref[@id="CR111"]') is not None
with zipfile.ZipFile(base / "OS-16-2380-s001.docx") as z:
    root = ET.fromstring(z.read("word/document.xml"))
    tabs = [" ".join(t.itertext()) for t in root.findall(".//{*}tbl")]
    assert any(all(s in t for s in ["14", "58", "49", "0.029"]) for t in tabs)
print("Original files, protocol versions and source anchors verified")
