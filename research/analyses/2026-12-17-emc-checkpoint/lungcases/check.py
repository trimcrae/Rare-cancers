"""Run with no arguments or with the path to the receipts directory."""

import csv
import hashlib
import json
import math
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from statistics import mean, median, stdev

here = Path(__file__).resolve().parent


def read(k):
    with (here / k).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def survival(rows):
    """Time zero is retained. Tied deaths precede censoring."""
    s = 1
    history = {}
    for t in sorted({x for x, d in rows}):
        n = sum(x >= t for x, d in rows)
        s *= 1 - sum(x == t and d for x, d in rows) / n
        history[t] = s
    return (
        next((t for t, v in history.items() if v <= 0.5), None),
        *[round(history[max(x for x in history if x <= t)], 5) for t in [6, 12]],
    )


def logrank(rows):
    v = e = 0
    for t in sorted({x for x, d, h in rows if d}):
        n = sum(x >= t for x, d, h in rows)
        a = sum(x >= t and h for x, d, h in rows)
        m = sum(x == t and d for x, d, h in rows)
        b = sum(x == t and d and h for x, d, h in rows)
        e += b - a * m / n
        if n > 1:
            v += a * (n - a) * m * (n - m) / (n * n * (n - 1))
    return round(math.erfc(abs(e) / math.sqrt(2 * v)), 5)


def further(t2):
    for k in ["S", "RT", "CT"]:
        print(k, sum(k in r[4] and r[4] != "NS" for r in t2))
    for k in [5, 6, 8]:
        vals = [float(r[k]) for r in t2 if r[k].replace(".", "").isdigit()]
        print("A intervals", k, len(vals), median(vals), sorted(vals))
    for j in (0, 1, 2):
        items = []
        for r in t2:
            v = r[11].split("/")[-1]
            s = r[10].split("/")[j]
            if s != "NS" and v != "NS":
                items.append((float(v), r[12] == "Dead", s != "-"))
        print(
            "A CNS surgery, RT, CT",
            j,
            len(items),
            logrank(items),
            [survival([(t, d) for t, d, s in items if s == q]) for q in [True, False]],
        )
        if j == 0:
            print("omit", logrank([r for r in items if r[0] != 8]))
    for l in ["1", "2", "3", "Conventional", "Dedifferentiated", "Mesenchymal"]:
        v = [
            float(r[8])
            for r in t2
            if l in r[3].split("/") and r[8].replace(".", "").isdigit()
        ]
        print("A", l, len(v), median(v), sorted(v))


def audit(t2):
    further(t2)
    assert len(t2) == 56 and all(len(r) == 13 for r in t2)
    assert Counter(r[3].split("/")[0] for r in t2) == {
        "NS": 16,
        "Conventional": 19,
        "Mesenchymal": 7,
        "Clear cell": 2,
        "Periosteal": 1,
        "Dedifferentiated": 11,
    }
    assert Counter(r[3].split("/")[-1] for r in t2) == {
        "NS": 23,
        "3": 21,
        "1": 5,
        "2": 7,
    }
    assert [sum(r[2].endswith(k) for r in t2) for k in ["*", "†"]] == [4, 4]
    for values in ([x[1].split("/")[0] for x in t2], [r[9] for r in t2]):
        nums = [float(x) for x in values if x != "NS"]
        print("A ages", len(nums), round(mean(nums), 2), round(stdev(nums), 2))
    print("A raw delay and grade", Counter(r[8] for r in t2))
    print(
        "A brain therapy",
        Counter(
            "".join(x if x in ("NS", "-") else "+" for x in r[10].split("/"))
            for r in t2
        ),
    )
    for variant in ["omit", "8"]:
        data = []
        for r in t2:
            v = r[11].split("/")[-1]
            if "/" not in r[11]:
                assert "Zoccali" in r[0] and v == "8.0"
                if variant == "omit":
                    continue
            if v != "NS":
                assert r[12] in ("Alive", "Dead")
                data.append((float(v), r[12] == "Dead", r[10].split("/")[0]))
        print(
            "A",
            variant,
            len(data),
            [sum(t >= k for t, d, h in data) for k in [6, 12]],
            [sum(t > k for t, d, h in data) for k in [6, 12]],
        )
        for label, choices in [
            ("all", None),
            ("surgery", {"S", "GTR", "STR"}),
            ("none", {"-"}),
        ]:
            rows = [(x, d) for x, d, h in data if not choices or h in choices]
            print(label, len(rows), sum(d for x, d in rows), survival(rows))
    print("A Zoccali sensitivity only, non-EMC")


