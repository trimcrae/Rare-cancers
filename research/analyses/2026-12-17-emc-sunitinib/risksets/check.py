"""Check printed aggregates and the linear ranking obstruction. Optional archive replay."""

import csv
import gzip
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, erfc, exp, log, sqrt
from pathlib import Path
from statistics import mean, median

base = Path(__file__).resolve().parent
src = json.loads((base / "sources.json").read_text())
doi = "10.7717/peerj.21497"
key = "PMID:42465974"


def read(name):
    with (base / name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def det(rows):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a * (e * i - f * h) + b * (f * g - d * i) + c * (d * h - e * g)


def certificate(rows):
    # Signed maximal minors give the coefficients of an exact dependence.
    w = [(-1) ** k * det(rows[:k] + rows[k + 1 :]) for k in range(4)]
    w = [a / sum(w) for a in w]
    assert min(w) > 0
    assert all(
        sum(a * b for a, b in zip(w, col, strict=True)) == 0
        for col in zip(*rows, strict=True)
    )
    print("Positive weights on the four contrasts", *[round(float(v), 7) for v in w])
    return w


def totals():
    c = read("checks.csv")
    assert [r["id"] for r in c] == [f"risksets-{i:02d}" for i in range(1, len(c) + 1)]
    assert all(
        r["report"] == doi
        and all(r.values())
        and r["status"]
        in ("compatible", "conditional", "conflict_as_printed", "unresolved")
        for r in c
    )
    v = read("coverage.csv")
    assert all(
        r["record"] == key
        and all(r.values())
        and r["outcome"] in ("Checked", "Unresolved")
        for r in v
    )
    assert {r["area"] for r in v} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert len(read("references.csv")) == 69 and len(read("exclusions.csv")) == 14
    assert all(r["parent"] == key for r in read("exclusions.csv"))
    assert len(read("estimates.csv")) == 18
    print(len(c), "new comparisons,", len(v), "coverage entries")
    assert 2 + 2 + 8 == 3 + 1 + 8 == 7 + 5 == 6 + 6 == 12
    assert 6 + 6 + 19 == 31 and 19 + 59 == 78 and 19 + 128 == 147
    assert 6 * 1224 < 8438 and 6 * 1224 * 1.14 < 8438
    assert sum(k - 1 for k in [12, 11, 10, 5, 4]) == 37
    assert round(36 / 37, 4) == 0.973 and round(35 / 37, 4) == 0.9459

    # Exact two-sided rank-sum probabilities for untied groups.
    def pvalues(m, n):
        vals = [sum(k) - m * (m - 1) // 2 for k in combinations(range(m + n), m)]
        return {
            round(min(1, 2 * sum(u <= v for u in vals) / comb(m + n, m)), 3)
            for v in set(vals)
        }

    ps = pvalues(6, 12)
    assert ps & {0.963, 0.888, 1.0} == {1.0}
    assert [
        round(erfc((d - 0.5) / sqrt(2 * (12 * 6 * 19 / 12))), 3) for d in (1, 2)
    ] == [0.963, 0.888]
    assert 2 / comb(20, 10) < 6.4e-5 < 2 / comb(10, 5)
    assert all(
        (float(v) * 10000) % 1 < 1e-8 or (float(v) * 10000) % 1 > 0.999999
        for v in [
            "0.0004",
            "0.0002",
            "0.0224",
            "0.0198",
            "0.0102",
            "0.0368",
            "0.0082",
            "0.0412",
            "0.0404",
            "0.0264",
            "0.0486",
        ]
    )
    assert (14 / 550) * 0.05 < 0.01321
    # Aggregate checks on the published labels. Use comparable pairs, excluding censor-censor pairs.
    certificate(
        [[F(row[s]) for s in ("PXN", "H1FX", "TYMS")] for row in read("contrasts.csv")]
    )


def audit(folder, write=False):
    import numpy as np
    import openpyxl
    from docx import Document
    from PIL import Image
    from scipy.optimize import brentq, minimize, minimize_scalar
    from scipy.special import logsumexp, softmax
    from scipy.stats import mannwhitneyu

    for k, r in src["items"].items():
        if "sha256" in r:
            assert (
                hashlib.sha256((folder / k).read_bytes()).hexdigest() == r["sha256"]
            ), k

    def xml(k):
        return ET.parse(folder / k)

    def js(k):
        return json.loads((folder / k).read_bytes())

    def txt(el):
        return " ".join("".join(el.itertext()).split())

    article = xml("PMC13374579")
    assert len(article.findall(".//ref")) == 69
    assert not xml("pubmed").findall(".//CommentsCorrections")
    assert (
        js("notice")["message"]["total-results"]
        == js("epcit")["hitCount"]
        == js("dc")["meta"]["total"]
        == 0
    )
    assert js("sem")["data"] == js("oce") == []
    comps = js("rev")["message"]["items"]
    assert all(
        t["type"] == "component" and t["relation"]["is-component-of"][0]["id"] == doi
        for t in comps
    )
    objects = {
        o.text
        for o in article.iter("object-id")
        if o.text and o.text.startswith(doi + "/")
    }
    assert (
        {t["DOI"] for t in comps}
        == objects
        == {r["record"].removeprefix("DOI:") for r in read("exclusions.csv")}
    )
    assert (
        "Caution: Does not harbor a gene fusion involving EWSR1"
        in (folder / "cell").read_text()
    )
    assert "we did not detect a EWSR1-translocation in this line" in txt(
        xml("anchor").find(".//fig[@id='F2']")
    )
    assert not re.search(
        r"h1fx|histone", txt(xml("PMC7600685.1").find("body")), re.IGNORECASE
    )
    assert "five patients with EMC underwent tumor biopsy of a metastatic site" in txt(
        xml("PMC5400622").find("body")
    )
    assert "Five out of six biopsy samples passed all quality control measures" in txt(
        xml("PMC5400622").find("body")
    )
    refs = {a.findtext(".//PMID"): a for a in xml("pmrefs").iter("PubmedArticle")}
    for v in read("references.csv"):
        rid = v["reference"]
        ref = article.find(f".//ref[@id='{rid}']")
        assert article.findall(f".//xref[@rid='{rid}']") and ref is not None
        pid = v["pmid"]
        if pid:
            assert ref.findtext(".//pub-id[@pub-id-type='pmid']") == pid
            d = refs[pid].findtext(
                "./PubmedData/ArticleIdList/ArticleId[@IdType='doi']", ""
            )
            if pid == "7449206":
                assert not d
            else:
                assert d.lower() == v["doi"].lower()
            assert (
                ref.findtext(".//pub-id[@pub-id-type='doi']", "").rstrip(".").lower()
                == v["doi"].lower()
            )
    assert (
        "21536545" in (folder / "geoCh").read_text()
        and "6 extraskeletal myxoid chondrosarcoma" in (folder / "geoCh").read_text()
    )
    assert all(
        k in txt(article.getroot())
        for k in (
            "April 21, 2008",
            "June 19, 2018",
            "0.9013",
            "1.00",
            "H-EMC-SS",
            "GSE6481",
            "PRJNA1357027",
        )
    )

    def asset(ending):
        return folder / ("peerj-14-21497-s00" + ending)

    # In S3C left to right. Numbers are column positions within the 12 expression columns.
    it = openpyxl.load_workbook(asset("9.xlsx"), read_only=True).active.values
    cols = [11, 0, 4, 10, 2, 6, 5, 3, 9, 1, 7, 8]
    ids = list(next(it)[1:])
    assert len(set(ids)) == len(ids) == 12
    data = {k: [vals[i] for i in cols] for k, *vals in it}
    assert len(data) == 9500
    info = {
        v.find("SAMPLE").get("alias"): {
            a.findtext("TAG"): a.findtext("VALUE") for a in v.iter("SAMPLE_ATTRIBUTE")
        }
        for v in xml("sraXML").iter("EXPERIMENT_PACKAGE")
    }
    with (folder / "run").open() as f:
        runs = list(csv.DictReader(f))
    assert set(ids) == set(info) == {v["SampleName"] for v in runs}
    assert len(runs) == len({v["BioSample"] for v in runs}) == 12
    assert {v["BioProject"] for v in runs} == {"PRJNA1357027"}
    bio = {
        v.get("accession"): {
            a.get("attribute_name"): a.text for a in v.iter("Attribute")
        }
        for v in xml("bioSamples").iter("BioSample")
    }
    for r in runs:
        a = info[r["SampleName"]]
        b = bio[r["BioSample"]]
        assert all(
            a[k] == b[k]
            for k in (
                "Age",
                "Sex",
                "FISH_1",
                "Time",
                "Metastasis",
                "Collection date",
                "Size (cm)",
                "Cellularity",
                "Prognosis",
                "Tissue",
                "Etnics",
            )
        )
        assert int(a["Time"]) + int(a["Collection date"]) == 2020 and not any(
            re.search("death|survival|event|progression|margin", k, re.IGNORECASE)
            for k in a
        )
    cv = [info[ids[i]] for i in cols]

    def var(k, target=None):
        return np.array(
            [float(a[k]) if target is None else float(a[k] == target) for a in cv]
        )

    years = var("Collection date")
    assert (min(years), max(years), sum(years < 2008), sum(years > 2018)) == (
        1997,
        2020,
        3,
        1,
    )
    age = var("Age")
    assert (min(age), median(age), max(age)) == (37, 51.5, 77)
    size = var("Size (cm)")
    assert (sum(size < 5), sum((size >= 5) & (size <= 10)), sum(size > 10)) == (2, 2, 8)
    assert sum(var("Time") >= 10) == 5 and sum(var("Time") == 10) == 2
    # Compare total colored area against isolated point symbols in the embedded calibration raster.
    with tempfile.TemporaryDirectory() as z:
        prefix = Path(z) / "panel"
        subprocess.run(
            ["pdfimages", "-png", str(asset("7.pdf")), str(prefix)], check=True
        )
        with Image.open(Path(z) / "panel-000.png") as cal:
            assert cal.size == (4724, 3543)

            def blue(box, th):
                pixels = cal.crop(box).convert("RGB").getcolors(1000000)
                return sum(f for f, (r, _, b) in pixels if b - r > th)

            for th in (35, 55, 75):
                assert blue((4340, 390, 4665, 665), th) == 8438
                for x0, y0 in [(1415, 942), (3035, 920), (2908, 2818)]:
                    assert blue((x0 - 4, y0 - 4, x0 + 44, y0 + 43), th) == 1224
    img = Image.open(asset("5.png")).convert("RGB")
    xs = [round(768 + 29.5 * i) for i in range(12)]

    def red(row):
        return np.array([img.getpixel((x, row))[0] > 150 for x in xs])

    poor = red(563)
    event = ~red(547)
    high = red(532)
    assert (poor == var("Prognosis", "B")).all() and sum(high == poor) == 10
    y = np.array(
        [
            mean([z for z in range(290, 505) if sum(img.getpixel((x, z))) < 680])
            for x in xs
        ]
    )
    assert min(abs(a - b) for a, b in combinations(y, 2)) > 4
    events = [i for i in np.argsort(-y) if event[i]]
    risk = [y <= y[i] for i in events]
    assert [sum(r) for r in risk] == [12, 11, 10, 5, 4]
    assert sum(event & poor) == 3 and sum(event & high) == 4 and sum(event) == 5
    assert all(sum(r & high) == n for r, n in zip(risk, [6, 5, 4, 1, 0], strict=True))
    pairs = [(i, j) for i in events for j in range(12) if y[j] < y[i]]
    # S3C score dots rise left to right. Skip the horizontal dashed zero line.
    scores = [
        -mean(
            [
                z
                for z in range(55, 270)
                if z not in (163, 164) and sum(img.getpixel((x, z))) < 520
            ]
        )
        for x in xs
    ]
    assert (
        min(np.diff(scores)) > 3 and sum(scores[i] > scores[j] for i, j in pairs) == 35
    )
    # Approximate time-axis mapping. The printed minimum and maximum set the endpoints.
    obs = 2.3 + (max(y) - y) * (16 - 2.3) / (max(y) - min(y))
    counts = [
        (sum(obs >= k), sum((obs >= k) & poor), sum((obs >= k) & high))
        for k in (0, 4, 8, 12)
    ]
    assert counts == [(12, 6, 6), (10, 4, 4), (6, 0, 1), (2, 0, 0)]
    keys = ("PXN", "H1FX", "TYMS")
    matrix = [
        [F(str(v)) for v in s] for s in zip(*(data[k] for k in keys), strict=True)
    ]
    diffs = [
        [a - b for a, b in zip(matrix[i], matrix[j], strict=True)] for i, j in pairs
    ]
    witness = [10, 26, 1]
    assert (
        len(pairs) == 37
        and sum(sum(a * b for a, b in zip(d, witness, strict=True)) > 0 for d in diffs)
        == 36
    )
    subset = [(9, j) for j in (5, 7, 10, 11)]
    assert events[0] == 9 and set(subset) <= set(pairs)
    rows = [diffs[pairs.index(p)] for p in subset]
    certificate(rows)

    def check_file(name, h, m):
        if write:
            with (base / name).open("w") as f:
                w = csv.writer(f, lineterminator="\n")
                w.writerow(h)
                w.writerows(m)
        assert [list(r.values()) for r in read(name)] == [
            list(map(str, r)) for r in m
        ], name

    check_file(
        "contrasts.csv", ["contrast", *keys], [(i + 1, *r) for i, r in enumerate(rows)]
    )

    def cox(z, b):
        z = np.array(z).reshape(12, -1)
        g = np.zeros(z.shape[1])
        loss = 0.0
        h = np.zeros((z.shape[1],) * 2)
        for i, r in zip(events, risk, strict=True):
            d = z[r] - z[i]
            eta = d @ b
            w = softmax(eta)
            m = w @ d
            g += m
            loss += logsumexp(eta)
            h += (d.T * w) @ d - np.outer(m, m)
        return loss, g, h

    def fit(z):
        z = np.array(z).reshape(12, -1)
        opt = minimize(
            lambda b: cox(z, b)[:2], np.zeros(z.shape[1]), jac=True, tol=1e-11
        )
        b = opt.x
        _, g, h = cox(z, b)
        assert max(abs(g)) < 1e-6
        se = np.sqrt(np.diag(np.linalg.inv(h)))
        return b, se

    def wald(b, se):
        return erfc(abs(b / se) / sqrt(2))

    clinical = {
        "Age": age,
        "Ethnicity": var("Etnics", "Asian"),
        "FISH": var("FISH_1", "EWSR1+"),
        "Size": size,
        "Cellularity": 1 - var("Cellularity", "Classical"),
        "Location": var("Tissue", "Thigh"),
        "Block age": (var("Time") >= 10).astype(float),
    }
    estimates = []
    for row in Document(asset("1.docx")).tables[0].rows[1:8]:
        k, t, ci, p, _ = [s.text for s in row.cells]
        b, se = (float(a[0]) for a in fit(clinical[k]))
        bounds = [exp(b + q * se) for q in (-1.96, 1.96)]
        assert [round(v, 2) for v in bounds] == list(map(float, ci.split(" - ")))
        assert round(exp(b), 2) == float(t) and round(
            wald(b, se), len(p.split(".")[1])
        ) == float(p)
        estimates.append(
            ["S1", k, "HR", t, p, f"{exp(b):.5f}", f"{wald(b, se):.5f}", ""]
        )
    met = var("Metastasis", "Met")
    assert sum(met) == 10 and sum(met[event]) == 5

    def firth(theta):
        loss, _, h = cox(met, np.array([theta]))
        return loss - 0.5 * log(h.item())

    opt = minimize_scalar(firth, bounds=(-10, 10), method="bounded")
    p = erfc(sqrt(firth(0) - opt.fun))
    interval = [
        exp(
            brentq(lambda b: firth(b) - opt.fun - 3.84145882 / 2, *sorted([opt.x, end]))
        )
        for end in (-15, 15)
    ]
    assert (
        round(exp(opt.x), 2) == 5.28
        and round(p, 3) == 0.179
        and round(exp(interval[0]), 2) == 1.71
    )
    print("Conditional profile interval", interval)
    estimates.append(
        ["S1", "Metastasis", "HR", "5.28", "0.179", f"{exp(opt.x):.5f}", f"{p:.5f}", ""]
    )
    gene_table = list(
        zip(
            *(
                c.text.splitlines()
                for c in Document(asset("2.docx")).tables[0].rows[1].cells
            ),
            strict=True,
        )
    )
    assert len(gene_table) == 14
    assert all(
        abs(float(v) * 10000 - round(float(v) * 10000)) < 1e-7 for *_, v in gene_table
    )
    crossed = []
    for k, t, _, p, _ in gene_table:
        if k not in data:
            continue
        b, se = (float(a[0]) for a in fit(data[k]))
        pv = wald(b, se)
        assert b * float(t) > 0
        if pv >= 0.05:
            crossed.append(k)
        estimates.append(
            [
                "S2",
                k,
                "coefficient",
                t,
                p,
                f"{b:.5f}",
                f"{pv:.5f}",
                f"{b * np.std(data[k], ddof=1):.5f}",
            ]
        )
    assert crossed == ["TRIM11", "PXDN", "CD300E", "PTCH2"]
    check_file(
        "estimates.csv",
        [
            "table",
            "predictor",
            "measure",
            "printed",
            "printed_p",
            "replay",
            "replay_p",
            "standardized_coefficient",
        ],
        estimates,
    )
    x = np.array(matrix, dtype=float)
    assert np.allclose(
        fit(x)[0] * x.std(axis=0, ddof=1), [1.798085, 2.536229, 1.163354], atol=1e-5
    )
    for k, expect in zip(keys, [0.00986, 0.00986, 0.03509], strict=True):
        g = np.array(data[k]) > median(data[k])
        q = np.array([np.mean(g[r]) for r in risk])
        assert (
            round(erfc(abs(sum(g[event]) - sum(q)) / sqrt(2 * sum(q * (1 - q)))), 5)
            == expect
        )
    for direction, names in [
        (-1, "S100A1 PCDH19 GPR21 BTG1"),
        (1, "SMARCD3 TMEM184A SNX33 NOC2L DENND2A"),
    ]:
        for k in names.split():
            v = np.array(data[k])
            assert (np.mean(v[poor]) - np.mean(v[~poor])) * direction > 0
    assert "KCNC3" not in data
    # Direct alternative explanation for the GSE6481 comparison.
    subjects = []
    probes = {}
    with gzip.open(folder / "geo6481", "rt") as f:
        for line in f:
            if line.startswith("!Sample_source_name_ch1"):
                subjects.append((line.split(" - ")[1].strip(), {}))
            elif not subjects:
                s = line.strip().split("\t")
                if len(s) > 10 and s[10] in keys:
                    probes[s[0]] = s[10]
            elif line.split("\t")[0] in probes:
                k, _, val = line.strip().split("\t")
                subjects[-1][1][k] = float(val)
    groups = np.array([s[0] for s in subjects])
    cases = groups == "Myxoid liposarcoma"
    assert len(groups) == 105 and len(set(groups)) == 10 and sum(cases) == 19
    assert not any(re.search("chondrosarcoma|EMC", g, re.IGNORECASE) for g in groups)
    masks = []
    for flags in product((0, 1), repeat=9):
        selected = [
            g for g, b in zip(sorted(set(groups[~cases])), flags, strict=True) if b
        ]
        r = np.isin(groups, selected)
        if sum(r) == 59:
            masks.append(r)
    assert len(masks) == 10
    print("Number of whole histology subsets with 59 arrays", len(masks))
    for r in [*masks, ~cases]:
        matched = set()
        for probe, k in probes.items():
            v = np.log2([s[1][probe] for s in subjects])
            p = mannwhitneyu(v[cases], v[r], method="asymptotic").pvalue
            delta = np.mean(v[cases]) - np.mean(v[r])
            if (round(delta, 2), round(p, 3)) == {
                "PXN": (-0.52, 0.061),
                "TYMS": (-0.44, 0.085),
                "H1FX": (0.64, 0.001),
            }[k]:
                matched.add(k)
        assert len(matched) < 3
    print("Archive replay passed")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        audit(Path(sys.argv[1]))
    totals()
