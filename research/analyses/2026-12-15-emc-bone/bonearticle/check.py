"""Synthetic identifiability check. Times in tenths of months. No underlying patient data."""

import csv
import hashlib
import json
import re
import sys
from fractions import Fraction
from math import erfc, sqrt
from pathlib import Path

base = Path(__file__).resolve().parent
assert 2 + 11 + 8 == 21 and 18 + 20 == 38 and 21 + 38 == 59
assert 21 - 9 == 12 and 12 + 38 == 50
# Conditional site configurations with bone only, additional non-lung sites and lung overlap.
assert [59 - 7 - 14 + both for both in range(15)] == list(range(38, 53))
# Tsuchie Table I, eight columns in printed order
assert sum([13, 5, 10, 11, 31, 11, 18, 6]) == 105
assert sum([11, 5, 4, 10, 27, 9, 13, 5]) == 84
assert max(0, 84 + 19 - 105) == 0 and min(84, 19) == 19
controls = (
    [(10 * t if t != 28 else 281, 0, 1) for t in [*range(1, 30), *range(33, 46)]]
    + [(320, 0, 0)]
    + [(660, 0, 0)] * 7
)
treated = [(t, 1, 1) for t in [65, 165, 460, 470]] + [(660, 1, 0)] * 5
all_rows = sorted(controls + treated)


def km(rows):
    surv = Fraction(1, 1)
    med = None
    for i, (t, g, event) in enumerate(sorted(rows)):
        if t > 600:
            break
        if event:
            surv *= Fraction(len(rows) - i - 1, len(rows) - i)
            if med is None and surv * 2 <= 1:
                med = t
    return float(surv), med


def lr(rows):
    """Two-sided asymptotic log-rank for the illustration with no tied events."""
    assert len({x[0] for x in rows if x[2]}) == sum(x[2] for x in rows)
    assert not any(t == s and a != b for t, _, a in rows for s, _, b in rows)
    num = den = 0
    for i, (t, g, event) in enumerate(rows):
        if event:
            q = sum(b for _, b, _ in rows[i:]) / (len(rows) - i)
            num += g - q
            den += q * (1 - q)
    return erfc(abs(num) / sqrt(2 * den))


primary = [
    (t + (30 if i < 15 or t == 320 else 220 if i <= 32 else 360), g, d)
    for i, (t, g, d) in enumerate(all_rows)
]
assert km(all_rows)[1] == 281
assert round(km(primary)[0] * 100, 1) == 45.1
assert round(lr(all_rows), 4) == 0.0122
assert all(round(100 * n / 50, 1) != 14.7 for n in range(51))
for g, expected in [(0, 14.7), (1, 55.6)]:
    assert round(km([x for x in all_rows if x[1] == g])[0] * 100, 1) == expected
for survivors in range(8):
    # Relabel only solitary vs multiple in the non-radical group. The one censor stays multiple.
    solitary = controls[: 12 - survivors] + controls[43 : 43 + survivors]
    multiple = controls[12 - survivors : 43] + controls[43 + survivors :]
    assert sorted(solitary + multiple) == sorted(controls)
    assert len(solitary) == 12 and len(multiple) == 38
    assert abs(km(solitary)[0] - survivors / 12) < 1e-12
    if survivors in (3, 7):
        assert km(solitary)[0] > km(multiple)[0]
        assert round(km(multiple)[0] * 100, 1) == {3: 11.1, 7: 0.0}[survivors]
        assert (km(solitary)[0] > km(treated)[0]) == (survivors == 7)
        print(
            "Illustration, solitary non-radical vs radical",
            survivors,
            "/12 vs 5/9. Multiple",
            round(km(multiple)[0], 4),
        )
print(
    "Illustrative log-rank p from bone",
    round(lr(all_rows), 5),
    "and primary",
    round(lr(sorted(primary)), 5),
)
refs = list(csv.DictReader((base / "references.csv").open()))
meta = json.loads((base / "sources.json").read_text())
assert len(refs) == 26 and sum(bool(r["body_screened"]) for r in refs) == 7
assert sum(bool(r["pmid"]) for r in refs) == 14
assert all(
    "url" in r and "checked" in r and ("error" in r or "sha256" in r)
    for r in meta.values()
)
if len(sys.argv) == 1:
    sys.exit()
from lxml import etree, html

raw = Path(sys.argv[1])
for k, r in meta.items():
    if "sha256" in r:
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k


def data(k):
    return json.loads((raw / k).read_text())


def text(e):
    return " ".join("".join(e.itertext()).split())


cr = data("cr")["message"]
ep = data("ep")["resultList"]["result"][0]
assert cr["DOI"] == ep["doi"] == data("pre")["resultList"]["result"][0]["doi"]
assert ep["hasSuppl"] == ep["hasData"] == ep["hasPDF"] == ep["authMan"] == "N"
assert data("oa")["open_access"]["oa_status"] == "closed"
assert (
    len(data("crmore")["message"]["items"]) == 40 and len(data("scholar")["data"]) == 66
)
assert (
    data("oa")["cited_by_count"]
    == cr["is-referenced-by-count"]
    == data("epcite")["hitCount"]
    == 0
)
assert not data("ss")["citations"] and not data("oc")
assert all(not data(k)["studies"] for k in ("ct", "ctdoi", "cttokai"))
assert (
    not data("fig")
    and data("dc")["meta"]["total"]
    == data("dcdoi")["meta"]["total"]
    == data("zen")["hits"]["total"]
    == 0
)
a = etree.parse(str(raw / "a85")).xpath(
    '//PubmedArticle[MedlineCitation/PMID="40698671"]'
)[0]
assert a.findtext('.//ArticleId[@IdType="doi"]') == cr["DOI"]
for abstract in [text(a.find(".//Abstract")), " ".join(cr["abstract"].split())]:
    for s in (
        "59 patients",
        "21 patients",
        "38 patients",
        "Fourteen patients",
        "Seven patients",
        "45.1%",
        "28.1 months",
        "55.6% in nine",
        "14.7% in 50",
    ):
        assert s in abstract, s
    assert not re.search("chondrosarcom|NR4A3|\\bEMC\\b", abstract, re.IGNORECASE)
for row, x in zip(refs, cr["reference"], strict=True):
    assert row["doi"] == x["DOI"]
    k = row["body_screened"]
    if not k:
        continue
    s = (
        text(html.parse(str(raw / k)).xpath("//article")[0])
        if k.endswith("html")
        else text(etree.parse(str(raw / k)).find("body"))
    )
    assert int(
        bool(re.search(r"\bEMC\b|NR4A3|chondrosarcom|myxoid sarcoma", s, re.IGNORECASE))
    ) == int(row["emc_text"])
    if k == "PMC7439854html":
        assert all(
            v in s
            for v in [
                "118 patients",
                "105 patients",
                "≥5 cases",
                "Eighty-four patients",
                "bones in 19 patients",
            ]
        )
print("Abstract margins, metadata, reference and source hashes verified")
