"""Reproduce public-report comparisons without assuming individual case assignments."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from math import exp, log, prod, sqrt
from pathlib import Path

here = Path(__file__).resolve().parent


def ci(n, events, c):
    # At most one censor before six. c is the number of preceding failures.
    if events + int(c is not None) > n:
        return ()
    nums = [n - i - int(c is not None and i >= c) for i in range(events)]
    surv = prod((a - 1) / a for a in nums)
    if not 0 < surv < 1:
        return ()
    se = sqrt(sum(1 / a / (a - 1) for a in nums)) / abs(log(surv))
    return tuple(
        round(v * 100, 1)
        for v in (
            surv,
            surv ** exp(1.95996398454 * se),
            surv ** exp(-1.95996398454 * se),
        )
    )


def pairs(tot, targets):
    options = []
    for n0 in range(tot[0] - 2, tot[0] + 1):
        n1 = 34 - n0
        if n1 > tot[1] or n1 < tot[1] - 2:
            continue
        for e in range(max(0, 21 - n1), min(n0, 21) + 1):
            k = 21 - e
            for i in [None, *range(e + 1)]:
                if ci(n0, e, i) != targets[0]:
                    continue
                for j in [None] if i is not None else range(k + 1):
                    if ci(n1, k, j) == targets[1]:
                        options.append(((n0, e, i), (n1, k, j)))
    return options


groups = [
    ((27, 9), ((32, 15.2, 50.2), (51.9, 16.4, 78.8))),
    ((23, 13), ((40.9, 20.9, 60.1), (28.6, 7, 55.5))),
    ((13, 23), ((18.2, 2.9, 44.2), (45.9, 23.9, 65.5))),
    ((25, 11), ((39, 18.9, 58.6), (30, 7.1, 57.8))),
]


def inverse(target, maximum):
    return [
        (n, e, c)
        for n in range(2, maximum + 1)
        for e in range(1, n)
        for c in [None, *range(e + 1)]
        if ci(n, e, c) == target
    ]


def feasible(n_t, targets):
    a, b = [inverse(t, n) for t, n in zip(targets, n_t)]
    return [
        (x, y)
        for x in a
        for y in b
        if (x[2] is None) != (y[2] is None)
        and x[0] + y[0] <= 34
        and x[1] + y[1] <= 21
        and 21 - x[1] - y[1] <= 34 - x[0] - y[0]
    ]


def replay():
    # A fixed 12 still at risk from 34 with c censors gives lower bound 12/(34-c).
    assert 12 / 34 < 0.3685 and 12 / 32 > 0.3695
    assert [(i, ci(34, 21, i)) for i in range(22) if ci(34, 21, i)[0] == 36.9] == [
        (11, (36.9, 21.0, 52.9))
    ]
    expected = [
        ((25, 17, None), (9, 4, 2)),
        ((22, 13, None), (12, 8, 4)),
        ((11, 9, None), (21, 11, 6)),
        ((22, 13, 7), (10, 7, None)),
    ]
    for i, group in enumerate(groups):
        assert pairs(*group) == ([expected[i]] if i < 2 else [])
        assert feasible(*group) == [expected[i]]
    assert sum([5, 3, 3, 2, 2, 2, 1, 1, 1]) == 20
    assert sum([10, 4, 3, 3, 3, 3, 2, 2, 2, 1, 3]) == 36
    assert all((r - 658.5) / 59.09 > 24 for r in (2489, 2196))
    # Conventional + clear cell TTP. Earliest first crossing vs a censoring alternative.
    times = [13, 2, 1, 5, 23, 6, 6, 8]

    def median(events):
        n = 8
        s = 1.0
        for t, i in sorted((t, i) for i, t in enumerate(times)):
            if i in events:
                s *= (n - 1) / n
                if s <= 0.5:
                    return t
            n -= 1

    assert median({1, 2, 3, 4, 7}) == 8 and median({1, 2, 3, 4}) == 23
    assert prod((n - 1) / n for n in (8, 7, 6, 5)) == 0.5
    assert 113 + 42 + 17 + 2 + 6 == 180
    assert 63 + 6 + 7 == 76 and 63 + 3 + 7 == 73 and round(100 * 63 / 66) == 95
    assert (round(100 * 63 / 73, 1), round(100 * 63 / 76, 1)) == (86.3, 82.9)
    for n, k in [(50, 2), (100, 10)]:
        described = (
            set(range(k)) | set(range(k, n // 2)) | set(range(n // 2 + 1, n + 1))
        )
        assert set(range(n + 1)) - described == {n // 2}
    # Existence example only, no reconstruction of the Indian patient rows.
    cycles = [1] + [3] * 8 + [4] * 6 + [5, 12, 16, 17, 17]
    assert sum(cycles) == 116 and len(cycles) == 20 and cycles[9:11] == [4, 4]
    assert 1 + 10 + 3 == 14 < 0.8 * 20
    assert [round(x / y, 2) for x, y in [(228, 45), (187, 39)]] == [5.07, 4.79]
    assert [round(x / y, 1) for x, y in [(228, 14), (187, 17)]] == [16.3, 11]
    start = date(2022, 2, 1)
    early = start + timedelta(weeks=2 + 5 + 4)
    assert early == date(2022, 4, 19)
    assert (early.replace(year=2024) - date(2024, 3, 20)).days == 30
    assert (
        45632 + 3803 + 1526 == 50961
        and 5 + 2 + 2 + 1 + 1 == 5 + 6 == 11
        and 69 * 3 == 207
    )


def rows(name):
    with (here / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


papers = {
    "28852958": ("PMC5574947", 2, 2, 15),
    "36568164": ("PMC9780071", 3, 1, 29),
    "27068820": ("PMC4828789", 2, 3, 14),
    "34568214": ("PMC8460345", 2, 4, 26),
    "38596626": ("PMC11002829", 1, 1, 25),
    "27764830": ("PMC5130597", 0, 3, 20),
}


def norm(x):
    return " ".join("".join(x.itertext()).split())


def raw_check(raw, book):
    for name, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / name).read_bytes()).hexdigest() == r["sha256"]
            ), name

    def article(key):
        return ET.parse(raw / key)

    for p, (k, nt, nf, nr) in papers.items():
        a = article(k)
        assert p == a.findtext('.//article-id[@pub-id-type="pmid"]')
        assert [
            len(a.findall(".//" + x))
            for x in ["table-wrap", "fig", "ref", "supplementary-material"]
        ] == [nt, nf, nr, 0]
        assert (
            a.find('.//article-id[@pub-id-type="doi"]').text.lower()
            in book["identifiers"][p]["doi"]
        )

    def table(p, i):
        t = article(papers[p][0]).findall(".//table-wrap")[i]
        return [[norm(x) for x in row] for row in t.findall(".//tr")]

    j = table("28852958", 1)[1:]
    assert [x[-1] for x in j] == [
        ">13",
        "2",
        "1",
        "5",
        "23",
        ">26",
        "8",
        ">6",
        ">6",
        "8",
    ]
    assert [
        sum(t in row[2].lower() for row in j)
        for t in ["nausea", "fatigue", "tumor pain", "hypertension"]
    ] == [4, 4, 4, 3]
    data = table("27068820", 1)[2:-1]
    vals = [[int(x.rstrip("ab")) for x in r[1:]] for r in data]
    assert list(map(sum, zip(*vals))) == [76, 73, 63, 6, 7]
    assert all(row[0] == sum(row[2:]) for row in vals) and vals[7] == [2, 2, 1, 1, 0]
    assert all(
        x in norm(article("PMC9780071").find("body"))
        for x in ("0.2037", "0.6941", "0.7922", "0.0721", "0.0027")
    )
    assert "116" in norm(article("PMC8460345").find("body"))
    assert "45,632" in norm(article("PMC5130597").find("body"))
    s = norm(article("PMC11002829").getroot())
    assert all(
        x in s
        for x in (
            "February 2022",
            "unclassified pleomorphic",
            "172318710423",
            "141722814230",
            "two years post-surgery",
        )
    )
    assert "each case, the cause was diagnosed" in norm(
        article("body41226960").find("body")
    )
    assert "Clear Cell Sarcoma5207" in norm(article("body33994796").getroot())
    for k in ["corr38596626", "corr27764830", "up28852958", "up36568164"]:
        assert json.loads((raw / k).read_bytes())["message"]["total-results"] == 0
    for p in papers:
        assert not any(
            x.find(".//CommentsCorrections") is not None
            for x in article("pub").iter("PubmedArticle")
            if x.findtext(".//PMID") == p
        )


def main():
    replay()
    c = rows("checks.csv")
    b = rows("coverage.csv")
    p = rows("passages.csv")
    manifest = json.loads((here / "sources.json").read_bytes())
    assert len(c) == 29 and len(b) == 54 and len(p) == 9
    assert [r["id"] for r in c] == [f"meds-{i:02}" for i in range(1, 30)]
    assert {r["report"] for r in c} == {
        manifest["identifiers"][x]["doi"].split("doi.org/")[1] for x in papers
    }
    for x in papers:
        assert {r["area"] for r in b if r["record"] == "PMID:" + x} == {
            "tables",
            "text",
            "figures",
            "results",
            "supplements",
            "linked sources",
        }
    assert all(z["key"] in manifest["items"] for z in p)
    if len(sys.argv) > 1:
        raw_check(Path(sys.argv[1]), manifest)
    print(
        "Six reports, 29 checks, 54 coverage rows, nine linked passages verified",
        "with raw receipts" if len(sys.argv) > 1 else "offline",
    )


if __name__ == "__main__":
    main()
