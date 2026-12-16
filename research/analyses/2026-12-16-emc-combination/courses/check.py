import csv
import hashlib
import json
import re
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


def inspect(raw, row, verbose=False):
    from lxml import etree as et
    from lxml import html

    k = row["pmcid"]
    r = {
        "pmid": row["pmid"],
        "doi": row["doi"],
        "pmcid": k,
        "file": "",
        "ref": "",
        "explicit": "",
        "range_only": "",
        "signals": "",
    }
    if not k:
        return r
    for key in [k, k + "x", k + "h"]:
        if not (raw / key).exists():
            continue
        h = key.endswith("h")
        doc = html.parse(str(raw / key)) if h else et.parse(str(raw / key))
        refs = doc.xpath("//li[@id]") if h else doc.xpath("//ref")
        refs = [
            x
            for x in refs
            if re.search(
                r"(?i)(?:Drilon.*(?:myxoid|EMC)|cncr\.23978|18951519)", norm(x)
            )
        ]
        if not refs:
            continue
        if h:
            assert (
                row["pmid"] in doc.xpath('//meta[@name="citation_pmid"]/@content')
                or row["pmid"] in (raw / key).read_text()
            )
        else:
            assert row["pmid"] in doc.xpath('//article-id[@pub-id-type="pmid"]/text()')
        r.update(file=key, ref="|".join(x.get("id", "") for x in refs))
        ids = r["ref"].split("|")
        nums = [int(m[1]) for x in refs if (m := re.match(r"^\[?(\d+)", norm(x)))]
        exp = []
        span = []
        sig = []
        for i, p in enumerate(
            doc.xpath(
                "//p[not(ancestor::li)]|//tr"
                if h
                else "//body//p|//tr|//floats-group//p"
            ),
            1,
        ):
            s = norm(p)
            link = p.xpath(".//a/@href") if h else p.xpath(".//xref/@rid")
            yes = any(set(v.lstrip("#").split()) & set(ids) for v in link)
            inside = any(
                int(a) < n < int(b)
                for a, b in re.findall(
                    r"(?<!\d)(\d{1,3})\s*[-–−—]\s*(\d{1,3})(?!\d)", s
                )
                for n in nums
            )
            hit = re.search(
                r"(?i)(?:\b82\s*%|65\s*%|58\s*%|25\s*%|\b41\s*%|\b34\s*%|5[.,]2\s*(?:mo|m\b)|\b32\s+(?:patients?|courses?|cycles?|regimens?)|\b8\s*(?:of|/)\s*32|stable disease|stabili[sz]ation|\bDrilon)",
                s,
            )
            if yes:
                exp.append(str(i))
            elif inside:
                span.append(str(i))
            if hit:
                sig.append(str(i))
            if verbose and (yes or inside or hit):
                j = hit.start() if hit else 70
                print(
                    k,
                    i,
                    "E" if yes else "R" if inside else "S",
                    s[max(j - 68, 0) : j + 129],
                )
        r.update(
            explicit="|".join(exp), range_only="|".join(span), signals="|".join(sig)
        )
        break
    return r


def readlines(raw):
    from PIL import Image

    for k, panel, top, bot, points in [
        ("fig2", "A", 25.5, 348.5, [(5, 226, 57), (10, 373, 31)]),
        ("fig2", "B", 25.5, 348.5, [(5, 629, 71), (10, 776, 58)]),
        ("fig2", "C", 461.5, 784.5, [(5, 226, 42), (10, 373, 21)]),
        ("fig2", "D", 461.5, 784.5, [(5, 555, 82), (10, 629, 65), (15, 702, 58)]),
        (
            "pic25",
            "PFS",
            46.5,
            627.5,
            [(3, 272, 69), (4, 316, 65), (6, 404, 40), (9, 536, 26)],
        ),
    ]:
        im = Image.open(raw / k).convert("L")
        for time, x, printed in points:
            points_y = [
                y
                for c in range(x - 3, x + 4)
                for y in range(int(top) - 6, int(bot) + 7)
                if im.getpixel((c, y)) < 170
            ]
            yield {
                "figure": k,
                "panel": panel,
                "unit": "months" if k == "pic25" else "years",
                "time": time,
                "printed": printed,
                "x": x,
                "top": top,
                "bottom": bot,
                "upper_ink": min(points_y),
                "lower_ink": max(points_y),
            }


def compare(r):
    from itertools import product

    top, bot = map(float, (r["top"], r["bottom"]))
    yy = [int(r["upper_ink"]), int(r["lower_ink"])]
    vals = [
        100 * (bot + b - y) / (bot + b - top - a)
        for a, b, y in product([-2, 2], [-2, 2], yy)
    ]
    p = int(r["printed"])
    return {
        "low": round(min(vals), 2),
        "high": round(max(vals), 2),
        "overlap": "yes" if min(vals) <= p + 0.5 and max(vals) >= p - 0.5 else "no",
    }


