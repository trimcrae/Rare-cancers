"""Recheck George trial estimates and the limits on the one EMC case."""

import csv
import hashlib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text())


def extract(raw):
    import pymupdf

    with pymupdf.open(raw / "epdf2716937", filetype="pdf") as doc:
        page = doc[3]
        draw = page.get_drawings()
        curves = {}
        for name, i, censor, axis in [
            ("All", 24, range(15, 24), 28),
            ("A", 3, [6], 30),
            ("B", 4, range(7, 12), 30),
            ("C", 5, range(12, 15), 30),
        ]:
            pts = [a[1] for a in draw[i]["items"][::2]]
            if name == "C":
                pts.append(draw[i]["items"][-1][-1])
            ticks = draw[axis]["items"]
            curves[name] = {
                "zero": round(draw[axis - 1]["items"][0][1].y, 3),
                "one": round(ticks[0][1].y, 3),
                "x3": round(ticks[5][1].x, 3),
                "x12": round(ticks[8][1].x, 3),
                "levels": [[round(p.x, 3), round(p.y, 3)] for p in pts],
                "marks": [round(draw[k]["items"][0][1].x, 3) for k in censor],
            }
    return curves


def events(curve, initial, tolerance):
    n = initial
    s = Fraction(1)
    rows = []
    x3 = curve["x3"]
    x12 = curve["x12"]

    def time(x):
        return 3 + (x - x3) * 9 / (x12 - x3)

    points = curve["levels"]
    for k, (x, y) in enumerate(points):
        end = points[k + 1][0] if k + 1 < len(points) else x12 + 100
        cs = [v for v in curve["marks"] if x <= v < end]
        obs = (curve["zero"] - y) / (curve["zero"] - curve["one"])
        if not n or not s:
            return None
        d = round(n * (1 - obs / float(s)))
        if d < 0 or d + len(cs) > n:
            return None
        s *= Fraction(n - d, n)
        if abs(float(s) - obs) > tolerance:
            return None
        rows.extend([(time(x), 1)] * d + [(time(v), 0) for v in cs])
        n -= d + len(cs)
    return rows


def analyze(curves):
    # One exit per censor mark. Assume survival starts at one with no delayed entry.
    for tol in (0.004, 0.006, 0.008):
        fits = {
            k: [n for n in range(1, 49) if events(c, n, tol)] for k, c in curves.items()
        }
        combos = [
            (a, b, c)
            for a in fits["A"]
            for b in fits["B"]
            for c in fits["C"]
            if a + b + c == 48
        ]
        assert combos == [(21, 21, 6)] and 48 in fits["All"], (tol, fits)
    groups = {
        k: events(curves[k], n, 0.006) for k, n in zip("ABC", [21, 21, 6], strict=True)
    }
    pooled = events(curves["All"], 48, 0.006)
    # Compare all events and marks by type, allowing a small horizontal offset between panels.
    for kind in [0, 1]:
        union = sorted(
            t for group in groups.values() for t, event in group if event == kind
        )
        single = sorted(t for t, event in pooled if event == kind)
        assert max(abs(u - v) for u, v in zip(union, single, strict=True)) < 0.08

    def km(rows, t, denom):
        s = Fraction(1)
        n = denom
        for when, event in sorted(rows, key=lambda r: (r[0], -r[1])):
            if when > t:
                break
            if event:
                s *= Fraction(n - 1, n)
            n -= 1
        return n, round(float(s) * 100, 1)

    assert km(pooled, 3, 48) == (17, 39.4)
    assert km(pooled, 6, 48) == (6, 24.1)
    assert km(groups["B"], 3, 21) == (6, 35.2)
    assert km(groups["B"], 6, 21) == (3, 28.2)
    assert km(pooled, 24 * 7 / 30.44, 48)[1] == 24.1
    print(
        "Figure 1 fits sizes 21/21/6. Pooled 3/6 months",
        km(pooled, 3, 48),
        km(pooled, 6, 48),
    )
    # January-to-final assignment possibilities under a nested, unchanged 41-person interim cohort.
    # Start with A=11 SD, B=6 SD, 1 PR, 12 residual. Two B and seven non-B results outstanding.
    assert 48 - 39 == 9 and 21 - 11 - 6 == 4
    possibilities = set()
    for b in [0, 1, 2]:
        nonb = 4 - b
        if 0 <= nonb <= 7:
            if b >= 1:
                possibilities.add("SD")
            if b < 2:
                possibilities.add("PD")
    assert possibilities == {"SD", "PD"}
    assert sum([2, 4, 4]) == 10 and sum([2, 3, 2]) == 7


