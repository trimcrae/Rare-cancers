"""Reproduce the public comparisons. Pass a scratch root to check cached files."""
from collections import Counter
import csv
from hashlib import sha256
import json
from math import erfc, sqrt
from pathlib import Path
import re
import sys
from urllib.parse import unquote
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check_decisions():
    decisions = {d["record"]: d for d in rows("decisions")}
    assert len(decisions) == len(rows("decisions")) == 20
    assert Counter(d["decision"] for d in decisions.values()) == {
        "Access exhausted": 18, "Open": 1, "Audited to available evidence": 1}
    assert decisions["PMID:22499307"]["decision"] == "Open"
    assert decisions["PMID:20496272"]["decision"] == "Audited to available evidence"
    checks = {c["id"]: c for c in rows("evidence")}
    assert len(checks) == len(rows("evidence")) == 45
    assert Counter(c["id"] for c in rows("challenge")) == Counter(checks.keys())
    for c in rows("challenge"):
        d = decisions[c["record"]]
        assert c["reader"] != d["reader"] and d["challenger"] != d["reader"]
        assert checks[c["id"]]["record"] == c["record"]
        assert (c["grade"] == "Major") == (c["id"] == "therapy62-208-03")
    for k, d in decisions.items():
        assert d["status"] in {"Inaccessible", "Partial"} and d["tier"] == "Tier 1"
        assert d["votes"] in {"PP", "HH", "SS", "UU"}
        assert int(d["new_checks"]) == sum(c["record"] == k for c in checks.values())
        assert {r["area"] for r in rows("coverage") if r["record"] == k} == {
            "text", "figures", "tables", "supplements", "linked sources", "results"}
    roots = {r["root"] for r in checks.values() if r["status"] == "conditional"}
    assert len(roots) == 4
    assert roots == {r["finding"] for r in rows("corrections")} == {r["root"] for r in rows("impact")}
    for r in rows("impact"):
        assert r["reader"] != r["challenger"]
        assert (r["grade"] == "Major") == (r["root"] == "ho-uptake-prognosis")
        assert (r["first_grade"] != r["second_grade"]) == (r["root"] == "mukherjee-three-prognosis")
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({unquote(r["url"]).casefold() for r in sources.values()}) == 125
    assert sum(bool(r["sha256"]) for r in sources.values()) == 114
    assert {r["record"] for r in sources.values()} == set(decisions)
    return sources


def logrank(a, b):
    """Sensitivity check from graphical steps, assuming no censoring or late entry."""
    score = variance = 0
    for t in sorted(set(a + b)):
        n1, n2 = sum(x >= t for x in a), sum(x >= t for x in b)
        n = n1 + n2
        d = a.count(t) + b.count(t)
        score += a.count(t) - n1 * d / n
        if n > 1:
            variance += n1 * n2 * d * (n - d) / (n * n * (n - 1))
    return erfc(abs(score) / sqrt(2 * variance))


def arithmetic():
    assert sum([34, 117, 20, 18, 23, 42]) == 254 == 154 + 100
    assert [round(100 * n / 254) for n in [154, 100]] == [61, 39]
    assert [x for x in range(255) if round(100 * x / 254) == 48] == [121, 122, 123]
    assert [154 - 78 - 11 - 20 - x for x in (13, 14)] == [32, 31]
    assert [round(100 * n / d) for n, d in [(40, 83), (35, 76)]] == [48, 46]
    assert sum([11, 8, 7, 4, 3, 3, 5]) == 41 and 3 / 5 == .6
    assert 19 - 16 == 3 and 4 * 12 == 48
    assert 15 + 13 + 3 == 31
    # Find all integer tables in the 31-person comparator under whole-percent rounding.
    for expected, solution in [([90, 76, 64, 94], (9, 1, 16, 5)), ([90, 95, 90, 95], (9, 1, 20, 1))]:
        fits = []
        for tp in range(11):
            for tn in range(22):
                fn, fp = 10 - tp, 21 - tn
                if (tp + fp) and (tn + fn):
                    values = [tp / 10, tn / 21, tp / (tp + fp), tn / (tn + fn)]
                    if [round(100 * x) for x in values] == expected:
                        fits.append((tp, fn, tn, fp))
        assert fits == [solution]
    # Separate experiments. Approximate x positions of visible falls, in days.
    a = [37, 47, 52, 58, 81, 126]
    b = [75, 75, 89, 132, 147, 167]
    control = [64, 72, 76, 80, 85, 94, 115, 121]
    radiation = [64, 100, 113, 115, 122, 140, 140]
    combined = [131, 163, 164, 165, 203, 226]
    p = [logrank(a, b), logrank(control, radiation),
         logrank(radiation, combined), logrank(control, combined)]
    assert all(x < y for x, y in zip(p, [.05, .05, .01, .001]))
    assert 164.5 - 115 == 49.5
    print("Graphical sensitivity only, unadjusted", [round(x, 5) for x in p])


