"""Bishop et al. 2019. Offline checks with optional validation against source bytes."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from math import comb, erfc, log, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = json.loads((ROOT / "sources.json").read_text())
DOI = "10.1097/coc.0000000000000590"


def rows(name):
    with (ROOT / (name + ".csv")).open(encoding="utf8", newline="") as file:
        return list(csv.DictReader(file))


def attainable(n, p, d):
    """Any ordinary right-censored KM value at d events in whole % ±0.5, ties inclusive."""
    low, high = F(2 * p - 1, 200), F(2 * p + 1, 200)

    def visit(n, d, s):
        if not d:
            return low <= s <= high
        if n < d or s * (n - d) < low * n:
            return False
        # At least d people must be at risk. A tied decline is also a sequence
        # of d one-person declines with consecutive risk-set sizes.
        for r in range(n, d - 1, -1):
            if s * (r - d) < low * r:
                break
            if visit(r - 1, d - 1, s * F(r - 1, r)):
                return True
        return False

    return visit(n, d, F(1))


def tables():
    first = rows("baseline")
    count = {
        r["field"]: int(r["value"])
        for r in first
        if r["value"].isdigit() and r["field"] != "Median"
    }
    assert [r["value"] for r in first if r["field"] in ("Median", "Range")] == [
        "94",
        "8–316",
        "53",
        "20–84",
        "7.5",
        "2–38",
        "50",
        "50–65",
    ]
    assert list(count.values()) == [
        34,
        7,
        7,
        34,
        1,
        10,
        8,
        22,
        9,
        32,
        6,
        35,
        10,
        23,
        8,
        23,
        10,
        3,
    ]
    count.update({">65": 7, "Yes": 33, "No": 8, "Neo or adjuvant": 3, "None": 38})
    failures = []
    groups = []
    for row in rows("strata"):
        if not row["DMFS5"]:
            groups.append([])
            continue
        n = count[row["group"]]
        groups[-1].append(n)
        for col, events in [
            ("DMFS5", range(13)),
            ("DSS10", range(5)),
            ("LC10", range(4)),
        ]:
            # Last DM and death later than 120 months. Three local events by 120.
            if not any(attainable(n, int(row[col]), d) for d in events):
                failures.append((row["group"], col))
    print("Individually unattainable rounded cells", failures)
    assert failures == [("Female", "DMFS5")]
    assert len(groups) == 8 and all(sum(g) == 41 for g in groups)
    assert len(rows("strata")) - len(groups) == 19
    assert [
        (r["group"], r[c])
        for r in rows("strata")
        for c in ("p_D", "p_S", "p_L")
        if r[c] and float(r[c]) <= 0.05
    ] == [("> 5 cm", "0.02"), ("Surgery alone", "0.01"), ("Yes", "0.004")]
    labels = [r["group"] for r in rows("strata") if r["DMFS5"]]
    assert len(labels) == len(set(labels))
    tests = [float(r[c]) for r in rows("strata") for c in ("p_D", "p_S", "p_L") if r[c]]
    assert len(tests) == 24 and all(0 <= p <= 1 for p in tests)
    # Additional event-count constraints for sex, allowing both rounding ties.
    assert (7 * (200 - 155)) // 200 == 1 and (34 * (200 - 159)) // 200 == 6
    assert 1 + 6 < 8
    assert 100 * 5 / 7 < 77.5 and 78.5 < 100 * 4 / 5
    assert all(abs(F(100 * (r - 1), r) - 78) > F(1, 2) for r in range(1, 8))


def recurrence():
    assert (22, 8, 10, 1) == (14 + 2 + 2 + 3 + 1, 1 + 3 + 1 + 3, 2 + 1 + 1 + 2 + 4, 1)
    assert 27 + 14 == 37 + 4 == 8 + 33 == 35 + 6 == 41 and 12 + 2 == 14
    assert 22 + 7 + 3 + 1 == 23 + 10 == 33 and 4 + 1 + 2 + 1 == 8
    assert [
        round(n * 100 / 41)
        for n in [34, 22, 10, 8, 1, 32, 27, 14, 35, 6, 37, 33, 23, 3, 5, 15, 2, 13]
    ] == [83, 54, 24, 20, 2, 78, 66, 34, 85, 15, 90, 80, 56, 7, 12, 37, 5, 32]
    assert [round(n * 100 / 13) for n in (12, 5, 8)] == [92, 38, 62]
    assert 13 - 5 == 1 + 7 and 5 + 13 - 15 == 3
    # A single repeat relapse in four at risk is sufficient for salvage LC.
    assert F(3, 4) == F(75, 100) and round(100 / 3) == 33
    # One possible pair of risk sets for two nodal failures.
    assert round(100 * 32 / 33) == 97 and round(100 * 32 / 33 * 15 / 16) == 91
    # With quartets of surgery-only relapses the second month follows from
    # the arithmetic median at 61, and the third from the overall median.
    assert 2 * 61 - 75 == 47
    assert [13, 47, 75, 143, 176][2] == 75
    assert 100 * 6 / 8 == 75 and 100 * 5 / 8 == 62.5
    # Synthetic local-control example matching marginal rates and log-rank P.
    # The fourth event belongs to the combined group.
    pools = [40, 32, 23, 13, 6]
    shares = [x / y for x, y in zip((8, 7, 6, 3, 2), pools, strict=True)]
    p5 = 100 * 39 / 40 * 31 / 32
    p10 = p5 * 22 / 23
    p = erfc(abs(4 - sum(shares)) / sqrt(2 * sum(f * (1 - f) for f in shares)))
    assert (round(p5), round(p10), round(p, 3)) == (94, 90, 0.004)
    # Reported site imbalance by treatment. Pearson vs two-sided Fisher.
    assert (
        round(erfc(sqrt(41 * (7 * 18 - 15) ** 2 / (22 * 19 * 8 * 33) / 2)), 2) == 0.03
    )
    probs = [comb(22, i) * comb(19, 8 - i) / comb(41, 8) for i in range(9)]
    assert round(sum(x for x in probs if x <= probs[7]), 4) == 0.0497
    # Rounded log-Wald witness, no attempt at reconstructing the Cox model.
    for hr, lower, upper, target in [
        (12.7, 1.4, 115.3, 0.02),
        (3.94, 3.94**2 / 14.7, 14.7, 0.04),
    ]:
        assert (
            round(erfc(abs(log(hr) * 3.92 / log(upper / lower)) / sqrt(2)), 2) == target
        )
    assert round(lower, 1) == 1.1 and round(hr, 1) == 3.9
    # Figure 1C/D. At ~15 months curves above 96% and 90%, respectively.
    # In unweighted KM S <= 1-d/n even with arbitrary right censoring.
    assert (41 * 4) // 100 == 1 and (41 * 10) // 100 == 4
    assert 1 + 4 + 2 < 15 // 2 + 1
    # Time from relapse to death cannot exceed time from treatment to death.
    median = 57
    assert 241 > 122 - 3 and median < min(60, 120) and min(74.5, 50.5) > 50


def norm(e):
    return " ".join("".join(e.itertext()).split())


def source(raw):
    def xml(k):
        return ET.parse(raw / k)

    def obj(k):
        return json.loads((raw / k).read_bytes())

    for key, item in SOURCE["items"].items():
        assert item["url"].startswith("https://") and item["checked"]
        if "sha256" in item:
            b = (raw / key).read_bytes()
            assert (
                len(b) == int(item["bytes"])
                and hashlib.sha256(b).hexdigest() == item["sha256"]
            )
        else:
            assert item["error"]
    main = xml("main")
    assert len(main.findall(".//fig")) == len(main.findall(".//table")) == 2
    assert not main.findall(".//supplementary-material")
    assert {
        e.text.rsplit(".", 1)[1] for e in xml("list").iter() if e.tag.endswith("Key")
    } == {"json", "txt", "xml"}
    core = obj("notice_europe")["resultList"]["result"][0]
    assert core["hasSuppl"] == "N" and core["pmid"] == "31436747"
    assert set(obj("notices_title")["esearchresult"]["idlist"]) == {
        "31436747",
        "29390404",
    }
    assert "cerebellum" in norm(xml("other_notice").find(".//ArticleTitle"))
    assert obj("ctref")["totalCount"] == 0
    reg = obj("registry")
    assert reg["totalCount"] == len(reg["studies"]) == 5
    assert all(
        x["protocolSection"]["designModule"]["studyType"] == "INTERVENTIONAL"
        for x in reg["studies"]
    )
    for f, t in zip(("baseline", "strata"), main.iter("table"), strict=True):
        assert [[norm(x) for x in r] for r in t.findall(".//tr")[1:]] == [
            list(row.values()) for row in rows(f)
        ]
    text = norm(main.find("body"))
    for snippet in (
        "latest date of either surgery",
        "time to any failure was 15 months",
        "median DSS from the time of relapse was 57 months",
        "25–241 months",
        "after relapse of 75% and 51%",
        "65–122 months",
        "61 months vs. 143 months",
        "shoulder n=1",
        "buttocks n=4",
        "Two patients (5%) developed nodal relapse",
        "lung (n=12, 92%)",
        "distant tumor relapse",
        "P=0.002",
        "P=0.52",
    ):
        assert snippet in text, snippet
    for doc in [main, xml("pm")]:
        abstract = norm(
            doc.find(".//abstract") if doc == main else doc.find(".//Abstract")
        )
        for s in (
            "1990 to 2016",
            "n=33",
            "90%, 69%, 85%, and 66%",
            "75 months",
            "63% vs. 100%",
            "28 months",
            "P=0.004",
            "P=0.02",
            "P=0.04",
        ):
            assert s in abstract, s
    assert obj("cr")["message"]["DOI"].lower() == DOI
    assert (
        obj("updates")["message"]["total-results"] == 0
        and not obj("cr")["message"]["relation"]
    )
    assert not xml("pm").findall(".//CommentsCorrections")
    refs = xml("refs").findall("PubmedArticle")
    assert len(refs) == 18
    for ref, cite in zip(refs, main.iter("ref"), strict=True):
        assert norm(ref.find("./MedlineCitation/PMID")) == norm(
            cite.find('.//pub-id[@pub-id-type="pmid"]')
        )
    for row, cite in zip(rows("references"), main.iter("ref"), strict=True):
        assert row["doi"] == norm(cite.find('.//pub-id[@pub-id-type="doi"]')).lower()
        assert row["pmid"] == norm(cite.find('.//pub-id[@pub-id-type="pmid"]'))
    for n, s in [
        (4, "Lung metastases developed in all patients but one"),
        (10, "40 (48%) of 83"),
        (10, "35 (46%) of 76"),
        (15, "six of 13"),
        (17, "156 assessable"),
        (18, "Ten of the eleven"),
    ]:
        assert s in norm(refs[n - 1])
    all_oa = obj("oa2")["results"]
    assert len(all_oa) == obj("oa2")["meta"]["count"] == 22
    assert {x["doi"].split("org/")[-1] for x in all_oa} == {
        x["doi"] for x in rows("passages")
    }
    assert set(obj("cite")["linksets"][0]["linksetdbs"][0]["links"]) <= {
        x["pmid"] for x in rows("passages")
    }
    assert len(obj("oc")) == 17
    assert all(
        any("doi:" + r["doi"] in e["citing"].split() for r in rows("passages"))
        for e in obj("oc")
    )
    assert "31 underwent resection and RT" in (raw / "bmj").read_text()
    assert "median time from initial diagnosis to M1 was 28 months" in norm(
        xml("PMC12504171").getroot()
    )
    for s in ("37% of patients (n = 27)", "31% at 10 years"):
        assert s in norm(xml("PMC2779719").getroot())
    assert len(obj("cite")["linksets"][0]["linksetdbs"][0]["links"]) == 10
    for r in rows("passages"):
        if r["file"].startswith("PMC"):
            doc = xml(r["file"])
            ref = next(e for e in doc.iter("ref") if "bishop" in norm(e).lower())
            assert any(x.get("rid") == ref.get("id") for x in doc.iter("xref"))
    # Validate selected points on smooth segments of both raster plots.
    from PIL import Image

    for k, size, points in [
        (
            "img1",
            (1050, 915),
            [
                (280, 50),
                (497, 130),
                (817, 9),
                (1027, 63),
                (200, 487),
                (290, 499),
                (485, 513),
                (680, 503),
                (710, 522),
                (720, 532),
                (730, 541),
                (750, 551),
                (780, 562),
                (812, 575),
                (1010, 588),
            ],
        ),
        ("img2", (600, 540), [(175, 65), (320, 120), (410, 175), (535, 10)]),
    ]:
        img = Image.open(raw / k).convert("L")
        assert img.size == size
        for x, y in points:
            assert min(img.getpixel((x, y + i)) for i in [-1, 0, 1]) < 105
    # X axes are labelled every two years, with 15 months well before 2.
    assert (840 - 503) / (840 - 477) > 0.90 and (840 - 487) / (840 - 478) > 0.96


if __name__ == "__main__":
    checks = rows("checks")
    assert [r["id"] for r in checks] == [f"BISHLC-{i:02}" for i in range(1, 30)]
    assert all(r["report"] == DOI and all(r.values()) for r in checks)
    assert {r["status"] for r in checks} == {
        "conditional",
        "conflict_as_printed",
        "compatible",
        "unresolved",
    }
    cov = rows("coverage")
    assert {r["area"] for r in cov} == {
        "text",
        "linked sources",
        "results",
        "figures",
        "tables",
        "supplements",
    }
    assert len(cov) == 20 and all(r["record"] == "PMID:31436747" for r in cov)
    assert len(rows("references")) == 18 and len(rows("passages")) == 22
    for r in rows("references") + rows("passages"):
        assert r["file"] in SOURCE["items"]
        assert r["doi"] in SOURCE["identifiers"] and (
            not r["pmid"] or r["pmid"] in SOURCE["identifiers"]
        )
    tables()
    recurrence()
    if len(sys.argv) > 1:
        source(Path(sys.argv[1]))
    print("Bishop checks passed.")
