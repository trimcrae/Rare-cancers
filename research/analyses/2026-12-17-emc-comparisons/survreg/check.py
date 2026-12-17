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


from fractions import Fraction as Q
from math import ceil, floor, log


def feasible(a, b, m, num, lo, hi):
    # pick m distinct event risk sets between b and a inclusive
    if not m:
        return lo <= num <= hi
    if a - b + 1 < m or num * (a - m) < a * lo or num * (b - 1) > hi * (b + m - 1):
        return False
    # maximum possible factor at next set using m consecutive deaths without censoring
    r0 = max(b + m - 1, ceil(m * num / (num - lo)))
    for r in range(r0, a + 1):
        if feasible(r - 1, b, m - 1, num * Q(r - 1, r), lo, hi):
            return True
    return False


def bound(N, points, slop=1):
    x = [(Q(1), Q(1))] + [
        (Q(2 * s - slop, 2000), Q(2 * s + slop, 2000)) for s in points
    ]
    r = 1
    D = 0
    logbook = []
    for j in range(len(points), 0, -1):
        lo = x[j][0] / x[j - 1][1]
        hi = x[j][1] / x[j - 1][0]
        assert 0 < lo < hi < 1
        mind = ceil(r * (1 - hi) / hi)
        maxd = floor(N * (1 - lo))
        best_d = best_r = N + 1
        for d in range(mind, maxd + 1):
            lb = max(d + r, ceil(d / (1 - lo)))
            if lb >= best_r:
                break
            for start in range(lb, min(best_r, N + 1)):
                if feasible(start, r + 1, d, Q(1), lo, hi):
                    best_d = min(best_d, d)
                    best_r = start
                    break
        assert best_d <= N
        r = best_r
        D += best_d
        logbook.append((best_d, r))
    return D, list(reversed(logbook))


import re

from lxml import html
from scipy.stats import beta


def lines(raw, k):
    return [
        [" ".join(c.text_content().split()) for c in v if c.tag in ("th", "td")]
        for v in html.fromstring((raw / k).read_bytes()).iter("tr")
        if not v.findall(".//tr")
    ]


def numbers(s):
    return [float(k) for k in re.findall(r"\d+(?:\.\d+)?", s)]


def match_rate(r, n):
    point, lo, hi = r
    hits = [k for k in range(n + 1) if abs(k * 100 / n - point) <= 0.050001]
    assert len(hits) == 1, (r, n)
    k = hits[0]
    limits = [
        100 * beta.ppf(0.025, k, n + 1 - k) if k else 0,
        100 * beta.ppf(0.975, k + 1, n - k) if k < n else 100,
    ]
    assert max(abs(x - y) for x, y in zip(limits, [lo, hi])) <= 0.050001, (
        n,
        k,
        r,
        limits,
    )
    return k


