"""Recompute Oliveira Tables 2 and 4 and verify versioned original and citing records."""

import csv
import hashlib
import json
import sys
from collections import Counter
from math import prod
from pathlib import Path
from statistics import mean, median
from xml.etree import ElementTree as et

import numpy as np
from scipy.stats import chi2

here = Path(__file__).resolve().parent


def read(k):
    with (here / k).open() as f:
        return list(csv.DictReader(f))


rows = read("mayo.csv")


def get(k):
    return [r[k] for r in rows]


def n(k):
    return np.array([float(x) if x else np.nan for x in get(k)])


N = n("case")
os = n("last_month")
od = n("death") == 1
ms = n("metastasis_month")
md = np.isfinite(ms)
mt = np.where(md, ms, os)
size = n("size_cm")
factors = {
    "age": n("age") >= 45,
    "male": np.equal(get("sex"), "M"),
    "large": size >= 10,
    "high": n("high"),
    "mitosis": np.isin(N, [1, 3, 9, 11, 12, 13, 15, 18]),
    "atypia": np.isin(N, [1, 3, 9, 11]),
    "nondiploid": np.array(
        [0 if x == "D" else 1 if x else np.nan for x in get("ploidy")]
    ),
}


def logrank(t, d, x):
    """One degree of freedom, event before censor, hypergeometric variance for ties."""
    v = obs = 0
    for z in sorted(set(t[d & np.isfinite(x)])):
        e = (t == z) & d & np.isfinite(x)
        r = (t >= z) & np.isfinite(x)
        a = e.sum()
        m = r.sum()
        g = x > 0
        b = (r & g).sum()
        obs += (g & e).sum() - a * b / m
        v += a * (b / m) * (1 - b / m) * (m - a) / max(1, m - 1)
    return float(chi2.sf(obs**2 / v, 1))


def contrast(x):
    return [
        logrank(os, od, x),
        logrank(mt, md, x),
        logrank(mt, md, np.where(mt == 0, np.nan, x)),
    ]


def size_sensitivity():
    """Restrict to one missing and one upward crossing as one possible explanation."""
    matches = []
    for i in np.where(size < 10)[0]:
        for j in range(len(size)):
            if i == j:
                continue
            x = (size >= 10).astype(float)
            x[i] = 1
            x[j] = np.nan
            p = contrast(x)
            if [round(t, 3) for t in p[:2]] == [0.033, 0.027]:
                z = size.copy()
                z[i] = 10
                assert median(np.delete(z, j)) == 9.5
                matches.append((i + 1, j + 1))
    assert matches == [(8, 3), (8, 15)]
    print("Matching ordered pairs among 286 configurations", matches)
    for threshold in [size >= 10, size > 10]:
        # Shift only the censor recorded in the same month to just before the event.
        for t, d, censors in [(os, od, (18, 16)), (mt, md, (5, 17))]:
            ps = []
            for move in [(), censors[:1], censors[1:], censors]:
                ps.append(logrank(t - 0.01 * np.isin(N, move), d, threshold))
            print("Threshold sensitivity", threshold.sum(), min(ps), max(ps))


