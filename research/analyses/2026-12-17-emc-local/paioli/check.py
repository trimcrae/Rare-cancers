"""Recheck the Italian reports. Supply a keyed source directory for source tests."""

import csv
import hashlib
import itertools
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).resolve().parent
MEETING = "10.1200/jco.2014.32.15_suppl.10589"
STUDY = "10.1245/s10434-020-08737-7"
UPDATE = "10.1200/jco.2016.34.15_suppl.11059"


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check_tables():
    checks = rows("checks")
    assert [d["id"] for d in checks] == [f"paioli-{k:02d}" for k in range(1, 33)]
    assert all(None not in r and all(r.values()) for r in checks)
    assert {r["report"] for r in checks} == {MEETING, STUDY, UPDATE}
    assert [d["root"] for d in checks if d["status"] == "conflict_as_printed"] == [
        "paioli-os"
    ]
    cov = rows("coverage")
    assert all(None not in r and all(r.values()) for r in cov)
    for target in (MEETING, "PMID:32572850", UPDATE):
        assert {r["area"] for r in cov if r["record"] == target} == {
            "text",
            "figures",
            "supplements",
            "tables",
            "linked sources",
            "results",
        }
    assert len(rows("passages")) == 5
    assert 22 + 47 == 49 + 20 == 56 + 13 == 69
    assert [round(100 * x / 69) for x in [49, 20, 56, 13, 35]] == [71, 29, 81, 19, 51]
    assert 12 + 26 - 3 == 35 and 20 + 6 == 26
    median_months = 47
    assert median_months < 5 * 12 and min(88, 82) - 0.5 > 50
    assert (2014 - 1994) * 12 + 5 < 284
    assert round(300 / 13, 1) == 23.1
    assert 5 + 28 + 34 == 40 + 14 + 13 == 54 + 13 == 67
    bound = min(22, 13) + min(47, 54)
    assert (bound, 69 - bound, 67 - bound) == (60, 9, 7)
    # Caution: sensitivity analysis only. Same follow-up classification assumed across shared members.
    relapse = [
        (9 - y) / (11 - y - n)
        for y in range(min(3, 6) + 1)
        for n in range(min(4 - 3, 7 - 6) + 1)
    ]
    assert (min(relapse), max(relapse)) == (0.75, 0.90)
    assert (
        6 + 3 + 2 == 6 + 5 == 11 and 3 + 2 + 1 == 6 and 4 + 2 == 6 and 6 + 2 + 2 == 10
    )
    assert round(600 / 11, 1) == 54.5


def check_plots():
    risk = defaultdict(list)
    unusual = []
    for row in rows("risk"):
        p = row["panel"]
        n, t, r, e, c = (
            int(row[k]) for k in ("baseline", "month", "at_risk", "events", "censored")
        )
        assert t == (50 if p == "A" else 20) * (len(risk[p]) + 1)
        old_r, old_e, old_c = risk[p][-1] if risk[p] else (n, 0, 0)
        assert old_r >= r and old_e <= e and old_c <= c
        risk[p].append((r, e, c))
        if r + e + c != n:
            unusual.append((p, t, r, e, c, n))
    assert sum(map(len, risk.values())) == 50 and unusual == [("D", 100, 6, 26, 36, 67)]
    assert 67 - 6 - 26 == 35 and 6 + 26 + 36 - 1 == 67
    assert [risk[k][-1][1] for k in "ABCD"] == [8, 38, 9, 26]
    assert all(x[0] == 0 for x in [r[-1] for r in risk.values()])
    assert all(
        b[0] == c[0] == d[0]
        for b, c, d in zip(risk["B"], risk["C"], risk["D"], strict=True)
    )
    assert [
        b[1] - c[1] - d[1]
        for b, c, d in zip(risk["B"], risk["C"], risk["D"], strict=True)
    ] == [0, 1, 2, 2, 3, 3, 3]
    for panel, whole, rest in [("E", "B", 4), ("F", "D", 0)]:
        u, v = risk[panel + "-EWS"], risk[panel + "-TAF15"]
        assert v[2][0] == 1
        remaining = [
            a[1] - b[1] - c[1]
            for a, b, c in zip(risk[whole], u, v + [v[-1]] * 3, strict=True)
        ]
        assert remaining == sorted(remaining) and remaining[-1] == rest
    for early, late in [
        ((94, 86, 100), (84, 69, 98)),
        ((51, 38, 65), (20, 7, 33)),
        ((86, 75, 97), (71, 48, 93)),
        ((64, 49, 77), (35, 17, 52)),
    ]:
        assert early[0] >= late[0]
        assert all(lo <= x <= hi for x, lo, hi in (early, late))