def cross(raw):
    data = json.loads((raw / "NCT02601950").read_bytes())
    r = data["resultsSection"]
    EU = lines(raw, "adulteu")

    def row(i):
        return EU[i - 1][1:]

    def ints(i):
        return [int(v.split()[0]) if v != "-" else 0 for v in row(i)]

    a = r["adverseEventsModule"]
    b = r["baselineCharacteristicsModule"]
    m = r["outcomeMeasuresModule"]["outcomeMeasures"]
    fl = r["participantFlowModule"]["periods"][0]
    ns = ints(187)
    assert sum(ns) == 267 and ns == ints(189) and sum(ints(188)) == 0
    for i, mark in enumerate(fl["milestones"], 187):
        assert ints(i) == [int(q["numSubjects"]) for q in mark["achievements"]]
    for drop in fl["dropWithdraws"]:
        label = drop["type"] if drop["type"] != "Other" else "Unspecified"
        j = next(j for j in range(190, 200) if EU[j - 1][0] == label)
        assert ints(j) == [int(q["numSubjects"]) for q in drop["reasons"]]
    assert list(map(sum, zip(*(ints(j) for j in range(190, 200))))) == ns
    for i, meas in enumerate(b["measures"]):
        cats = meas["classes"][0]["categories"]
        if not i:
            assert [numbers(v) for v in row(235)[:-1]] == [
                [float(q["value"]), float(q["spread"])]
                for q in cats[0]["measurements"][:-1]
            ]
            assert (
                abs(
                    sum(numbers(v)[0] * n for v, n in zip(row(235), ns)) / sum(ns)
                    - float(cats[0]["measurements"][-1]["value"])
                )
                < 0.1
            )
            continue
        table = []
        for cat in cats:
            vals = [int(q["value"]) for q in cat["measurements"]]
            assert sum(vals[:-1]) == vals[-1]
            target = range(238, 254) if i != 3 else range(242, 249)
            assert any(
                EU[j - 1][0].lower() == cat["title"].lower() and ints(j) == vals
                for j in target
            ), (cat["title"], vals)
            table.append(vals)
        assert list(map(sum, zip(*table))) == ns + [sum(ns)]
    starts = [i for i, z in enumerate(EU) if z[0] == "End point values"]
    assert len(starts) == len(m) == 10
    npoints = 0
    out = []
    for i, (j, endpoint) in enumerate(zip(starts, m, strict=True), 1):
        keys = endpoint["groups"]
        ns0 = [int(q["value"]) for q in endpoint["denoms"][0]["counts"]]
        assert EU[j][1:] == [z["title"] for z in keys] and ints(j + 2) == ns0
        offset = 4 if i not in [6, 8, 9] else 5
        for ix, block in enumerate(endpoint["classes"]):
            values = block["categories"][0]["measurements"]
            cells = [numbers(s) for s in row(j + offset + ix)]
            assert len(values) == len([c for c in cells if c])
            for q in values:
                t = next(h for h, key in enumerate(keys) if key["id"] == q["groupId"])
                obs = [
                    float(q[y]) if q[y] != "NA" else 99999
                    for y in ["value", "lowerLimit", "upperLimit"]
                    if y in q
                ]
                assert obs == cells[t], (i, ix, t, obs, cells[t])
                c = int(keys[t]["title"][-1])
                events = match_rate(obs, ns0[t]) if i in (1, 2, 9, 10) else ""
                out.append(
                    {
                        "endpoint": i,
                        "part": block.get("title", ""),
                        "cohort": c,
                        "N": ns0[t],
                        "value": q["value"],
                        "lower": q.get("lowerLimit", ""),
                        "upper": q.get("upperLimit", ""),
                        "inferred_count": events,
                    }
                )
                npoints += 1
    for i in range(1, 9):
        rows = [v for v in out if v["cohort"] == i]
        response = next(z["inferred_count"] for z in rows if z["endpoint"] in (1, 10))
        assert response == ints(334)[i - 1]
        for idx in [6, 8, 9]:
            v = [float(z["value"]) for z in rows if z["endpoint"] == idx]
            assert v == sorted(v, reverse=True)
    ae_counts = []
    for kind, measures in [
        ("serious", "occurrences causally related to treatment / all"),
        ("other", "occurrences all number"),
    ]:
        records = a[kind + "Events"]
        ixs = [j for j, row0 in enumerate(EU) if row0[0] == measures]
        assert len(records) == len(ixs)
        for e in records:
            (j,) = [ix for ix in ixs if EU[ix - 2][0].lower() == e["term"].lower()]
            affected = [numbers(s) for s in EU[j - 1][1:]]
            events = [numbers(s)[-1] for s in EU[j][1:]]
            related = [numbers(s)[0] for s in EU[j][1:]]
            for h, z in enumerate(e["stats"]):
                k, n, v = affected[h]
                assert (
                    z["numAtRisk"] == n == ns[h]
                    and z["numAffected"] == k
                    and events[h] == z["numEvents"] >= k
                )
                assert abs(k / n * 100 - v) < 0.00501
                if kind == "serious":
                    treatment, fatal = numbers(EU[j + 1][h + 1])
                    assert treatment <= fatal <= events[h] and related[h] <= events[h]
        ae_counts.append(len(records))
    groups = a["eventGroups"]
    assert ints(467) == ints(468) == [v["deathsNumAffected"] for v in groups]
    for typ, j in [("serious", 466), ("other", 864)]:
        assert [v[typ + "NumAffected"] for v in groups] == [
            numbers(x)[0] for x in row(j)
        ]
    deaths = [
        [numbers(w) for w in z[1:]]
        for z in EU
        if z[0] == "deaths causally related to treatment / all"
    ]
    assert len(deaths) == 94 and sum(q[0] for b0 in deaths for q in b0) == 0
    assert [sum(u[1] for u in grp) for grp in zip(*deaths)] == ints(467)
    print(
        "Endpoints",
        npoints,
        "Rates",
        sum(q["inferred_count"] != "" for q in out),
        "Event terms",
        ae_counts,
        "Cohorts",
        len(ns),
    )
    return out


