"""GeDDiS checks for printed aggregate results and a conditional Greenwood sensitivity."""

import csv
import json
import re
import sys
from hashlib import sha256
from math import erfc, exp, log, sqrt
from pathlib import Path

P = Path(__file__).resolve().parent
s = json.loads((P / "sources.json").read_text())


def counts():
    assert 497 - 91 - 96 - 53 == 129 + 128 == 257
    assert 257 - 6 - 1 - 6 == 244 and 36 + 15 == 51
    assert [129 - 1, 128 - 2] == [128, 126]
    assert 126 - 8 == 118
    assert [129 - 71, 128 - 49] == [58, 79]
    assert [
        sum(r)
        for r in [[34, 2, 1, 5, 5, 4, 1, 1, 5, 0], [39, 2, 13, 5, 4, 3, 1, 2, 9, 1]]
    ] == [58, 79]
    assert 106 + 117 == 223 and 106 + 10 + 117 + 5 == 238
    assert 67 + 1 + 2 + 4 == 74 and 76 + 1 + 0 + 3 == 80 and 74 + 80 == 154
    assert [sum(a) for a in [(2, 23, 60, 25, 19), (0, 25, 50, 27, 26)]] == [129, 128]
    assert [round(2500 / n) for n in [129, 128]] == [19, 20]
    assert [round(8500 / n, 1) for n in [129, 110]] == [65.9, 77.3]
    for a, b, expect in [
        ((15, 17), (15, 10), (32, 25)),
        ((25, 1), (13, 2), (26, 15)),
        ((8, 0), (17, 0), (8, 17)),
        ((18, 0), (2, 0), (18, 2)),
        ((10, 0), (11, 2), (10, 13)),
    ]:
        assert (sum(a), sum(b)) == expect
    assert 27 + 15 + 18 + 19 + 22 + 10 == 111 and round(11100 / (155 + 130)) == 39
    assert [round(100 * n / d, 1) for n, d in [(59, 127), (57, 123)]] == [46.5, 46.3]
    median, control = 23.7, 23.3
    assert 20 < median < 28 and 19.6 < control < 30.4
    assert 63 + 64 == 127 and 127 - 120 == 7
    for level, z in [(95, 1.95996), (99, 2.57583)]:
        print(
            "Approximate normal P from interval if",
            level,
            "percent",
            round(erfc(5.1 * z / (9.85 * sqrt(2))), 4),
        )
    assert [r["id"] for r in csv.DictReader((P / "checks.csv").open())] == [
        f"geddis-{i:02}"
        for i in range(1, 1 + sum(1 for r in csv.DictReader((P / "checks.csv").open())))
    ]


def upper(prob, g):
    return prob ** exp(1.96 * sqrt(g) / log(prob))


def curve():
    assert round((398.681 - 348.014) * 24 / 43.428, 1) == 28
    for p in (0.423141, 0.407526):
        # Sensitivity over plateaus perturbed by +/- 0.001 and up to six censors.
        lo = p - 0.001
        hi = p + 0.001
        gmin = (1 / hi - 1) / 128
        gmax = (1 / lo - 1) / (128 - 6 / lo)
        a, b = upper(lo, gmin), upper(hi, gmax)
        print("Approx. S, bounds on log-log upper limit", p, a, b)
        if p > 0.42:
            assert a > 0.5
        else:
            assert b < 0.5