def text(n):
    return " ".join("".join(n.itertext()).split())


def raw_checks(folder):
    for key, item in meta["items"].items():
        if item.get("sha256"):
            assert (
                hashlib.sha256((folder / key).read_bytes()).hexdigest()
                == item["sha256"]
            ), key

    def load(k):
        return ET.parse(folder / k)

    def tables(k):
        return [
            [[text(cell) for cell in tr] for tr in node.iter("tr")]
            for node in load(k).iter("table")
        ]

    ab = [text(x) for x in load("pubCorrMatch").iter("Abstract")]
    assert len(ab) == 2 and ab[0] == ab[1] and "labourer" in ab[0]
    assert "77" in json.loads((folder / "jam8").read_text())["message"]["abstract"]
    g = tables("PMC12962739")[0][1:]
    assert len(g) == 11 and [r[6] for r in g] == [
        "NA",
        "6",
        "NA",
        "0",
        "0",
        "6",
        "1",
        "6",
        "1",
        "2",
        "6",
    ]
    assert (
        "53-year-old" in text(load("PMC12962739").find(".//body"))
        and g[-1][1] == "50, female"
    )
    assert "in 2 patients" in text(load("PMC3506900").find(".//body"))
    assert "8 of 32" in text(load("PMC2779719").find(".//body"))
    assert "distant metastasis" in text(load("PMC4247969").find(".//body"))
    for key, nf, nt, ns in [
        ("PMC3506900", 4, 0, 0),
        ("PMC12962739", 3, 1, 1),
        ("PMC10172009", 6, 4, 0),
        ("PMC4247969", 5, 0, 0),
    ]:
        assert [
            len(list(load(key).iter(tag)))
            for tag in ("fig", "table-wrap", "supplementary-material")
        ] == [nf, nt, ns]
    audit(tables("PMC10172009")[1][1:])

    dom = next(
        x
        for x in load("pubbase").iter("PubmedArticle")
        if x.findtext(".//PMID") == "14708728"
    )
    assert "t(9;17) instead of the more common t(9;22)" in text(dom.find(".//Abstract"))
    assert "t(9;22)(q22;q11)" in (folder / "PMC2949372").read_text()
    assert "t(9; 22) (q22; q11)" in text(load("PMC4492482").find(".//body"))
    assert "two thoracotomies in 2003" in (folder / "pan").read_text()


meta = json.loads((here / "sources.json").read_text())
if len(sys.argv) == 2:
    raw_checks(Path(sys.argv[1]))
checks = read("checks.csv")
cov = read("coverage.csv")
links = read("passages.csv")
assert (len(checks), len(cov), len(links)) == (80, 60, 32)
assert len({x["id"] for x in checks + links}) == 112
assert all(x["source"] in meta["items"] for x in links)
assert {r["report"].upper() for r in checks} == {r["record"] for r in cov}
for rec in {r["record"] for r in cov}:
    assert {r["area"] for r in cov if r["record"] == rec} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert [
    round(x * 100 / y, 1)
    for x, y in [(8, 38), (9, 38), (5, 38), (5, 33), (7, 33), (4, 9), (4, 11)]
] == [21.1, 23.7, 13.2, 15.2, 21.2, 44.4, 36.4]
assert 151 + 1000 + 338 - 489 - 845 - 108 + 3 == 50
assert round(6.3 / 3.2, 2) == 1.97
assert 2 + 5 + 3 + 6 + 8 + 8 == 32 and (2 + 6) / 32 == 0.25
assert 246 + 123 == 369 and 372 - 369 == 3
assert 2000 - (1997 - 14) == 17 and 2003 - (1997 - 14) == 20
assert 3 + 2 + 2 == 7 and 27 - 19 == 8
print("Six reports, 80 checks, 60 coverage rows, 32 linked passages or leads")
