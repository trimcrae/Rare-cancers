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


from fractions import Fraction as F
from itertools import product
from math import log
from statistics import NormalDist


def interval(d, n, lower, upper):
    # Tolerate both conventional rounding at two decimals and use of 1.96
    # instead of the 97.5th quantile. Widen the endpoints away from each other.
    z = NormalDist().inv_cdf(0.975)
    width = log((upper + 0.005) / (lower - 0.005))
    floor = (2 * z / width) ** 2
    keep = [
        e
        for e in range(max(0, d - (134 - n)), min(n, d) + 1)
        if e * (1 - e / d) >= floor - 1e-9
    ]
    return floor, keep


def allocations(rt, no, w=F(30, 134)):
    for a, b in product(range(11), range(21)):
        if 0 <= rt - a <= 14 and 0 <= no - b <= 90:
            y = w * F(a, 10) + (1 - w) * F(rt - a, 14)
            x = w * F(b, 20) + (1 - w) * F(no - b, 90)
            yield a, b, y - x


def run():
    rows = read("models.csv")
    limits = {}
    assert len(rows) == 9
    for r in rows:
        k = int(r["table"])
        d = {2: 16, 3: 39, 4: 9}[k]
        n = int(r["n"])
        v, keep = interval(d, n, float(r["lower"]), float(r["upper"]))
        assert v > 0 and keep and f"{v:.6f}" == r["minimum_information"]
        assert keep == list(range(int(r["min_events"]), int(r["max_events"]) + 1))
        limits[k, n] = keep
    assert set(limits) == set(product((2, 3, 4), (30, 24, 6)))
    assert 2 in limits[2, 24] and 1 in limits[3, 6] and 1 in limits[4, 6]
    assert limits[2, 30] == list(range(6, 11)) and limits[4, 30] == limits[4, 24] == [
        4,
        5,
    ]
    a = list(allocations(2, 14))
    assert len(a) == 45
    # rederive from cell frequencies weighted back to the reference denominators
    assert all(
        z
        == (F(3 * x) - F(30 * y, 20) + F(104 * (2 - x), 14) - F(104 * (14 - y), 90))
        / 134
        for x, y, z in a
    )
    assert max(z for x, y, z in a) < 0
    assert max(z for x, y, z in allocations(3, 14)) > 0
    # One more recurrence outside the irradiated group cannot reverse the sign
    assert max(z for x, y, z in allocations(2, 15)) < 0
    out = {}
    for name, w in [
        ("pooled", F(30, 134)),
        ("no_RT", F(20, 110)),
        ("RT", F(10, 24)),
        ("half", F(1, 2)),
    ]:
        space = [z for x, y, z in allocations(2, 14, w)]
        out[name] = space
        assert (max(space) < 0) == (name != "half")
    out["one_extra_RT"] = [z for x, y, z in allocations(3, 14)]
    out["recurrence_conditional"] = [z for x, y, z in a if x + y in limits[2, 30]]
    out["deaths_conditional"] = [
        z
        for r in limits[4, 24]
        for x, y, z in allocations(r, 9 - r)
        if x + y in limits[4, 30]
    ]
    assert min(out["deaths_conditional"]) > 0

    def pct(q):
        return f"{100 * float(q):.4f}"

    scenarios = read("bounds.csv")
    assert [r["scenario"] for r in scenarios] == list(out)
    for r, vec in zip(scenarios, out.values(), strict=True):
        assert [str(len(vec)), pct(min(vec)), pct(max(vec))] == [
            r["splits"],
            r["low_pp"],
            r["high_pp"],
        ]
    cases = read("splits.csv")
    assert len(cases) == len(a)
    for r, (x, y, z) in zip(cases, a, strict=True):
        assert list(r.values()) == [str(x), str(y), pct(z), str(x + y in limits[2, 30])]
    assert len(read("checks.csv")) == 6
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        verify(raw)
        doc = E.parse(raw / "japan")
        full = norm(doc.find(".//body"))
        for key in (
            "10 (41.7%)",
            "20 (18.2%)",
            "two (8.3%)",
            "14 (12.7%)",
            "16 patients (11.9%)",
            "39 patients (29.1%)",
            "Nine patients (6.7%)",
            "one (16.7%)",
            "38 (29.7%)",
            "eight (6.3%)",
            "Cox proportional hazards regression",
        ):
            assert key in full, key
        for r in rows:
            table = doc.findall(".//table-wrap")[int(r["table"]) - 1]
            tr = [[norm(c) for c in t] for t in table.findall(".//tr")]
            k = next(i for i, cells in enumerate(tr) if cells[0] == r["variable"])
            cells = tr[k + (0 if r["n"] == "30" else 2)]
            assert cells[1:3] == [
                r["n"],
                r["estimate"] + " (" + r["lower"] + "–" + r["upper"] + ")",
            ], cells
            assert cells[3].strip("*") == r["p"]
    print(
        "45 hypothetical allocations, seven scenarios and nine univariate precision tests verified"
    )


if __name__ == "__main__":
    run()