def versions(scratch, sources):
    assert len(rows("versions")) == 85
    med = {}
    for r in rows("versions"):
        data = (scratch / r["file"]).read_bytes()
        assert len(data) == int(r["bytes"]) and sha256(data).hexdigest() == r["sha256"]
        if r["item"].startswith("MED"):
            pmid = r["item"][3:]
            entry, = [x for x in json.loads(data)["resultList"]["result"] if x["id"] == pmid]
            med[pmid] = entry
        if r["item"] == "cr19092376":
            assert json.loads(data)["message"]["reference"][8]["DOI"] == "10.1007/s00259-003-1353-4"
        if r["item"] == "refs":
            article, = [x for x in ET.fromstring(data).findall(".//PubmedArticle")
                        if x.findtext(".//PMID") == "15129700"]
            t = article.findtext(".//AbstractText")
            assert "31 patients" in t and "local relapse or metastatic disease" in t
            assert "90%, 76%, 64%, and 94%" in t and "90%, 95%, 90%, and 95%" in t
    assert len(med) == 20 and not med["19092376"].get("abstractText")
    assert "had no bearing on prognosis" in med["2090579"]["abstractText"]
    assert "was recommended" in med["22499307"]["abstractText"]
    objects = scratch / "emc-source-pool" / "priority1635" / "objects"
    bodies = {}
    captions = []
    for name, r in sources.items():
        if r["sha256"]:
            b = (objects / r["sha256"]).read_bytes()
            assert sha256(b).hexdigest() == r["sha256"] and len(b) == r["size"]
            bodies[name] = b
            # Visible text extraction alone drops caption strings in gallery data.
            if any(re.search(rb'FIGURE [1-9][.]",|FU[1-9]-[0-9]|"figureCaption"|data-fig-caption', s, re.I)
                   for s in re.findall(rb"<script[^>]*>(.*?)</script>", b, re.I | re.S)):
                captions.append(name)
    assert captions == ["S118"]
    t = bodies["S118"].decode()
    assert med["19092376"]["doi"] == sources["S118"]["doi"]
    assert sources["S118"]["doi"].lower() in t.lower()
    assert t.index("FIGURE 1.") < t.index("maximum SUV of 2.4") < t.index("FIGURE 2.")
    assert "maximum SUV of 1.0" in t and "lung background was 0.7" in t
    assert "most consistent with pulmonary metastases. The low SUV indicates a relatively good prognosis." in t
    assert sources["S068"]["url"].encode() in bodies["S067"]
    assert bodies["S068"].startswith(b"%PDF-") and b"%%EOF" in bodies["S068"][-4096:]
    for j in range(5):
        assert bodies[f"S{62+j:03}"].startswith(b"\x89PNG")
        assert sources[f"S{62+j:03}"]["url"][6:].encode() in bodies[f"S{56+j:03}"]


if __name__ == "__main__":
    sources = check_decisions()
    arithmetic()
    if len(sys.argv) == 2:
        versions(Path(sys.argv[1]), sources)
    print("20 reports, 45 comparisons, 18 access decisions, one available-only, one open")
