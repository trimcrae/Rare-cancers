import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def pmdata(f):
    for a in E.parse(f).findall("PubmedArticle"):
        z = {
            r.get("IdType"): norm(r)
            for r in a.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert z["pubmed"] == a.findtext("./MedlineCitation/PMID")
        yield {
            "pmid": z["pubmed"],
            "pmcid": z.get("pmc", ""),
            "doi": z.get("doi", "").lower(),
            "title": norm(a.find(".//ArticleTitle")),
            "year": norm(a.find(".//PubDate/Year"))
            or norm(a.find(".//PubDate/MedlineDate"))[:4],
        }


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


def build(p):
    return E.parse(p)


def eligible(r0=62, budget=8, gap=1):
    # integer products from the risk sets, returning first admissible full path
    pts = (855, 772, 573)

    def extend(j, r, left, x, y, path, seg):
        a = pts[j] * 2 - gap
        b = pts[j] * 2 + gap
        if 2000 * x < a * y:
            return
        if 2000 * x <= b * y:
            if j == 2:
                return path + (seg,)
            return extend(j + 1, r, left, x, y, path + (seg,), ())
        if left < 3 - j:
            return
        for k in range(r, 1, -1):
            u, v = x * (k - 1), y * k
            if 2000 * u < a * v:
                break
            w = extend(j, k - 1, left - 1, u, v, path, seg + (k,))
            if w:
                return w

    return extend(0, r0, budget, 1, 1, (), ())


import re
import subprocess
from fractions import Fraction

from lxml import html
from scipy.stats import beta


def rates(f, n):
    return [
        100 * f / n,
        100 * beta.ppf(0.025, f, n + 1 - f),
        100 * beta.ppf(0.975, f + 1, n - f),
    ]


def recalc():
    parent = here.parent.parent / "2026-12-17-emc-comparisons" / "survreg"

    def prior(name):
        with (parent / name).open() as f:
            return list(csv.DictReader(f))

    medians = [
        float(c["value"]) for c in prior("endpoints.csv") if c["endpoint"] == "7"
    ]
    out = []
    for r, med in zip(prior("mortality.csv"), medians, strict=True):
        extra = int(med > 56)
        assert (float(r["wk56"]) > 50) == bool(extra)
        total = int(r["minimum"]) + extra
        assert total > int(r["registry_all_causes"])
        out.append(
            {
                "cohort": r["cohort"],
                "treated": r["N"],
                "mortality": r["registry_all_causes"],
                "survival_week56": r["wk56"],
                "minimum_by_week56": int(r["minimum"]),
                "median_weeks": med,
                "later_min": extra,
                "minimum_anytime": total,
                "wide_minimum_anytime": int(r["wider_rounding"]) + extra,
            }
        )
    assert sum(x["minimum_anytime"] for x in out) == 81
    assert sum(x["wide_minimum_anytime"] for x in out) == 79
    return out


def calculations():
    for gap in (1, 2):
        assert eligible(62, 7, gap) is None
        path = eligible(62, 8, gap)
        assert path and sum(map(len, path)) == 8
        m = Fraction(1)
        for risks, target in zip(path, (855, 772, 573), strict=True):
            for r in risks:
                m *= Fraction(r - 1, r)
            assert abs(m * 2000 - target * 2) <= gap
        assert m > Fraction(1, 2)
        print("Eight-event compatibility by week 56 only", path)
    for f, n, t in [
        (9, 62, [15, 7, 26]),
        (16, 62, [26, 16, 38]),
        (5, 44, [11, 4, 25]),
        (14, 106, [13, 7, 21]),
    ]:
        assert [round(v) for v in rates(f, n)] == t
    assert [round(v / 44 * 100, 1) for v in (4, 1, 5, 17, 16, 3)] == [
        9.1,
        2.3,
        11.4,
        38.6,
        36.4,
        6.8,
    ]
    assert round(rates(16, 62)[2], 1) == 38.5 and 38.49 < rates(16, 62)[2] < 38.50
    assert 44 - (4 + 1 + 17 + 18) == 4
    assert 9 + 5 == 14 and round(14 * 100 / 106, 1) == 13.2
    for n, p, digits, cnt in [(44, 13.6, 1, 6), (62, 21, 0, 13), (106, 17.9, 1, 19)]:
        assert [k for k in range(n + 1) if round(100 * k / n, digits) == p] == [cnt]
    assert (15 + 11 + 3, 19 + 9 + 2) == (29, 30)
    assert (1 + 0 + 0, 4 + 4 + 0) == (1, 8)
    assert (4 + 0 + 0) + (5 + 4 + 0) == 13
    fifth = next(r for r in read("bounds.csv") if r["cohort"] == "5")
    deaths_in_plot = 16 + 14
    safety_30d = 7
    assert 29 + 30 == int(fifth["treated"]) - 3
    assert deaths_in_plot == 30
    assert deaths_in_plot > int(fifth["mortality"]) > safety_30d


def rawtest(raw):
    verify(raw)

    def j(k):
        return json.loads((raw / k).read_bytes())

    def pdf(k):
        return [
            " ".join(t.split())
            for t in subprocess.check_output(
                ["pdftotext", "-layout", str(raw / k), "-"]
            )
            .decode()
            .split("\f")
        ]

    def text(k):
        doc = html.fromstring((raw / k).read_text())
        for x in doc.xpath("//script|//style"):
            x.drop_tree()
        return " ".join(doc.text_content().split())

    def pages(doc, targets):
        for i, v in targets:
            assert v in doc[i - 1], (i, v)

    fda = pdf("review")
    pages(
        fda,
        [
            (87, "59 adults ≥ 18 years of age"),
            (108, "originally been enrolled in Cohort 3 (n=6)"),
            (114, "ORR 15% 11% 13%"),
            (114, "PR (n, %) 8 (13) 4 (9) 12 (11)"),
            (127, "September 17, 2018"),
            (130, "Within 30 days of last dose 7 (11)"),
            (130, "Disease progression 7 (11)"),
            (130, "Adverse event 0"),
            (146, "all were 16 years of age"),
            (175, "their ages are below 16"),
            (176, "Acalabrutinib"),
            (177, "1 responder out of 30 patients"),
            (178, "KM curves for OS (Left) and PFS (Right)"),
            (179, "Table 58: Better Efficacy"),
        ],
    )
    assert "3 adolescent patients aged 16 years" in pdf("approval")[7]
    # Left inset of the survival graph. Use OCR solely as a cross-check on the visual reading.
    raster = subprocess.check_output(
        [
            "pdftoppm",
            "-f",
            "178",
            "-l",
            "178",
            "-scale-to",
            "5800",
            "-x",
            "1044",
            "-y",
            "3512",
            "-W",
            "1080",
            "-H",
            "196",
            "-singlefile",
            "-png",
            str(raw / "review"),
        ]
    )
    t = subprocess.check_output(
        ["tesseract", "stdin", "stdout", "--psm", "6"], input=raster
    ).decode()
    for z in ["29 16 60", "30 14 117"]:
        assert z in " ".join(re.findall("[0-9]+", t)), t
    print("Independent OCR check of survival inset succeeded")
    assert "Table of all-cause mortality" in " ".join(pdf("uspdf"))
    assert "5.8.2.7." in pdf("Validation46")[32]
    assert "mortality table" in pdf("usfinal")[114]
    p = j("NCT02601950")["resultsSection"]
    assert p == j("trial2")["resultsSection"]
    assert [
        t["deathsNumAffected"] for t in p["adverseEventsModule"]["eventGroups"]
    ] == [9, 2, 5, 3, 8, 6, 2, 0]
    assert [
        float(t["value"])
        for t in p["outcomeMeasuresModule"]["outcomeMeasures"][6]["classes"][0][
            "categories"
        ][0]["measurements"]
    ] == [float(t["median_weeks"]) for t in recalc()]
    assert (
        "3 cohorts" in text("widetps2")
        and "Green-Dahlberg" in text("widetps2")
        and "16 years of age" in text("widetps2")
    )
    for k in ("widetps2", "wideasco2"):
        assert "myxoid" not in text(k).lower()
    for k in ["widetps2", "wideasco2", "widelan2"]:
        assert "NCT02601950" in text(k)
    for k in ["tps", "asco", "lan"]:
        assert (
            j("wb" + k)["archived_snapshots"]["closest"]["timestamp"]
            in json.loads((here / "sources.json").read_text())["items"][
                "wide" + k + "2"
            ]["url"]
        )
    doc = html.fromstring((raw / "wideasco2").read_text())
    tbl = [
        [norm(w) for w in tr if w.tag in ("th", "td")]
        for tr in doc.xpath("//table")[1].xpath(".//tr")
    ]
    assert [v[-3:] for v in tbl[1:]] == [
        ["11.4", "15", "13.2"],
        ["13.6", "21", "17.9"],
        ["Not evaluable", "16.1", "16.1"],
        ["3.7", "3.7", "3.7"],
        ["16.6", "19.0", "18.0"],
    ], tbl
    assert "18 pts had progressive disease" in text("wideasco2")
    assert "16 (26%" in text("widelan2") and "5·5 months" in text("widelan2")
    assert j("update5")["message"]["total-results"] == 0
    q = j("cited5")
    assert q["hitCount"] == len(q["citationList"]["citation"]) == 370
    assert (
        sum(
            bool(
                re.search(
                    r"\bEMC\b|chondrosarcoma|extraskelet|NR4A3|tazemetostat|epithelioid sarcoma|EZH.?202|INI.?1[- ]negative",
                    x["title"],
                    re.IGNORECASE,
                )
            )
            for x in q["citationList"]["citation"]
        )
        == 59
    )
    assert len(j("studies")["resultList"]["result"]) == j("studies")["hitCount"] == 199


if __name__ == "__main__":
    assert [{k: str(v) for k, v in t.items()} for t in recalc()] == read("bounds.csv")
    calculations()
    if len(sys.argv) > 1:
        rawtest(Path(sys.argv[1]))
    print("Verified bounds for all eight groups and FDA and abstract calculations")