def cases():
    src = json.loads((here / "sources.json").read_bytes())
    ids = {x["doi"].casefold() for x in src["retrieved"].values() if x["doi"]}
    ledger = read("checks.csv")
    assert [x["id"] for x in ledger] == [f"eleven-{i:02}" for i in range(1, 42)]
    assert all(x["report"].casefold() in ids and all(x.values()) for x in ledger)
    links = read("citing.csv")
    assert len(links) == len({x["id"] for x in links}) == 113
    assert sum(bool(x["file"]) for x in links) == 50
    assert sum(int(x["blocks"] or "0") > 0 for x in links) == 48
    assert sum(int(x["blocks"] or "0") for x in links) == 74
    assert round(100 * 15 / 39, 1) == 38.5
    assert sum(size) == 202 and sorted(size)[10:13] == [9] * 3
    assert (
        sum(size >= 10) == 10
        and sum(od & (size >= 10)) == 5
        and sum(md & (size >= 10)) == 8
    )
    assert [min(ms[ms > 0]), max(ms[ms > 0])] == [4, 108]
    assert n("local_month")[[19, 20, 6]].tolist() == [3, 57.6, 96]
    assert np.array_equal(N, np.arange(1, 24))
    assert median(size) == 9 and round(mean(size), 2) == 8.78
    assert median(n("age")) == 50 and round(mean(n("age")), 2) == 50.09
    assert sum(size == 10) == 4 and N[size == 10].tolist() == [5, 9, 10, 13]
    assert (sum(od & (size == 10)), sum(md & (size == 10))) == (2, 3)
    assert Counter(get("sex")) == {"F": 12, "M": 11}
    assert Counter(get("ploidy")) == {"": 10, "D": 9, "A": 3, "T": 1}
    assert Counter(get("operation")) == {"W": 17, "M": 2, "A": 4}
    assert Counter(get("rt")) == {"": 13, "post": 8, "pre": 1, "both": 1}
    assert N[np.equal(get("chemo"), "pre")].tolist() == [15]
    assert sum(n("high")) == 7 and len(N) == 23 == 18 + 5
    assert N[ms == 0].tolist() == [3, 6, 15] and sum(md) == 11
    assert N[np.isfinite(n("local_month"))].tolist() == [7, 20, 21]
    assert sum(n("lung") == 1) == 9 and sum((n("lung") == 1) & (ms == 0)) == 2
    assert sum(od) == 5 and sum(~od & md) == 6 and (md[od]).all()
    assert round(mean(os) / 12, 2) == 9.25
    assert [min(os), max(os)] == [6, 282]
    risk = [int((os >= z).sum()) for z in sorted(os[od])]
    assert risk == [22, 20, 16, 12, 2]
    km = [prod(1 - 1 / v for v in risk[:k]) for k in [2, 4]]
    assert [round(100 * s) for s in km] == [91, 78]
    assert not any(120 < z <= 240 for z in os[od])
    assert not any(np.isfinite(ms) & (ms > os))
    print("Deaths at risk counts", risk, "Five and ten year survival", km)
    assert (4 / 11) * 100 > 36 and [4 - z for z in (1, 0)] == [3, 4] and 6 > 11 / 2
    assert (
        sum([15, 3, 3, 2, 3, 4, 1, 2, 1, 1, 1, 1, 1, 1]) == 39
        and round(100 * 21 / 39, 1) == 53.8
    )
    assert [round(100 * t / 18) for t in [16, 13, 5, 3]] == [89, 72, 28, 17]
    for row in read("tests.csv"):
        x = (size > 10) if row["factor"] == "strict" else factors[row["factor"]]
        results = [round(v, 6) for v in contrast(x)]
        assert results == [
            float(row[k]) for k in ("os", "mfs", "initially_localized")
        ], (row, results)
        if row["factor"] not in ["strict", "large"]:
            assert all(
                abs(a - float(row[b])) <= 0.00055
                for a, b in zip(results, ["published_os", "published_mfs"])
            )
    size_sensitivity()


def publisher(folder):
    import re

    from lxml import html

    def table(part):
        doc = html.parse(str(folder / part), html.HTMLParser(encoding="utf-8"))
        return [
            [" ".join("".join(v.itertext()).split()) for v in r]
            for r in doc.xpath("//tr")
        ]

    t = table("mayo2")
    assert len(t) == 24
    for r, (case, age, sex, site, cm, high, dna, tx, out) in zip(
        rows, t[1:], strict=True
    ):
        assert [r[k] for k in ["case", "age", "sex"]] == [case, age, sex]
        assert r["size_cm"] == cm.rstrip("†")
        assert (r["high"] == "1") == (high == "High")
        assert r["ploidy"] == (dna if dna in ("A", "D", "T") else "")
        assert (r["death"] == "1") == ("DOD" in out)
        assert (r["lung"] == "1") == ("lung" in (site + out).lower())
        assert r["operation"] == ("W" if "WLE" in tx else "M" if "ME" in tx else "A")
        assert (
            r["rt"]
            == {(0, 0): "", (1, 0): "pre", (0, 1): "post", (1, 1): "both"}[
                "PreRx" in tx, "postRx" in tx
            ]
        )
        assert (r["chemo"] == "pre") == ("PreChx" in tx)

        def elapsed(x):
            return [
                (float(u) * (12 if k == "yr" else 1))
                for u, k in re.findall(r"\(([0-9.]+) (mo|yr)\)", x)
            ]

        assert abs(elapsed(out)[-1] - float(r["last_month"])) < 0.001
        if "mets" in site.lower():
            assert r["metastasis_month"] == "0"
        elif "mets" in out.lower():
            assert abs(elapsed(out)[-2] - float(r["metastasis_month"])) < 0.001
        else:
            assert not r["metastasis_month"]
        if "Local recurrence" in out:
            assert abs(elapsed(out)[0] - float(r["local_month"])) < 0.001
        else:
            assert not r["local_month"]
    m = table("mayo3")
    assert len(m) == 15 and len(m[1]) == 19
    assert [sum("+" in y for y in x[1:]) for x in m[2:]] == [
        16,
        2,
        3,
        5,
        0,
        0,
        13,
        1,
        1,
        0,
        0,
        0,
        1,
    ]
    assert sum("f" in y for y in m[8][1:]) == 6
    assert [m[1][i] for i, x in enumerate(m[3]) if "+" in x] == ["2", "17"]
    q = table("mayo4")
    assert q[4][0] == "Tumor ≥10 cm"
    for i, r in zip([2, 3, 4, 5, 6, 10, 9], read("tests.csv")[:7], strict=True):
        assert q[i][1:] == [r["published_mfs"], r["published_os"]]