def greenwood(ns, z):
    s = 100 * math.prod((k - 1) / k for k in ns)
    se = s * math.sqrt(sum(1 / (k * (k - 1)) for k in ns))
    return s, s - z * se, s + z * se


def check_intervals():
    # Same extraction as the preceding audit. The raw mode also checks publisher cells.
    data = rows("limits")
    triples = [
        tuple(map(int, v.split()))
        for r in data
        for k, v in r.items()
        if k != "subgroup" and len(v.split()) == 3
    ]
    assert (
        len(triples) == 55
        and sum(hi < 100 and abs(2 * x - lo - hi) > 2 for x, lo, hi in triples) == 9
    )
    assert triples[:2] == [(75, 54, 97), (50, 76, 93)]
    assert triples[0][0] < triples[1][1]
    # Event risk counts are distinct after sequentially expanding tied events.
    # Six by year five would give at most 16/22. At most two more
    # local events occur between years five and ten in the full panel.
    assert 100 * 16 / 22 < 74.5
    for z in [1.96, NormalDist().inv_cdf(0.975)]:
        earlier = []
        solutions = []
        for d in range(1, 6):
            for risks in itertools.combinations(range(2, 23), d):
                est = greenwood(risks, z)
                if not all(
                    abs(x - y) <= 0.5 for x, y in zip(est, triples[0], strict=True)
                ):
                    continue
                earlier.append(risks)
                for late_d in [1, 2]:
                    for later in itertools.combinations(range(2, min(risks)), late_d):
                        value, lo, hi = greenwood(risks + later, z)
                        if abs(value - 50) <= 0.5 and abs(hi - 93) <= 0.5:
                            solutions.append((risks, later, lo))
        assert len(earlier) == len(solutions) == 30
        assert {len(x) for x in earlier} == {4} and {s[1] for s in solutions} == {(3,)}
        low = [s[2] for s in solutions]
        assert round(min(low), 2) == 7.48 and round(max(low), 2) == 7.69
        assert any(round(x, 1) == 7.6 for x in low)
        print(
            f"Plain Greenwood z={z:.6f}, {len(low)} subgroup sequences, lower ends {min(low):.5f} to {max(low):.5f}%"
        )


def decoded(article, n):
    words = sorted(
        (pos, w)
        for w, positions in article["abstract_inverted_index"].items()
        for pos in positions
    )
    assert [i for i, _ in words] == list(range(n))
    return " ".join(w for _, w in words)


