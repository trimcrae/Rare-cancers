"""Audit the public George article and two earlier ASCO records. No network."""

import csv
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent


def read(p):
    return json.loads(p.read_bytes())


def rows(k):
    with (HERE / (k + ".csv")).open() as fp:
        return list(csv.DictReader(fp))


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


def displayed(raw):
    """Extend the 15 December George linkage vector extraction to the PET plot."""
    import pymupdf

    with pymupdf.open(raw / "epdf2716937", filetype="pdf") as doc:
        dr = doc[4].get_drawings()
        bg = dr[1]["rect"].y0
        border = dr[22]["rect"]
        edges = []
        for d in dr[1:22]:
            rect = d["rect"]
            ends = (rect.y0, rect.y1)
            assert min(abs(e - bg) for e in ends) < 0.01
            edges.append(max(ends, key=lambda e: abs(e - bg)))
        return {
            "km": extract(raw),
            "baseline": round(bg, 3),
            "edges": [round(e, 3) for e in edges],
            "lines": [round(border.y0, 3), round(border.y1, 3)],
        }


def graphs(data):
    # Condition on no delayed entry, event before censor at ties, one exit per tick.
    curves = data["km"]
    fit = {
        k: events(v, n, 0.006)
        for k, v in curves.items()
        for n in [{"A": 21, "B": 21, "C": 6, "All": 48}[k]]
    }
    for ev in (1, 0):
        combined = sorted(t for k in "ABC" for t, d in fit[k] if d == ev)
        single = sorted(t for t, d in fit["All"] if d == ev)
        assert max(abs(x - y) for x, y in zip(combined, single, strict=True)) < 0.08
        assert len(single) == (34 if ev else 9)
    assert not events(curves["A"], 18, 0.006) and not events(curves["C"], 9, 0.006)
    n = 48
    s = Fraction(1)
    for t, d in sorted(fit["All"], key=lambda z: (z[0], -z[1])):
        s *= Fraction(n - d, n)
        n -= 1
        if s <= 0.5:
            break
    assert round(t, 1) == 1.8
    for span in (30, 30.44, 31):
        for k, ev, lo, hi in [
            ("B", 1, 15, 17),
            ("B", 0, 23, 25),
            ("A", 0, 15, 17),
            ("C", 1, 50, 53),
        ]:
            assert lo < max(m for m, d in fit[k] if d == ev) * span / 7 < hi
    pos, neg = data["lines"]
    values = data["edges"]
    assert len(values) == 21 and values == sorted(values, reverse=True)
    assert sum(e > neg for e in values) == 10 and min(values) > pos
    gaps = [min(abs(e - pos), abs(e - neg)) for e in values]
    assert 0.6 < min(gaps) < 0.8
    assert sum(e > data["baseline"] for e in values) == 18
    print(
        "KM median months",
        round(t, 3),
        "nearest plotted PET gap (pt)",
        round(min(gaps), 3),
    )


def margins():
    assert [round(20 / n * 100) for n in (48, 51)] == [42, 39]
    assert [round((1 - 0.025 ** (1 / n)) * 100, 1) for n in (9, 6, 20)] == [
        33.6,
        45.9,
        16.8,
    ]
    assert [round(x * 100 / 52) for x in (26, 22, 16, 14, 11, 11, 10, 6, 1)] == [
        50,
        42,
        31,
        27,
        21,
        21,
        19,
        12,
        2,
    ]
    assert 40 + 40 + 6 == 86 and 10 + 11 == 21 and 2 * 2 + 2 == 6
    assert 86 - 4 * 21 == 2 and 86 <= 5 * 21
    assert [round(100 * n / 86) for n in (40, 40, 6)] == [47, 47, 7]
    assert (10 - 4, 21 - 5) == (6, 16)
    assert 20 + 21 == 17 + 24 == 41 and 20 + 19 == 39 and 2 + 1 + 5 + 2 + 1 == 11
    assert 1 + 1 + 1 + 1 + 2 == 6 and 19 - 1 - 6 == 12
    # All feasible allocations of four eventual treated but unassessed, assuming nested treated cohorts.
    # No transfers between A and B. Use original allocations for all chordomas.
    fits = []
    for a in range(5):
        for b in range(5):
            left = 4 - a - b
            if left < 0:
                continue
            later = (21 - 20 + a, 21 - 21 + b, 6)
            assert sum(later) + left == 52 - 41
            fits.append(b)
    assert set(fits) == set(range(5))
    # Fixed roster even among 39 with available results under frozen best-response categories.
    # Of 48, 17 stable + 1 PR + 21 PD leaves four SD and five PD among nine.
    assert (21 - 17, 26 - 21) == (4, 5)
    # One feasible allocation has both pending B results stable, another has both progressing.
    assert all(0 <= 4 - x <= 7 and 0 <= 5 - (2 - x) <= 7 for x in range(3))


