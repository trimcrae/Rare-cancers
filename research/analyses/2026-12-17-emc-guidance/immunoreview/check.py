"""EMC source and arithmetic checks. Dates approximate, order derived from Figure 1."""

import csv
import hashlib
import itertools
import json
import math
import statistics
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split())


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key

    def tables(k):
        return list(E.parse(raw / k).iter("table-wrap"))

    old = json.loads((raw / "queryIMM").read_text())["message"]["items"][1]
    assert old["DOI"].lower().endswith("2020.38.15_suppl.11522")
    assert all(
        x in old["abstract"]
        for x in ("local evaluation was 32%", "14.2 months", "1 CR", "22 SD")
    )
    new = norm(E.parse(raw / "PMC11694334").find(".//body"))
    assert all(
        x in new
        for x in (
            "42% (95% CI, 27–58)",
            "11.9 months",
            "19 stable disease",
            "Neutropenia15 (37.5)9 (22.5)6 (15.0)",
        )
    )
    assert "1 CR" in norm(E.parse(raw / "PMC12416487").find(".//body"))
    for n in ("NCT03277924", "NCT04458922"):
        x = json.loads((raw / n).read_text())["protocolSection"]
        q = x["eligibilityModule"]["eligibilityCriteria"].lower()
        assert "clear cell sarcoma" in q and "clear cell chondrosarcoma" not in q
    assert "CC-CS, clear cell CS" in norm(tables("PMC10515522")[0])
    assert "Ivosidenib–4" in norm(tables("PMC10515522")[1])
    assert "Extrasceletal chondrosarcomaNIVO (2)3PDNone" in norm(
        tables("PMC10931151")[3]
    )
    assert "Extraskeletal myxoid chondrosarcoma" in norm(tables("PMC9853527")[0])
    assert "Extraskeletal myxoid chondrosarcoma1" in norm(tables("PMC7489365")[0])
    assert (
        norm(tables("PMC6126546")[0])
        .lower()
        .count("extraskeletal myxoid chondrosarcoma")
        == 2
    )
    for k in ("pedscorr", "corrPMC10515522", "corrPMC12416487", "corrPMC9853527"):
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
    for k in ("pedspdf", "DataSheet_1.pdf", "jitc-2020-001458supp001.pdf"):
        assert (raw / k).read_bytes()[:4] == b"%PDF"
    print("Source checks passed")


# Marjanska Table I and Fig 1 A-D. Ordered risk sets. No patient dates inferred.
ages = sorted([17.8, 8.4, 3.1, 8.8, 15.5, 14.5, 5.3, 17.9, 15.9, 17.9])
assert statistics.median(ages) == 15.0
assert statistics.median([14, 4, 4, 2, 4, 2]) == 4
assert round(statistics.mean([18.7, 6.76, 21.96, 22.7]), 2) == 17.53
risk = [10, 9, 8, 7, 5, 4]


def km(rs):
    p = math.prod((n - 1) / n for n in rs)
    return p, p * math.sqrt(sum(1 / (n * (n - 1)) for n in rs)) if p else 0


def compare(groups):
    a, b = groups
    z = v = 0
    for n, g, x in zip(risk, a, b, strict=True):
        z += x - g / n
        v += g * (n - g) / n**2
    return (
        km([g for g, x in zip(a, b) if x]),
        km([n - g for n, g, x in zip(risk, a, b) if not x]),
        math.erfc(abs(z) / math.sqrt(2 * v)),
    )


poor = ([4, 3, 2, 1, 1, 0], [1, 1, 1, 0, 1, 0])
prior = ([6, 5, 4, 3, 2, 1], [1, 1, 1, 1, 1, 0])
other = ([5, 4, 3, 2, 2, 1], [1, 1, 1, 0, 1, 0])
assert math.isclose(km(risk)[0], 0.36)
print("Overall KM, Greenwood SE", km(risk))
for x in (poor, prior, other):
    print(compare(x))
# Cox score for poor ECOG, adjusted for prior treatments, no ties.
# Every poor ECOG row had a prior line. Prior without poor and no prior
# constitute the two other exposure patterns.
h, k = 1, 1
for _ in range(16):
    u, v = 4.0, 5.0
    a = b = c = 0.0
    for n, g, j in zip(risk, poor[0], prior[0]):
        s = g * h * k + (j - g) * k + n - j
        x = g * h * k / s
        y = (g * h * k + (j - g) * k) / s
        u -= x
        v -= y
        a += x * (1 - x)
        c += y * (1 - y)
        b += x * (1 - y)
    det = a * c - b * b
    h *= math.exp((c * u - b * v) / det)
    k *= math.exp((a * v - b * u) / det)