def archive(folder):
    publisher(folder)
    from lxml import html

    src = json.loads((here / "sources.json").read_bytes())
    for k, r in src["items"].items():
        if "sha256" in r:
            b = (folder / k).read_bytes()
            assert (
                len(b) == r["bytes"] and hashlib.sha256(b).hexdigest() == r["sha256"]
            ), k

    def doc(k):
        return et.parse(folder / k).getroot()

    def txt(k):
        return " ".join("".join(doc(k).itertext()).split())

    def js(k):
        return json.loads((folder / k).read_bytes())

    def article(k, uid):
        e = next(x for x in doc(k) if x.findtext(".//PMID") == uid)
        assert not any(
            "Erratum" in v.get("RefType", "")
            for v in e.findall(".//CommentsCorrections")
        )
        return " ".join("".join(e.find(".//Abstract").itertext()).split())

    a = article("pm", "7590695")
    for t in [
        "10 arising in soft tissues",
        "Four of 11 patients",
        "Two lesions developed in the fingers",
        "Four cases showed secondary bone destruction",
        "Four out of eight",
    ]:
        assert t in a, t
    assert (
        len(js("cr")["message"]["reference"]) == 32
        and js("cr")["message"]["reference"][1]["DOI"] == "10.1177/107110078400500207"
    )
    for k in ["updates", "indnote", "olinote"]:
        assert js(k)["message"]["total-results"] == 0
    assert len(js("oc")) == 41 and js("europe")["hitCount"] == 27
    assert "tumor size > or = 10 cm" in article("mayopm", "10955458")
    assert "16 patients" in article("mayopm", "11153986")
    doc2 = html.parse(str(folder / "mc"))
    assert "between 1970 and 1994" in " ".join(
        "".join(doc2.getroot().itertext()).split()
    )
    for k, v in [
        ("pmc3193646", "usually seen in the digits"),
        ("pmc6180899", "usually seen in the digits"),
        ("pmc2823018", "originate from soft tissues"),
        ("PMC10387953", "tumor sizes greater than"),
        ("PMC10756670", "diameter > 10 cm"),
        ("PMC4492482", "size (≥10 cm)"),
        ("PMC5351361", ">10 cm"),
        ("PMC8387072", "≥ 10 cm"),
        ("PMC5708947", "overall Ki67 >10%"),
        ("PMC4579798", "≥10%"),
    ]:
        assert v in txt(k), (k, v)
    assert "four years" in txt("pmc3193646")
    assert all(
        "7590695" in txt(k)
        for k in ["pmc3193646", "pmc6180899", "pmc2823018", "pmc3371325"]
    )
    citing = read("citing.csv")
    assert {v["id"] for v in citing} == {
        v["id"] for v in js("oliforward")["citationList"]["citation"]
    }
    assert {v["id"] for v in citing if v["pmc"]} == {
        e.findtext(".//PMID")
        for e in doc("p3")
        if e.findtext('.//PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]')
    }
    for row in citing:
        if not row["file"]:
            continue
        f = row["file"]
        ref = row["ref"]
        if f.startswith("web"):
            page = html.parse(str(folder / f))
            assert len(page.xpath(f'//a[@href="#{ref}"]/ancestor::p[1]')) == int(
                row["blocks"]
            )
        else:
            root = doc(f)
            body = root.find("body")
            assert root.find(f'.//ref[@id="{ref}"]') is not None
            assert sum(
                any(n.get("rid") == ref for n in p.iter("xref"))
                for p in body.iter()
                if p.tag in ("p", "tr")
            ) == int(row["blocks"])
    print("Source digests, key assertions, citations and PubMed links checked.")


if __name__ == "__main__":
    assert __debug__
    cases()
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]))
