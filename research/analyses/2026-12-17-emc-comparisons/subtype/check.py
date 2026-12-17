"""Test the public-table transcription, candidate curves and report-level controls."""

import gzip
import json
import re
from collections import Counter, defaultdict
from csv import DictReader
from hashlib import sha256
from math import erfc, sqrt
from pathlib import Path
from statistics import mean, median
from subprocess import check_output
from sys import argv
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent


def rows(file):
    with (BASE / (file + ".csv")).open(encoding="utf-8", newline="") as h:
        return list(DictReader(h))


def calc(seq, feature, outcome, origin, dx, low, h, im=None):
    strata = [r for r in ep if r["feature"] == feature and r["endpoint"] == outcome]
    risk = [int(a["n"]) for a in strata]
    assert len(strata) == 2
    assert [sum(int(v[k]) for v in seq) for k in ("blue", "red")] == [
        int(r["events"]) for r in strata
    ]
    obs = var = 0
    surv = [1.0, 1.0]
    pooled = 1.0
    halfway = None
    times = []
    for v in seq:
        time = int(v["month"])
        a, b = risk
        n = a + b
        x, y, u, w = [int(v[i]) for i in ["blue", "red", "blue_censor", "red_censor"]]
        d = x + y
        times.extend([time] * (d + u + w))
        obs += x - d * a / n
        if n > 1:
            var += a * b * d * (n - d) / (n * n * (n - 1))
        pooled *= 1 - d / n
        if halfway is None and pooled <= 0.5:
            halfway = time
        for j, (events, censor) in enumerate(((x, u), (y, w))):
            before = surv[j]
            if risk[j]:
                surv[j] *= 1 - events / risk[j]
            risk[j] -= events + censor
            assert risk[j] >= 0
            if im is not None and events + censor:

                def marked(z, time=time, j=j):
                    px = round(origin + time * dx)
                    py = round(low - z * h)
                    for i in range(px - 5, px + 6):
                        for k in range(py - 5, py + 6):
                            r, g, b = im.getpixel((i, k))
                            if r - max(g, b) > 72 if j else b - r > 76 and g - r > 41:
                                return True
                    return False

                assert marked(surv[j]), (time, j, surv[j])
                if events:
                    assert marked((before + surv[j]) / 2), (time, j, "drop")
    assert risk == [0, 0]
    assert [round(100 * s) for s in surv] == [int(a["percent"]) for a in strata]
    p = erfc(abs(obs) / sqrt(2 * var))
    assert p < 0.001 if "<" in strata[0]["p"] else round(p, 3) == float(strata[0]["p"])
    print(
        feature,
        "p",
        round(p, 7),
        "pooled final",
        round(pooled, 5),
        "pooled KM median",
        halfway,
        "observed median",
        median(times),
        "observed mean",
        round(mean(times), 3),
    )
    return times, halfway


def curves(im=None):
    seq = {k: [v for v in rows("steps") if v["panel"] == k] for k in "ABC"}
    a, m = calc(seq["A"], "p53", "LRFS", 112, 3.39, 574, 473, im)
    b, _ = calc(seq["B"], "Surgical margins", "LRFS", 1190, 3.185, 543, 444, im)
    # The red curve has only one case remaining after its final event.
    b_rows = [v for v in seq["B"] if int(v["month"]) <= 120]
    assert [
        sum(int(v[q]) for v in b_rows)
        for q in ("blue", "red", "blue_censor", "red_censor")
    ] == [3, 13, 3, 0]
    assert (
        sum(
            int(v[q])
            for v in seq["A"]
            if int(v["month"]) <= 48
            for q in ("blue", "red")
        )
        == 12
    )
    c, k = calc(seq["C"], "Ki67", "DSS", 663, 2.91, 1268, 487, im)
    assert (
        sorted(a) == sorted(b + [8])
        and m == 60
        and median(a) == 48
        and round(mean(a), 2) == 77.22
    )
    assert min(c) == 1 and max(c) == 276 and median(c) == 147 and k is None
    assert round(mean(c), 2) == 138.33