from statistics import NormalDist


def mortality(e):
    out = []
    for t, (N, ae) in enumerate(
        zip([32, 33, 32, 14, 62, 69, 18, 7], [9, 2, 5, 3, 8, 6, 2, 0], strict=True), 1
    ):
        rows = [r for r in e if int(r["endpoint"]) == 8 and int(r["cohort"]) == t]
        assert len(rows) == 3 and all(int(r["N"]) == N for r in rows)
        pts = [int(10 * Q(r["value"])) for r in rows]
        lb, z = bound(N, pts)
        wide, _ = bound(N, pts, 2)
        upper = float(rows[-1]["upper"]) / 100 + 0.0005
        lower = float(rows[-1]["lower"]) / 100 - 0.0005
        width = log(-log(lower)) - log(-log(upper))
        greenwood = ceil((2 * NormalDist().inv_cdf(0.975) / width) ** 2)
        out.append(
            {
                "cohort": t,
                "N": N,
                "registry_all_causes": ae,
                "EU_fatal_AE": ae,
                "wk24": pts[0] / 10,
                "wk32": pts[1] / 10,
                "wk56": pts[2] / 10,
                "minimum": lb,
                "wider_rounding": wide,
                "conditional_CI_min": greenwood,
                "step_minima": "/".join(str(h) for h, _ in z),
                "start_minima": "/".join(str(h) for _, h in z),
            }
        )
    return out


def extend(old, low, high, closed=False):
    for path, a, b in old:

        def walk(prefix, rmax, x, y):
            for r in range(rmax, 1, -1):
                m = x * (r - 1)
                n = y * r
                if 2000 * m < low * n:
                    break
                sub = prefix + (r,)
                if 2000 * m < high * n or (closed and 2000 * m == high * n):
                    yield sub, m, n
                elif r > 2:
                    yield from walk(sub, r - 1, m, n)

        yield from walk((), path[-1][-1] - 1 if path else 32, a, b)


def exhaustive(closed):
    current = [((), 1, 1)]
    sizes = []
    for estimate in [688, 563, 496]:
        current = [
            (old[0] + (add,), a, b)
            for old in current
            for add, a, b in extend([old], estimate * 2 - 1, estimate * 2 + 1, closed)
        ]
        sizes.append(len(current))
    assert sizes == ([8808, 4536, 2] if closed else [8790, 4530, 2])
    assert {p for p, _, _ in current} == {
        (tuple(range(32, 22, -1)), tuple(range(22, 18, -1)), z)
        for z in [(18, 15), (17, 16)]
    }
    assert {Q(a, b) for _, a, b in current} == {Q(119, 240), Q(135, 272)}


from itertools import combinations


def stress():
    total = 0
    for n in range(4, 10):
        for length in range(3, n):
            for risks in combinations(range(n, 1, -1), length):
                v = Q(1)
                pct = []
                for r in risks:
                    v *= Q(r - 1, r)
                    pct.append(floor(1000 * v + Q(1, 2)))
                for i, j in combinations(range(1, length), 2):
                    m, b = bound(n, [pct[i - 1], pct[j - 1], pct[-1]])
                    assert m <= length and all(
                        k <= real
                        for (k, _), real in zip(b, [i, j - i, length - j], strict=True)
                    )
                    total += 1
    print(total, "small risk-path partitions")