def screen(raw):
    import subprocess

    from lxml import etree, html

    def text(e):
        return " ".join(" ".join(e.itertext()).split())

    def article(p):
        if p.name.endswith("web"):
            return text(html.parse(str(p)).xpath("//article")[0])
        if p.name.endswith("pdf"):
            return " ".join(
                subprocess.check_output(
                    ["pdftotext", "-raw", str(p), "-"], stderr=subprocess.DEVNULL
                )
                .decode()
                .split()
            )
        doc = etree.parse(str(p))
        return " ".join(text(e) for e in doc.xpath("//body|//floats-group"))

    papers = etree.parse(str(raw / "cit")).xpath("//PubmedArticle")
    assert len(papers) == 141
    pmc = {p.findtext('.//ArticleId[@IdType="pmc"]') for p in papers} - {None}
    assert len(pmc) == 120
    groups = [
        {"PMC" + x for x in read(raw / k)["esearchresult"]["idlist"]}
        for k in ["pmc0", "pmc2", "pmc3"]
    ]
    records = sorted(pmc.union(*groups))
    registry = read(HERE / "sources.json")["retrieval"]
    entries = []
    for name in records:
        (key,) = [
            s
            for s in (name, name + "pdf", name + "web")
            if s in registry and registry[s].get("body")
        ]
        z = article(raw / key)
        flags = 0
        for match in re.finditer("sunitinib|NCT00474994", z, re.IGNORECASE):
            snippet = z[max(0, match.start() - 405) : match.end() + 405]
            flags += bool(
                re.search(
                    r"(?:14[.,]5\s*%|22%|11/48|11 of 48|1[62] weeks|7 of 48|George et al|DSRCT|19451429|NCT00474994|1[.,]8 mo|myxoid chondrosarcoma)",
                    snippet,
                    re.IGNORECASE,
                )
            )
        entries.append([name, key, str(int(name in pmc)), str(flags)])
    return entries


def recheck(raw):
    import subprocess

    from lxml import etree

    for key, m in read(HERE / "sources.json")["retrieval"].items():
        if "sha256" in m:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == m["sha256"]
            ), key
    assert extract(raw) == read(HERE / "plot.json")
    text = " ".join(
        subprocess.check_output(["pdftotext", "-raw", str(raw / "epdf2716937"), "-"])
        .decode()
        .split()
    )
    for s in [
        "Range 18-79",
        "Extraskeletal myxoid chondrosarcoma 1",
        "A 18 0 2 11 2 11 B 21 1 4 4 19 3 14 C 9 0 4 44 2 22 Total 48 1 2 10 20 6 12",
        "Hemangiopericytoma SD 24 Chose to pursue surgery instead",
        "DSRCT PR 56",
        "Synovial sarcoma SD 16",
    ]:
        assert s in text, s
    assert [
        int(x)
        for x in re.findall(
            r"\bSD (\d+)", text.split("Table 3. Disposition")[1].split("NOTE.")[0]
        )
    ] == WEEKS
    ct = read(raw / "ct")
    assert (
        ct["protocolSection"]["referencesModule"]["references"][0]["pmid"] == "19451429"
    )
    [outcome] = ct["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
    assert [
        r["categories"][0]["measurements"][0]["value"] for r in outcome["classes"]
    ] == ["1", "21", "26"]
    for key, fragment in [
        (
            "oa10533",
            "6/19 pts had SD as best response (giant cell tumor 1, synovial 1, alveolar soft part sarcoma 1, DSRCT 1, well-/de-differentiated liposarcoma 2)",
        ),
        ("oa10529", "21 patients (86 lesions)"),
    ]:
        data = read(raw / key)
        txt = " ".join(
            w
            for _, w in sorted(
                (n, w)
                for w, inds in data["abstract_inverted_index"].items()
                for n in inds
            )
        )
        assert fragment in txt
    for k, s in read(HERE / "snippets.json").items():
        x = etree.parse(str(raw / k))
        assert s in " ".join(" ".join(x.getroot().itertext()).split()), k
    for key in (
        "cross",
        "PMC7674086errata",
        "PMC7669707errata",
        "PMC7732617errata",
        "PMC8010174errata",
        "PMC6882314errata",
        "PMC9073578errata",
    ):
        assert read(raw / key)["message"]["total-results"] == 0
    assert screen(raw) == list(csv.reader((HERE / "screen.csv").open()))[1:]


WEEKS = [58, 24, 68, 67, 28, 16, 70, 51, 18, 17]
if __name__ == "__main__":
    assert [sum(t >= w for t in WEEKS) for w in [16, 24]] == [10, 7]
    assert [sum(t > w for t in WEEKS) for w in [16, 24]] == [9, 6]
    analyze(read(HERE / "plot.json"))
    if len(sys.argv) > 1:
        recheck(Path(sys.argv[1]))
        print("Source texts, figure vectors, table values and coverage checked.")