def raw_checks(folder):
    from lxml import etree, html
    from PIL import Image

    def norm(t):
        return " ".join("".join(t.itertext()).split())

    for key, r in book["items"].items():
        if "sha256" in r:
            assert sha256((folder / key).read_bytes()).hexdigest() == r["sha256"], key
    for k in ["gx"] + ["notice" + x for x in list(reports)[1:]]:
        assert json.loads((folder / k).read_bytes())["message"]["total-results"] == 0
    for m, (count, f, t, n) in list(reports.items())[1:]:
        p = book["identifiers"][m]
        assert p["pubmed_url"].endswith("/" + m + "/")
        d = etree.parse(folder / count)
        assert d.findtext('.//article-id[@pub-id-type="pmid"]') == m
        assert [
            len(d.findall(".//" + x))
            for x in ["fig", "table-wrap", "ref", "supplementary-material"]
        ] == [f, t, n, 0]
        for j in range(f):
            Image.open(folder / (m + "g" + str(j + 1))).verify()
        s = norm(d.find(".//body"))
        assert all(word in s for word in anchors[m])
    for row in rows("passages"):
        if row["body"] == "yes":
            d = etree.parse(folder / row["file"])
            m = row["cited"].split(":")[1]
            ref = next(
                r
                for r in d.findall(".//ref")
                if m in norm(r) or book["identifiers"][m]["doi"] in norm(r).lower()
            )
            assert d.findall('.//xref[@rid="' + ref.get("id") + '"]')

    def table(i):
        return [
            [norm(c) for c in r]
            for r in html.fromstring((folder / ("tables" + i)).read_bytes()).iter("tr")
        ]

    out = []
    for a, b in table("1")[1:]:
        if not b:
            label = a.split(" (n = ")[0]
            n = re.search("n = ([0-9]+)", a)[1]
        if "%" in b:
            out.append([label, n, a, b.split()[0], b.split("(")[1][:-2]])
    assert out == [list(r.values()) for r in cat]
    out = []
    for r in table("2")[2:-2]:
        if r[0]:
            label = r[0]
        for j, name in enumerate(["LRFS", "MFS", "DSS"]):
            a, b, c, p = r[2 + 4 * j : 6 + 4 * j]
            out.append([label, r[1], name, a, b, c.strip("%"), p])
    assert out == [list(r.values()) for r in ep]
    with ZipFile(folder / "gsup") as z:
        s = [norm(etree.fromstring(z.read(f"ppt/slides/slide{k}.xml"))) for k in [1, 2]]
        assert "INSM1" in s[0] and "p53" in s[1] and "NKX2" not in "".join(s)
    for f, txt in [
        ("PMC3371325", "pan-keratin (80 %"),
        ("PMC2779719", "first site of metastasis was the lung in 80%"),
        ("PMC5011171", "q22;q11"),
        ("PMC5011171", "q22;q12.2"),
    ]:
        assert txt in norm(etree.parse(folder / f).getroot())
    assert "S100 (50%)" in (folder / "ref").read_text()
    assert (
        "insm1" not in norm(etree.parse(folder / "PMC7563993").find(".//body")).lower()
        and "insulinoma"
        not in norm(etree.parse(folder / "PMC7563993").find(".//body")).lower()
    )
    assert (
        "GLI1"
        in check_output(
            ["pdftotext", "-f", "1", "-l", "1", str(folder / "repos"), "-"]
        ).decode()
    )
    # At the 120-month column, measure both B plateaux directly in the raster.
    im = Image.open(folder / "g4").convert("RGB")
    for x in range(1568, 1577):
        colors = [[], []]
        for y in range(95, 545):
            r, g, b = im.getpixel((x, y))
            if b - r > 76 and g - r > 41:
                colors[0].append(y)
            if r - max(g, b) > 72:
                colors[1].append(y)
        assert [round(100 * (543 - median(c)) / 444) for c in colors] == [72, 7]
    genes = json.loads((folder / "bands").read_bytes())["result"]
    with gzip.open(folder / "cyto", "rt") as h:
        bands = [l.rstrip("\n").split("\t") for l in h]
    for gene, symbol, location in [
        ("8013", "NR4A3", "9q31.1"),
        ("2130", "EWSR1", "22q12.2"),
    ]:
        z = genes[gene]
        assert z["name"] == symbol and z["maplocation"] == location
        locus = z["genomicinfo"][0]
        assert [
            a[3:] + d
            for a, b, c, d, _ in bands
            if a == "chr" + locus["chrloc"]
            and int(b) <= locus["chrstart"] <= locus["chrstop"] < int(c)
        ] == [location]
    assert "Twenty-eight of the 31" in (folder / "yoshi").read_text()
    assert "MRI" not in norm(etree.parse(folder / "PMC3371325").find(".//body"))
    assert (
        "magnetic resonance"
        not in norm(etree.parse(folder / "PMC3371325").find(".//body")).lower()
    )
    for dig in ["meta", "refs2"]:
        for rec in etree.parse(folder / dig).iter("PubmedArticle"):
            if rec.findtext(".//PMID") in reports:
                assert not rec.findall(".//CommentsCorrections")
    ref = etree.parse(folder / "ref")
    abstracts = {
        r.findtext(".//PMID"): norm(r.find(".//Abstract"))
        for r in ref.iter("PubmedArticle")
        if r.find(".//Abstract") is not None
    }
    assert all(
        t in abstracts["24508382"]
        for t in ("34 of 42", "23 yielded", "10 for TAF15", "1 for TCF12")
    )
    assert "82%, 65%, and 58%" in abstracts["18951519"]
    assert "90%, 70%, and 60%" in abstracts["10366145"]
    assert "S100 (50%)" in abstracts["11737310"]
    assert "Learning Point of the Article" in norm(
        etree.parse(folder / "PMC10519304").find(".//body//boxed-text")
    )
    assert any(
        "incidence of <1/1,000,000 inhabitants/year" in norm(r)
        for r in etree.parse(folder / "PMC7563993").findall(".//body//p")
    )
    return im