def confirm(raw):
    import subprocess

    def pages(key):
        body = subprocess.check_output(
            ["pdftotext", "-layout", str(raw / key), "-"]
        ).decode()
        return [" ".join(t.split()) for t in body.split("\f")]

    sap = pages("NCT02601950SAP_001.pdf")
    assert "Cause of death during and until 30 days after the last dose" in sap[22]
    assert "missing response will be treated as not progression-free" in sap[
        32
    ].replace("non- evaluable", "non-evaluable")
    assert "death due to any cause" in sap[36] and "Kaplan-Meier" in sap[36]
    assert (
        "after 30 days after the last dose" in sap[39]
        and "Progressive Disease" in sap[39]
    )
    art = " ".join(pages("PMC13396634.1.pdf"))
    assert "Deaths, n (%) 23 (72) 28 (85) 22 (69) 12 (86) 10 (56)" in art
    assert "Disease progression 23 (72) 26 (79) 23 (72) 11 (79) 9 (50)" in art
    assert "Death 7 (22) 1 (3) 3 (9) 2 (14) 2 (11)" in art
    eu = lines(raw, "adulteu")
    assert [int(z[1]) for z in eu[74:78]] == [7, 247, 11, 2]
    assert [
        numbers(z[1])[-1] for z in eu if z[0] == "Country: Number of subjects enrolled"
    ] == [7, 14, 6, 32, 4, 21, 13, 20, 150]
    assert {
        eu[j - 3][0]: numbers(z[3])[-1]
        for j, z in enumerate(eu)
        if z[0] == "deaths causally related to treatment / all" and numbers(z[3])[-1]
    } == {"Staphylococcal bacteraemia": 1, "Death": 4}
    verify(raw)
    assert cross(raw) == read_as_numbers()
    for name, k in [("adulten", "NCT02601950"), ("youngen", "NCT02601937")]:
        assert (
            json.loads((raw / name).read_bytes())["resultsSection"]
            == json.loads((raw / k).read_bytes())["resultsSection"]
        )
    young = lines(raw, "youngeu")
    counts = [
        r["deathsNumAffected"]
        for r in json.loads((raw / "youngen").read_bytes())["resultsSection"][
            "adverseEventsModule"
        ]["eventGroups"]
    ]
    assert (
        counts
        == [
            int(v)
            for v in next(x for x in young if x[0] == "number of deaths (all causes)")[
                1:
            ]
        ]
        and sum(counts) == 90
    )
    assert (
        sum(
            int(v)
            for v in next(
                x
                for x in young
                if x[0] == "number of deaths resulting from adverse events"
            )[1:]
        )
        == 0
    )
    terms = [
        [numbers(w) for w in z[1:]]
        for z in young
        if z[0] == "deaths causally related to treatment / all"
    ]
    assert len(terms) == 68 and [sum(j[1] for j in g) for g in zip(*terms)] == [
        1,
        0,
        2,
        0,
        0,
        1,
        0,
        2,
        6,
        2,
        0,
    ]
    for key in ("GB", "DE", "FR", "IT", "BE"):
        t = " ".join(
            html.fromstring((raw / key).read_bytes()).text_content().split()
        ).split("Principal inclusion criteria")[1][:110]
        assert ("16 years" if key == "FR" else "18 years") in t


def read_as_numbers():
    e = read("endpoints.csv")
    for r in e:
        for k in ["endpoint", "cohort", "N", "inferred_count"]:
            if r[k] != "":
                r[k] = int(r[k])
    return e


if __name__ == "__main__":
    e = read_as_numbers()
    assert len(e) == 113 and sum(r["inferred_count"] != "" for r in e) == 41
    assert sum(r["N"] for r in e if r["endpoint"] == 4) == 29
    m = mortality(e)
    assert [{k: str(x) for k, x in r.items()} for r in m] == read("mortality.csv")
    assert [r["minimum"] for r in m] == [20, 9, 16, 9, 8, 9, 4, 3]
    assert [r["wider_rounding"] for r in m] == [19, 9, 16, 9, 8, 8, 4, 3]
    assert [r["conditional_CI_min"] for r in m] == [18, 19, 16, 9, 25, 22, 8, 3]
    assert sum(r["registry_all_causes"] for r in m) == 35
    assert sum(r["minimum"] for r in m) == 78
    assert sum(r["minimum"] > r["registry_all_causes"] for r in m) == 7
    assert sum([7, 14, 6, 32, 4, 21, 13, 20, 150]) == 7 + 247 + 11 + 2 == 267
    assert sum([14, 32, 4, 21]) == 71
    exhaustive(True)
    exhaustive(False)
    stress()
    if len(sys.argv) > 1:
        confirm(Path(sys.argv[1]))
    print(
        "Two possible risk sequences for group 3 give cumulative deaths of 10, 14 and 16."
    )
