"""Within-report consistency of stated disease-specific survival times and point estimates."""

import argparse
import csv
import hashlib
import itertools
import json
import re
import subprocess
import sys
import urllib.request
from decimal import Decimal as D
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
PIN = {r["key"]: r for r in json.loads((HERE / "clinical/sources.json").read_text())}
GROUPS = {
    "Results": "all",
    "Patients without metastases at diagnosis": "localized",
    "Patients with metastases at diagnosis": "metastatic",
}


def read_source(key, cache):
    if cache:
        raw = (cache / key).read_bytes()
    else:
        with urllib.request.urlopen(PIN[key]["url"], timeout=50) as reply:
            raw = reply.read()
    if hashlib.sha256(raw).hexdigest() != PIN[key]["sha256"]:
        raise ValueError(
            f"Source changed for {key}. Recheck the public version before use."
        )
    root = ET.fromstring(raw)
    results = next(
        x for x in root.findall("body/sec") if x.findtext("title") == "Results"
    )
    return {
        GROUPS[x.findtext("title")]: " ".join(
            " ".join("".join(p.itertext()).split()) for p in x.findall("p")
        )
        for x in [results] + results.findall("sec")
        if x.findtext("title") in GROUPS
    }


def verify(r, parts):
    k, g = r["article"], r["group"]
    if r["median"]:
        matches = re.findall(
            r"median (?:disease[- ]specific survival|DSS).{0,55}?([0-9.]+) months \(IQR, ([0-9.]+)–([0-9.]+)\)",
            parts[g],
            flags=re.IGNORECASE,
        )
        assert matches == [(r["median"], r["q1"], r["q3"])], (k, g, matches)
    else:
        assert (k, g) == ("PMC12398172", "localized")
        assert "38 (25.8–71)" in parts["all"]
    if g == "all" or (g == "metastatic" and k != "PMC12398172"):
        if k == "PMC12398172":
            fragment = (
                "rates at 1, 2, and 5 years were 96.4%, 95.0%, and 88.6%, respectively"
            )
            assert [r["s12"], r["s24"], r["s60"]] == ["96.4", "95.0", "88.6"]
        else:
            fragment = f"was {r['s12']}% at 1 year, {r['s24']}% at 2 years, and {r['s60']}% at 5 years"
        assert fragment in parts[g]
    if g != "all":
        text = parts["all"] if k == "PMC12398172" else parts["metastatic"]
        pairs = re.findall(
            r"(?:5-year disease-specific survival,? |5-year DSS )([0-9.]+)% \[95% [^\]]+\] vs\. ([0-9.]+)%",
            text,
        )
        assert r["s60"] in {pair[int(g == "localized")] for pair in pairs}, (
            k,
            g,
            pairs,
        )


def incompatible(months, threshold, t, s):
    late = D(months) + D(".5") < t and s - D(".05") > threshold
    early = D(months) - D(".5") > t and s + D(".05") < threshold
    return late or early


def analyze(r):
    points = [(t, D(r[f"s{t}"])) for t in [12, 24, 60] if r[f"s{t}"]]
    assert all(0 <= s <= 100 for t, s in points)
    assert all(b[1] <= a[1] for a, b in itertools.pairwise(points))
    if not r["median"]:
        assert not r["q1"] and not r["q3"]
        return ("absent",) * 3
    assert D(r["q1"]) <= D(r["median"]) <= D(r["q3"])
    return tuple(
        "/".join(str(t) for t, s in points if incompatible(r[q], p, t, s)) or "-"
        for q, p in [("q1", 75), ("median", 50), ("q3", 25)]
    )


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Use enabled assertions")
    p = argparse.ArgumentParser()
    group = p.add_mutually_exclusive_group()
    group.add_argument("--raw", type=Path)
    group.add_argument("--fetch", action="store_true")
    args = p.parse_args()
    assert incompatible("16", 50, 12, D(45)) and incompatible("9", 50, 12, D(55))
    assert not incompatible("11.5", 50, 12, D(77)) and not incompatible(
        "9", 50, 12, D("50.0")
    )
    with (HERE / "landmarks.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    articles = sorted({x["article"] for x in rows})
    assert len(articles) == 3 and len(rows) == 9
    answers = {}
    for k in articles:
        batch = {r["group"]: r for r in rows if r["article"] == k}
        assert set(batch) == set(GROUPS.values())
        assert int(batch["all"]["people"]) == sum(
            int(batch[g]["people"]) for g in ["localized", "metastatic"]
        )
        if args.raw or args.fetch:
            parts = read_source(k, args.raw)
            for r in batch.values():
                verify(r, parts)
        for name, r in batch.items():
            answers[k, name] = analyze(r)
            print(k, name, "Q1 / median / Q3 at conflicting months", answers[k, name])
    assert [
        sum(x[j] not in ("-", "absent") for x in answers.values()) for j in range(3)
    ] == [5, 6, 2]
    assert answers["PMC11905765", "localized"] == ("-", "-", "60")
    assert answers["PMC11905765", "metastatic"] == ("-", "-", "-")
    independent = subprocess.check_output(
        [sys.executable, str(HERE / "independent.py")], text=True
    )
    assert independent == (HERE / "independent.tsv").read_text(encoding="utf-8")
    check = {
        (r["location"].split()[0], int(r["n"]), int(r["quantile"]), r["landmark_month"])
        for r in csv.DictReader(independent.splitlines(), delimiter="\t")
    }
    assert check == {
        (r["article"], int(r["people"]), q, t)
        for r in rows
        for q, s in enumerate(analyze(r), 1)
        for t in s.split("/")
        if t.isdigit()
    }