def source_check(raw, manifest, docs, plot):
    from lxml import html

    def norm(t):
        return " ".join("".join(t.itertext()).split())

    for k, m in manifest["items"].items():
        if m.get("sha256"):
            b = (raw / k).read_bytes()
            assert hashlib.sha256(b).hexdigest() == m["sha256"], k
    assert displayed(raw) == plot
    main = html.parse(str(raw / "pmc")).find(".//article")
    assert all(
        main.find('.//li[@id="B' + str(i) + '"]') is not None for i in range(1, 41)
    )
    assert len(list(main.iter("table"))) == 5
    body = norm(main)
    for term in (
        "ed 5.",
        "fewer than three",
        "PR < −25% ≤ SD ≤ +25% < PD",
        "after one cycle",
        "other leukopenias (12%)",
        "numerous objective responses",
    ):
        assert term in body, term
    tables = [
        [[norm(td) for td in tr.xpath("td|th")] for tr in table.iter("tr")]
        for table in main.iter("table")
    ]
    hist = [x for x in tables[0] if x[0].startswith("Extraskeletal")]
    assert hist == [["Extraskeletal myxoid chondrosarcoma", "1", "2"]]
    assert [x[1:] for x in tables[1][-4:]] == [
        ["18", "0", "", "2", "11", "2", "11"],
        ["21", "1", "4", "4", "19", "3", "14"],
        ["9", "0", "", "4", "44", "2", "22"],
        ["48", "1", "2", "10", "20", "6", "12"],
    ]
    for group, n in enumerate([[11, 3, 2, 1, 1], [5, 4, 3, 3, 2, 1, 1, 1, 1], [9]]):
        assert sum(n) == (18, 21, 9)[group]
        assert all(
            [str(v), str(round(v * 100 / 48))] in [r[1:] for r in tables[0]] for v in n
        )
    durations = tables[2][1:]
    assert [x[3] for x in durations] == [
        "56",
        "58+",
        "24",
        "68+",
        "67+",
        "28",
        "16",
        "70+",
        "51",
        "18",
        "17",
    ]
    assert all(x[2] == "SD" for x in durations[1:])
    assert [x[0] for x in durations if x[-1] == "Progressive disease"] == [
        "B",
        "B",
        "C",
    ]
    assert [x[1::2] for x in tables[3][-3:]] == [
        ["40/86", "10/21"],
        ["40/86", "11/21"],
        ["6/86", "0/21"],
    ]
    ae = {
        x[0]: list(map(int, x[1:])) for x in tables[4] if len(x) == 9 and x[1].isdigit()
    }
    assert len(ae) == 18
    assert [
        (k, i)
        for k, v in ae.items()
        for i in range(0, 8, 2)
        if round(100 * v[i] / 52) != v[i + 1]
    ] == [("Anemia", 6)]
    assert [k for k, v in ae.items() if sum(v[0:6:2]) != v[6]] == ["Mucositis"]
    assert sum(v[2] for v in list(ae.values())[-3:]) == 9
    for k in ("up10529", "up10533", "updates"):
        assert read(raw / k)["message"]["total-results"] == 0
    assert not ElementTree.parse(raw / "pm").findall(".//CommentsCorrectionsList")
    for k in ("10529", "10533"):
        doi = read(raw / ("xr" + k))["message"]["DOI"].lower()
        assert doi in docs and read(raw / ("oa" + k))["doi"].lower().endswith(doi)

    def text(k):
        words = read(raw / k)["abstract_inverted_index"]
        return " ".join(
            w for i, w in sorted((i, w) for w, ns in words.items() for i in ns)
        )

    p, c = text("oa10529"), text("oa10533")
    assert "PR ≤ - 25% < SD < +25% ≤ PD" in p and "Keohan" in p and "86 lesions" in p
    assert "6/19" in c and "11/20" in c and "18 - 86" in c and "Van den Abbeele" in c
    assert "chondrosarcoma" not in (p + c).lower()
    assert "No PR were seen in pts with MFH, synovial sarcoma" in text("r38")
    assert "no RECIST responses" in text("r40")
    assert (
        b"3rd Edition, Volume 5" in (raw / "who").read_bytes()
        and b"5th Edition, Volume 3" in (raw / "who2").read_bytes()
    )
    registry = read(raw / "registry")
    prot = registry["protocolSection"]
    assert all(
        "once every 3 cycles" in x["description"]
        for x in prot["armsInterventionsModule"]["armGroups"]
    )
    assert (
        "No more than 3 prior cytotoxic"
        in prot["eligibilityModule"]["eligibilityCriteria"]
    )
    r = registry["resultsSection"]
    count = lambda x: int(x["categories"][0]["measurements"][0]["value"])
    outcomes = r["outcomeMeasuresModule"]["outcomeMeasures"]
    assert len(outcomes) == 1 and list(map(count, outcomes[0]["classes"])) == [
        1,
        21,
        26,
    ]
    base = r["baselineCharacteristicsModule"]["measures"]
    assert [
        [int(c["measurements"][0]["value"]) for c in b["classes"][0]["categories"]]
        for b in base
    ] == [[1, 45, 7], [28, 25]]
    v = r["adverseEventsModule"]
    assert sum(i["stats"][0]["numAffected"] for i in v["seriousEvents"]) == 12
    assert v["eventGroups"][0]["seriousNumAffected"] == 9


def main():
    ledger, cover, bib = map(rows, ["checks", "coverage", "references"])
    assert [r["id"] for r in ledger] == [f"pettrial-{n:02d}" for n in range(1, 36)]
    docs = {r["report"] for r in ledger}
    assert len(docs) == 3
    for key in ["PMID:19451429", *(f"DOI:{d}" for d in docs if "suppl" in d)]:
        assert {r["area"] for r in cover if r["record"] == key} == {
            "text",
            "tables",
            "figures",
            "linked sources",
            "supplements",
            "results",
        }
    assert [r["number"] for r in bib] == list(map(str, range(1, 41)))
    plot = read(HERE / "plots.json")
    manifest = read(HERE / "sources.json")
    assert all(
        m["url"].startswith("https://") and (m.get("error") or len(m["sha256"]) == 64)
        for m in manifest["items"].values()
    )
    margins()
    graphs(plot)
    if len(sys.argv) > 1:
        source_check(Path(sys.argv[1]), manifest, docs, plot)
    print(
        len(ledger),
        "checks,",
        len(cover),
        "coverage entries,",
        len(bib),
        "reference comparisons. Source replay",
        len(sys.argv) > 1,
    )


if __name__ == "__main__":
    main()