def validate():
    from itertools import product

    curves = read("curves.csv")
    passages = read("passages.csv")
    checks = read("checks.csv")
    assert len(checks) == 26
    assert len(passages) == len({r["pmid"] for r in passages}) == 75
    assert sum(bool(r["ref"]) for r in passages) == 68
    assert sum(bool(r["explicit"]) for r in passages) == 65
    assert all(r["explicit"] or r["range_only"] for r in passages if r["file"])
    assert len(curves) == 13
    assert all(
        {k: str(v) for k, v in compare(r).items()}
        == {k: r[k] for k in ("low", "high", "overlap")}
        for r in curves
    )
    assert [(r["panel"], r["time"]) for r in curves if r["overlap"] == "no"] == [
        ("D", "10"),
        ("D", "15"),
    ]
    assert all(r["root"] == "drilon-os" for r in checks[6:10] + checks[21:25])
    assert sum([2, 10, 10, 24, 20, 10, 7, 3]) == 53 + 15 + 11 + 7 == 86
    assert [round(7600 / d) for d in (86, 87)] == [88, 87]
    assert 51 + 22 == 73 and 18 + 9 == 27 and 10 + 9 == 19 and 23 + 13 == 36
    assert 18 + 10 - 23 == 9 + 9 - 13 == 5
    assert [round(i * 100 / 73) for i in [27, 19, 36]] == [37, 26, 49]
    assert 2 + 3 + 2 + 32 == 39 and (32 + 32 - 39, min(32, 32)) == (25, 32)
    assert 3 + 8 == 11 and 5 + 8 == 13 and 2 + 6 == 8 and 11 + 13 + 8 == 32
    # Distinct people with long stability, only short stability, or only progression.
    # Remaining outcomes of each type can be repeats on the same or earlier groups.
    feasible = [
        (long, stable)
        for long, stable in product(range(1, 9), range(1, 22))
        if long <= stable and stable - long <= 13 and 21 - stable <= 11
    ]
    assert {x for x, y in feasible} == set(range(1, 9)) and {
        y for x, y in feasible
    } == set(range(10, 22))
    if len(sys.argv) == 2:
        from lxml import etree as et
        from lxml import html
        from PIL import Image

        raw = Path(sys.argv[1])
        verify(raw)
        refset = json.loads((raw / "citing").read_text())["linksets"][0]["linksetdbs"][
            0
        ]["links"]
        assert set(refset) == {r["pmid"] for r in passages}
        assert [inspect(raw, x) for x in pmdata(raw / "meta0")] == passages
        art = E.parse(raw / "PMC2779719")
        source = norm(art.getroot())
        for s in (
            "86 patients of EMC were retrieved",
            "1975 and 2006",
            "76 of 86",
            "73 of whom",
            "date of wide local excision",
            "Overall survival (n = 86)",
            "All lines of therapy11138",
            "Current study (32/21)002111",
            "29 of 32 courses",
            "37% (27)",
            "26% (19)",
            "49% (36)",
            "82%, 65%, and 58%",
            "69%, 65%, 40%, and 26%",
        ):
            assert s in source, s
        assert not re.search(
            "chondrocranium|meningeal fibroblast", source, re.IGNORECASE
        )
        for abstract in [
            art.find(".//abstract"),
            E.parse(raw / "pm").find(".//Abstract"),
        ]:
            assert all(
                t in norm(abstract)
                for t in [
                    "87 patients",
                    "1975 and 2008",
                    "82%, 65%, and 58%",
                    "25% of patients",
                ]
            )
        assert not E.parse(raw / "pm").findall(".//CommentsCorrections")
        assert (
            json.loads((raw / "updates").read_text())["message"]["total-results"] == 0
        )
        assert [dict(r, **compare(r)) for r in readlines(raw)] == [
            {
                k: float(v) if k not in ("unit", "panel", "figure", "overlap") else v
                for k, v in r.items()
            }
            for r in curves
        ]
        bars = Image.open(raw / "fig1").convert("L")
        assert [
            round(
                (329 - min(y for y in range(22, 330) if bars.getpixel((x, y)) < 175))
                * 30
                / 313
            )
            for x in (101, 170, 238, 304, 379, 443, 511, 574)
        ] == [2, 10, 10, 24, 20, 10, 7, 3]
        # Repeat with twice the horizontal tolerance and a lighter threshold.
        im = Image.open(raw / "fig2").convert("L")
        for x, p in [(629, 65), (702, 58)]:
            top = min(
                y
                for u in range(x - 6, x + 7)
                for y in range(465, 780)
                if im.getpixel((u, y)) < 210
            )
            assert (100 * (788.5 - top) / 323 < p - 0.5) == (x == 702)
        texts = [
            "25% of patients",
            "more than six months in 25% of patients",
            "41% for < 6 months",
            "32/21",
            "5 months",
            "5.2 months",
            "63% and 13%",
            "meningeal fibroblasts",
            "65%, and 58%",
            "65 and 58%",
            "15 years of 58%",
            "58-60%",
            "48% of local recurrence",
        ]
        for r, phrase in zip(checks[13:], texts, strict=True):
            row = next(v for v in passages if v["doi"] == r["report"])
            k = row["file"]
            h = k.endswith("h")
            doc = html.parse(str(raw / k)) if h else et.parse(str(raw / k))
            ps = doc.xpath(
                "//p[not(ancestor::li)]|//tr"
                if h
                else "//body//p|//tr|//floats-group//p"
            )
            idx = int(
                re.search(r"blocks? (\d+)(?: and (\d+))?", r["locator"], re.IGNORECASE)[
                    1
                ]
            )
            if r["id"] == "courses-17":
                idx = 28
            assert str(idx) in row["explicit"].split("|") and phrase in norm(
                ps[idx - 1]
            ), (k, phrase)
    print(
        "Drilon cohort, exposure, 13 survival landmarks and forward evidence checked."
    )


validate()
