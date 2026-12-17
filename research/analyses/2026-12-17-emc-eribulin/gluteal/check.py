"""Recalculate claims from comparison data and optional archived public sources."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open() as stream:
        return list(csv.DictReader(stream))


def interval_checks():
    pairs = comparisons = missing = perfect = 0
    misses = []
    for row in rows("intervals"):
        for endpoint in ["local", "distant"]:
            values = []
            for time in [5, 10]:
                field = endpoint + str(time)
                q = [int(i) for i in row[field].split()]
                if not q:
                    missing += 1
                    continue
                values.append(q[0])
                if len(q) == 1:
                    assert q[0] == 100
                    perfect += 1
                    continue
                point, lo, hi = q
                assert 0 <= lo <= hi <= 100
                pairs += 1
                if not lo <= point <= hi:
                    misses.append((row["subgroup"], field, q))
            if len(values) == 2:
                assert values[0] >= values[1]
                comparisons += 1
    assert (pairs, perfect, missing, comparisons) == (55, 3, 2, 28)
    assert misses == [("≤ 50 (22 pts)", "local10", [50, 76, 93])]
    assert 50 + 0.5 < 76 - 0.5
    print("Interval check", pairs, "pairs with estimates and limits", misses)


def replay():
    checks = rows("checks")
    assert len({i["id"] for i in checks}) == len(checks)
    assert Counter(c["report"] for c in checks) == {
        "10.12659/ajcr.947135": 39,
        "10.1245/s10434-020-08737-7": 8,
    }
    assert all(all(r.values()) for r in checks + rows("coverage"))
    for pm in ("PMID:40831041", "PMID:32572850"):
        assert {r["area"] for r in rows("coverage") if r["record"] == pm} == {
            "text",
            "results",
            "figures",
            "tables",
            "supplements",
            "linked sources",
        }
    rec = {
        r["branch"]: {k: int(v) for k, v in r.items() if k != "branch" and v}
        for r in rows("recur")
    }
    for r in rec.values():
        assert r["relapses"] <= r["cr2"] <= r["surgery"] <= r["patients"]
        assert r["patients"] == r["surgery"] + r.get("untreated_label", 0) + r.get(
            "ct_box", 0
        )
    assert rec["lung"]["patients"] - rec["lung"]["lost_label"] == 14
    assert sum(r["patients"] for r in rec.values()) == 32 < 9 + 26 == 35
    assert 51 + 16 == 44 + 23 == 22 + 28 + 17 == 67
    assert 17 + 38 == 55 and 50 + 10 + 1 + 1 == 62
    assert [round(100 * x / 62) for x in (50, 10, 1, 1)] == [81, 16, 2, 2]
    later = [rec[k] for k in ["lung", "nodes"]]
    total = sum(r["cr2"] for r in later)
    events = sum(r["relapses"] for r in later)
    # Under a common assessment, each shared patient must agree on relapse.
    # Vary the event and non-event intersections independently.
    shared_events = min(r["relapses"] for r in later)
    shared_other = min(r["cr2"] - r["relapses"] for r in later)
    rates = {
        (e, u): (events - e) / (total - e - u)
        for e in range(shared_events + 1)
        for u in range(shared_other + 1)
    }
    assert len(rates) == 8 and rates[0, 0] == 9 / 11
    assert min(rates.values()) == rates[3, 0] == 6 / 8
    assert max(rates.values()) == rates[0, 1] == 9 / 10
    assert (events, total) == (9, 11)
    assert round(100 * events / total, 1) == 81.8 and round(100 * 26 / 67, 1) == 38.8
    assert max(n for n in range(1, 61) if min(n, 25) / n > 0.8) == 31
    assert round(100 * 25 / 60, 1) == 41.7 and 25 / 44 < 0.8
    assert round(100 - 83.8 - 9.1, 1) == 7.1 and 85 / 10 == 8.5
    assert (
        round(100 * 69 / 685, 1) == 10.1
        and round(100 * 7 / 9) == 78
        and 46 + 9 + 2 + 1 == 58
    )
    assert round(100 * 4 / 22) == 18 and 6 + 2 + 2 == 10
    assert Counter(r["route"] for r in rows("discovery")) == {
        "Known PMID": 81,
        "Lead": 10,
        "Search noise": 16,
    }
    assert len({r["openalex"] for r in rows("forward")}) == 39
    assert len(rows("passages")) == 6
    interval_checks()
    print(
        "Gluteal case and Paioli comparison",
        len(checks),
        "checks. Conditional disjoint sum",
        events,
        total,
    )


def source(raw):
    import fitz
    from lxml import etree, html

    def plain(n):
        return " ".join("".join(n.itertext()).split())

    def read(k):
        return json.loads((raw / k).read_text())

    def xml(k):
        return etree.parse(str(raw / k))

    def grid(k):
        return [
            [plain(c) for c in t.xpath("td|th")]
            for t in html.parse(str(raw / k)).xpath("//tr")
        ]

    book = json.loads((HERE / "sources.json").read_text())
    for key, r in book["items"].items():
        if "sha256" in r:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
        else:
            assert r.get("error")
    pdf = fitz.open(str(raw / "lai"), filetype="pdf")
    assert len(pdf) == 8
    assert all("Figure " + str(i) in pdf[i + 1].get_text() for i in range(1, 5))
    case = xml("PMC12376927")
    assert not case.xpath("//table-wrap|//supplementary-material")
    assert len(case.xpath("//fig")) == 4
    refs = case.xpath('//ref//pub-id[@pub-id-type="pmid"]/text()')
    assert len(refs) == len(set(refs)) == 24
    texts = {
        p.findtext(".//PMID"): plain(p.find(".//Abstract"))
        if p.find(".//Abstract") is not None
        else ""
        for p in xml("refs").xpath("//PubmedArticle")
    }
    assert set(refs) == set(texts)
    assert [refs[i - 1] for i in [5, 8, 10, 18, 22, 24]] == [
        "35962783",
        "14708728",
        "38162483",
        "32572850",
        "36825763",
        "36376703",
    ]
    assert "more than 80%" in plain(case.find("body"))
    assert "n = 25" in texts[refs[4]] and "42.7" in texts[refs[4]]
    assert (
        "left thigh" in texts[refs[7]] and "Older age was the only" in texts[refs[21]]
    )
    assert "26 had distant metastasis" in texts[refs[17]]
    assert "17×11" in plain(xml("PMC10756670").find(".//table-wrap"))
    for p in ["PMC7563993", "PMC12504171"]:
        assert any(
            "More than 80%" in plain(a) and "metastatic lesions" in plain(a)
            for a in xml(p).xpath("//body//p")
        )
    assert any(
        x.get("DOI") == "10.1245/s10434-020-08737-7"
        for x in read("gusi")["message"]["reference"]
    )
    assert all(
        read(k)["message"]["total-results"] == 0 for k in ["correction", "pcorrection"]
    )
    assert [
        int(read(k)["esearchresult"]["count"])
        for k in ("search1", "search2", "search3", "large", "notices")
    ] == [2, 1, 22, 37, 0]
    assert {r["openalex"] for r in rows("forward")} == {
        w["id"].split("/")[-1] for w in read("openref")["results"]
    }
    for k in {r["file"] for r in rows("discovery")}:
        assert set(xml(k).xpath("//PubmedArticle/MedlineCitation/PMID/text()")) == {
            r["pmid"] for r in rows("discovery") if r["file"] == k
        }
    assert [
        xml(k).findtext('.//str[@name="location"]')
        for k in ("EWSR1", "TAF15", "FUS", "TCF12", "TFG")
    ] == ["22q12.2", "17q12", "16p11.2", "15q21.3", "3q12.2"]
    assert ["< 50 years", "22 (33%)"] in grid("pitable1")
    src = [r for r in grid("pitable2")[1:] if r[1]]
    assert len(src) == len(rows("intervals"))
    for t, r in zip(src, rows("intervals"), strict=True):
        cells = [
            " ".join(re.findall(r"\d+", re.split("95% ?CI", t[i])[0]))
            for i in (1, 2, 4, 5)
        ]
        assert [t[0], *cells] == list(r.values())
    print(
        "Source hashes and text comparisons verified. Figure readings need visual confirmation."
    )


if __name__ == "__main__":
    replay()
    if len(sys.argv) > 1:
        source(Path(sys.argv[1]))