reports = {
    "36376703": None,
    "37484580": ("PMC10362653", 7, 1, 9),
    "37753118": ("PMC10519304", 3, 0, 13),
    "41635359": ("PMC12863220", 5, 0, 13),
    "40264822": ("PMC12012416", 3, 0, 16),
    "38899283": ("PMC11185342", 3, 0, 26),
}
anchors = {
    "37484580": ["metastatic appearance", "20%)", "82-90%"],
    "37753118": ["carcinoma", "NR4A3", "3–6 months"],
    "41635359": ["q22;q11", "q22;q12.2", "1.8 years"],
    "40264822": ["INSM1", "10 months"],
    "38899283": ["nearly 90%", "NKX3.1"],
}
book = json.loads((BASE / "sources.json").read_bytes())
cat, ep = rows("categories"), rows("endpoints")
t = Counter()
rounded = set()
for r in cat:
    t[r["item"]] += int(r["count"])
    if round(100 * int(r["count"]) / int(r["n"])) != int(r["percent"]):
        rounded.add(r["item"])
assert len(t) == 19 and {r["item"] for r in cat if t[r["item"]] != int(r["n"])} == {
    "PS radiotherapy"
}
assert rounded == {"PS radiotherapy", "Inflammatory infiltrate", "Hemorrhage"}
groups = defaultdict(list)
for r in ep:
    groups[r["feature"], r["endpoint"]].append(r)
assert len(groups) == 24
ps = []
for (feature, name), pair in groups.items():
    short = feature in ["ERG", "EMA", "INSM1", "Surgical margins"]
    assert sum(int(r["n"]) for r in pair) == 27 - short
    assert sum(int(r["events"]) for r in pair) == (8 if name == "DSS" else 18) - short
    ps.append(float(pair[0]["p"].lstrip("< ")))
assert sum(p < 0.05 for p in ps) == 7 and sum(p < 0.05 / 24 for p in ps) == 2
assert [round(100 * a / 86) for a in (53, 15, 11 + 7)] == [62, 17, 21]
assert 23 + 10 + 1 == 34 and 34 + 8 == 42 and 33 / 34 > 0.90 > 33 / 42
assert round(100 * 28 / 31) == 90
assert round(100 * 18 / 31) == 58 and round(100 * 18 / 27) == 67
assert 20 + 11 == 31 and [round(100 * n / 31) for n in (20, 11)] == [65, 35]
claims = rows("checks")
assert [r["id"] for r in claims] == [
    f"subtype-{i:02d}" for i in range(1, len(claims) + 1)
]
assert {r["report"] for r in claims} == {"pmid:" + m for m in reports}
for m in reports:
    assert {r["area"] for r in rows("coverage") if r["record"] == "PMID:" + m} == {
        "text",
        "tables",
        "figures",
        "results",
        "linked sources",
        "supplements",
    }
assert len(rows("passages")) == 18
curves(raw_checks(Path(argv[1])) if len(argv) > 1 else None)
print(len(claims), "checks and", len(rows("coverage")), "coverage rows, six reports")