se = math.sqrt(c / det)
print(
    "ECOG HR, Wald bounds, p",
    h,
    h * math.exp(-1.96 * se),
    h * math.exp(1.96 * se),
    math.erfc(math.log(h) / (se * math.sqrt(2))),
)
assert abs(u) + abs(v) < 1e-10
# Approximation only. Event times read against axis grid.
pts = [0, 1, 2, 2.5, 3, 7, 10, 22.7]
areas = [
    (t2 - t1) * km(risk[:i])[0] for i, (t1, t2) in enumerate(itertools.pairwise(pts))
]
err = math.sqrt(sum(sum(areas[j + 1 :]) ** 2 / n / (n - 1) for j, n in enumerate(risk)))
print("Approximate KM restricted mean, SE", sum(areas), err)
assert abs(sum(areas) - 11.1) < 0.2
assert (
    round(6 / 46 * 100) == 13 and round(2 / 38 * 100) == 5 and round(2 / 40 * 100) == 5
)
assert 28 / 35 == 0.8 and round(100 * 28 / 37, 1) == 75.7
assert 1 + 2 + 2 + 2 == 7 and round(100 * 14 / 46, 1) == 30.4
if __name__ == "__main__" and len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
# Unadjusted hazard estimate for binary ECOG from the same risk sets.
w = 1.0
for _ in range(15):
    prob = [g * w / (g * w + n - g) for g, n in zip(poor[0], risk)]
    inf = sum(x * (1 - x) for x in prob)
    w *= math.exp((4 - sum(prob)) / inf)
print(
    "ECOG unadjusted HR",
    w,
    w * math.exp(-1.96 / math.sqrt(inf)),
    w * math.exp(1.96 / math.sqrt(inf)),
    math.erfc(math.log(w) * math.sqrt(inf / 2)),
)


# Ordered exposure patterns (poor ECOG, number of prior lines). Enumerate
# every placement of the only poor-status patient with 3 prior lines among
# the four corresponding events, without assigning a time to that person.
def ordinal(pos):
    lines = [1, 1, 1, 2, 1, 0, 0, 0, 0, 2]
    lines[pos] = 3
    cov = list(zip(poor[1] + [0] * 4, lines))
    # Seven at risk at fourth event. Remove the first zero-line censor
    # between the fourth and fifth events, consistent with Fig 1C.
    h = k = 1.0
    for _ in range(20):
        u = v = a = b = c = 0.0
        for i, n in enumerate(risk):
            live = [r for r in range(i, 10) if i < 4 or r != 6]
            assert len(live) == n
            weights = [(x, y, h**x * k**y) for j in live for x, y in [cov[j]]]
            s = sum(z for _, _, z in weights)
            x = sum(r * z for r, t, z in weights) / s
            y = sum(t * z for r, t, z in weights) / s
            u += cov[i][0] - x
            v += cov[i][1] - y
            a += x * (1 - x)
            c += sum(t * t * z for r, t, z in weights) / s - y * y
            b += sum(r * t * z for r, t, z in weights) / s - x * y
        det = a * c - b * b
        h *= math.exp((c * u - b * v) / det)
        k *= math.exp((a * v - b * u) / det)
    assert abs(u) + abs(v) < 1e-8
    return h, math.erfc(abs(math.log(h)) * math.sqrt(det / (2 * c)))


out = [ordinal(i) for i in [0, 1, 2, 4]]
print("Ordinal prior sensitivity", out)
assert round(h, 2) == 7.31 and round(w, 1) == 12.6
assert [round(compare(g)[2], 3) for g in (poor, prior, other)] == [0.006, 0.056, 0.135]
assert math.isclose(19 / 29 * 100, 65.51724, abs_tol=0.0001)
assert round(6 / 29 * 100) == 21 and round(29 / 37 * 100) == 78
assert 10 + 10 + 8 + 10 + 10 == 48 and round(4 / 49 * 100, 1) == 8.2
assert min(t for t, _ in out) > 10 and max(t for t, _ in out) > 34
checks = read("checks.csv")
cover = read("coverage.csv")
edges = read("passages.csv")
assert len(checks) == 55 and len(cover) == 30 and len(edges) == 33
assert len({x["id"] for x in checks}) == len(checks)
assert all(all(x.values()) for x in checks + cover)
assert {x["status"] for x in checks} == {
    "conflict_as_printed",
    "compatible",
    "conditional",
    "unresolved",
}
assert {x["report"].upper() for x in checks} == {x["record"] for x in cover}
for n in ["33288608", "37745839", "40927310"]:
    assert {x["area"] for x in cover if x["record"] == "PMID:" + n} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for n, k in [
        ("33288608", "D"),
        ("37745839", "PMC10515522"),
        ("40927310", "PMC12416487"),
        ("36686827", "PMC9853527"),
    ]:
        assert [x["citing"] for x in edges if x["cited"] == "PMID:" + n] == [
            "PMID:" + i.text for i in E.parse(raw / ("cited" + k)).findall(".//Link/Id")
        ]
    for x in edges:
        if x["ref"]:
            ref = list(E.parse(raw / x["text_key"]).iter("ref"))[int(x["ref"]) - 1]
            ident = x["cited"].split(":")[1]
            doi = json.loads((here / "sources.json").read_text())["identifiers"][ident][
                "doi"
            ]
            assert (
                ident in norm(ref)
                or doi in norm(ref).lower()
                or any(
                    y in norm(ref).lower()
                    for y in [
                        "nivolumab for the treatment of advanced",
                        "role of immunotherapy in chondrosarcoma",
                        "immunotherapy and targeted therapies in",
                        "exploring the landscape of immunotherapy",
                    ]
                )
            )
print(
    "55 observations, 30 coverage entries and 33 citation edges. Human verification pending."
)