def source_checks(raw):
    from lxml import etree, html

    def load(k):
        return json.loads((raw / k).read_bytes())

    def clean(s):
        return " ".join(s.split())

    def table(k):
        return [
            [clean(td.text_content()) for td in tr.xpath("td|th")]
            for tr in html.fromstring((raw / k).read_text()).xpath("//tr")
        ]

    def text(k):
        return clean(html.fromstring((raw / k).read_text()).text_content())

    manifest = json.loads((HERE / "sources.json").read_text())
    for key, info in manifest["items"].items():
        if "sha256" in info:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == info["sha256"]
            ), key
        else:
            assert "error" in info
    for k in ("abno", "reno", "pcorrection", "sunno"):
        assert load(k)["message"]["total-results"] == 0
    assert (
        load("notice2")["esearchresult"]["count"] == "0"
        and "errorlist" not in load("notice2")["esearchresult"]
    )
    assert (
        load("abref")["message"]["DOI"] == MEETING
        and load("sunref")["message"]["DOI"] == UPDATE
    )
    assert load("abref")["message"]["published"]["date-parts"] == [[2014, 5, 20]]
    assert STUDY in {i.get("DOI") for i in load("reflectref")["message"]["reference"]}
    assert "preview of subscription content" in text("reflect")
    assert load("abo")["doi"].endswith(MEETING) and load("addas")["doi"].endswith(
        UPDATE
    )
    a = decoded(load("abo"), 331)
    assert a == decoded(
        next(x for x in load("oa1")["results"] if x["doi"].endswith(MEETING)), 331
    )
    for s in [
        "1994-2012",
        "69 pts",
        "22 female; 47 male",
        "Median overall survival (OS) was 47 months (range 1-284).OS at 5- and 10-year was 88% and 82%",
        "12 local recurrence (3 with lung metastasis)",
        "20 lung and 6 locoregional lymphnodes",
        "51% and 26%",
        "75%, 47% and 39%",
        "60 months",
        "25 months",
        "13 pts received systemic treatment for metastatic disease with 3 PR",
    ]:
        assert s in a, s
    b = decoded(load("addas"), 379)
    for s in [
        "10 EMC pts",
        "July 2007",
        "4 responsive and 2 non-responsive",
        "Eleven pts",
        "toxicity: 3; PD: 3",
        "6 PR, 3 SD, 2 PD",
        "4 and 2 cases",
        "4 pts and response was restored",
        "32 mos, median PFS is 34 mos",
        "median OS is not reached",
    ]:
        assert s in b, s
    assert "July 2011" in (raw / "sunmed").read_text()
    for k in ("paioli", "booai", "floai"):
        t = (
            text(k)
            if k == "paioli"
            else clean(" ".join(etree.parse(str(raw / k)).getroot().itertext()))
        )
        for s in [
            "1989 to 2016",
            "54 (80%) male",
            "94% (86–100 95%CI)",
            "84% (69–98 95%CI)",
            "51% (38–65 95%CI)",
            "20% (7–33 95%CI)",
            "5 with concomitant LR",
        ]:
            assert s in t, (k, s)
    tab1 = dict(table("pitable1"))
    assert [tab1[k] for k in ("Careggi", "INT", "IOR")] == ["5", "28", "34"]
    pp = []
    tr = []
    for r in table("pitable2")[1:]:
        if not r[1]:
            continue
        tr.append(
            [r[0]]
            + [" ".join(re.findall(r"\d+", r[i].split("95%")[0])) for i in (1, 2, 4, 5)]
        )
        if r[3]:
            pp.append((r[3], r[6]))
    assert tr == [list(d.values()) for d in rows("limits")]
    assert pp == [
        ("nv", "0.07"),
        ("0.9", "0.9"),
        ("0.6", "0.3"),
        ("0.17", "0.1"),
        ("0.7", "0.3"),
        ("0.5", "0.004"),
        ("0.6", "0.09"),
    ]
    for k in ("paioli1", "paioli2", "paioli3"):
        assert (raw / k).read_bytes().startswith(b"\x89PNG")
    assert "Kaplan–Meier" in text(
        "pfigure"
    ) and "second complete surgical remission" in text("paiolicap3")
    assert {x["ids"]["pmid"].split("/")[-1] for x in load("abciting")["results"]} == {
        "27249769",
        "25993236",
    }
    assert load("cross1")["message"]["reference"][51]["DOI"] == MEETING
    refs = load("cross0")["message"]["reference"]
    assert (
        len(refs) == 52
        and "paioli" not in str(refs).lower()
        and MEETING not in str(refs).lower()
    )
    assert len(load("abciteoa")["referenced_works"]) == 53
    assert "10.1200/EDBK_157450" in (raw / "pmciting").read_text()
    assert not etree.parse(str(raw / "pmcheck")).xpath("//PubmedArticle")
    assert load("oa2")["meta"]["count"] == len(load("oa2")["results"]) == 192
    p = etree.parse(str(raw / "PMC5455204"))
    assert "11059" in "".join(p.xpath('//ref[@id="CR57"]//text()'))
    assert "sunitinib" in "".join(
        p.xpath('//p[.//xref[@rid="CR56"] and .//xref[@rid="CR60"]]//text()')
    )
    p = etree.parse(str(raw / "PMC12504171"))
    assert "08774-2" in "".join(p.xpath('//ref[@id="CR87"]//text()'))
    assert "10-year local control" in "".join(
        p.xpath('//p[.//xref[@rid="CR87"]]//text()')
    )


if __name__ == "__main__":
    check_tables()
    check_plots()
    check_intervals()
    if len(sys.argv) > 1:
        source_checks(Path(sys.argv[1]))
    print(
        "Italian audit passed",
        "with source receipts" if len(sys.argv) > 1 else "offline",
    )