def replay(raw):
    import fitz
    from lxml import etree as ET
    from lxml import html

    for name, item in s["items"].items():
        if "sha256" in item:
            assert sha256((raw / name).read_bytes()).hexdigest() == item["sha256"], name

    def xml(name):
        return ET.parse(str(raw / name))

    def text(a):
        return " ".join("".join(a.itertext()).split())

    def pdf(name):
        with fitz.open(raw / name) as f:
            return " ".join(" ".join(p.get_text() for p in f).split())

    def web(name):
        return " ".join(
            " ".join(html.parse(str(raw / name)).getroot().itertext()).split()
        )

    assert json.load((raw / "updates").open())["message"]["total-results"] == 0
    assert json.load((raw / "later_updates").open())["message"]["total-results"] == 0
    assert "23.7 weeks (95% CI 18.1–20.0)" in pdf("PMC7203838.pdf")
    assert "an ORR of 19% and 20%, respectively" in pdf("PMC9326030.pdf")
    assert [a.get("RefType") for a in xml("pm").findall(".//CommentsCorrections")] == [
        "CommentIn"
    ]
    assert "18·1-20·0" in text(xml("pm").getroot())
    assert text(xml("main").getroot()).count("18·1–20·0") == 2
    main = pdf("PMC5622179.1.pdf")
    assert "−5·1 (−15·0 to 4·7)" in text(xml("main").getroot())
    assert main.count("18·1–20·0") == 2
    for a in [
        "both are included in the intention-to- treat analysis and received treatment",
        "23·7 weeks",
        "previous 6 months",
    ]:
        assert a in main, a
    supp = pdf("mmc1.pdf")
    a = supp.split("Appendix Table 3.")[1].split("Appendix Table 4.")[0]
    assert (
        a.count("Major") == 36
        and a.count("Minor") == 15
        and a.count("Major (ineligible)") == 2
    )
    for anchor in [
        "Malignant solitary fibrous tumour",
        "Extra-skeletal myxoid chondrosarcoma",
        "Participants who did not start treatment are included",
        "118 (92·2%)",
    ]:
        assert anchor in supp, anchor
    assert "6 weeks prior to trial entry" in pdf("isrpdf")
    assert "previous 6 months" in web(
        "eu"
    ) and "Extra-skeletal myxoid chondrosarcoma" in web("eu")
    reg = web("eur")
    for anchor in [
        "23.7 (18.1 to 28.0)",
        "23.3 (19.6 to 30.4)",
        "67.3 (53.1 to 83.1)",
        "76.3 (60.0 to 91.3)",
        "59/127",
        "57/123",
        "0.464 (0.375 to 0.548)",
        "0.463 (0.375 to 0.546)",
        "21 May 2020",
        "07 Apr 2017",
        "71 / 126",
        "69 / 128",
        "Point estimate -5.1 Confidence interval level 95%",
    ]:
        assert anchor in reg, anchor
    for item, dox, gem in [
        ("Complete Response (CR)", 2, 0),
        ("Partial Response (PR)", 23, 25),
        ("Stable Disease (SD)", 60, 50),
        ("Progressive Disease (PD)", 25, 27),
        ("Not Evaluable", 19, 26),
    ]:
        assert f"{item} {gem} {dox}" in reg
    with fitz.open(raw / "PMC5622179.1.pdf") as doc:
        drawings = doc[6].get_drawings()
        paths = [a["items"] for a in drawings if len(a["items"]) > 100 and a["color"]]
        for i, c in enumerate(paths):
            y0 = 136.956 if i < 2 else 365.248
            segments = sorted(
                [
                    (
                        (min(u.x, v.x) - 348.014) * 24 / 43.428,
                        (max(u.x, v.x) - 348.014) * 24 / 43.428,
                        1 - (u.y - y0) / 128.332,
                    )
                    for k, u, v in c
                    if abs(u.y - v.y) < 0.001 and abs(u.x - v.x) > 0.04
                ]
            )
            if i == 1:
                before = next(s for l, h, s in segments if l < 27 < h)
                t, _, after = next((l, h, s) for l, h, s in segments if l < 28.3 < h)
                assert (
                    round(t, 1) == 28
                    and abs(before - 0.423141) < 0.0001
                    and abs(after - 0.407526) < 0.0001
                )
            if i != 1:
                assert (
                    next(round(l, 1) for l, h, s in segments if s <= 0.5)
                    == [23.3, None, 76.3, 67.3][i]
                )
            if i < 2:
                assert (
                    next(round(s * 100, 1) for l, h, s in segments if l < 24.03 < h)
                    == [46.3, 46.4][i]
                )
    ids = json.load((raw / "el").open())["linksets"][0]["linksetdbs"][0]["links"]
    meta = [r for j in range(3) for r in xml("pm" + str(j)).findall(".//PubmedArticle")]
    assert len(set(ids)) == 298 and set(ids) == {r.findtext(".//PMID") for r in meta}
    keys = {
        r.findtext('.//PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]') for r in meta
    } - {None}
    matches = []
    tested = candidates = 0
    for k in sorted(keys):
        if "sha256" not in s["items"][k]:
            continue
        tested += 1
        r = xml(k)
        refs = {
            i.get("id")
            for i in r.findall(".//ref")
            if re.search("30622-8|28882536|GeDDiS", text(i), re.IGNORECASE)
        }
        passages = [
            text(p)
            for p in r.findall(".//body//p") + r.findall(".//body//tr")
            if any(x.get("rid") in refs for x in p.findall(".//xref"))
            or "geddis" in text(p).lower()
        ]
        t = "\n".join(passages)
        candidates += bool(t)
        if re.search(r"18[.,·]1.{1,15}(20|28)[.,·]0", t):
            matches.append(k)
    assert (len(keys), tested, candidates) == (279, 261, 247) and matches == [
        "PMC7203838"
    ]
    print("Archive passed. Direct interval string hits", matches)


if __name__ == "__main__":
    counts()
    curve()
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]))
