"""Check the MRI categories, sensitivity analyses and source receipts offline."""

import csv
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent


def rows(name):
    with (base / name).open(encoding="utf-8", newline="") as inp:
        return list(csv.DictReader(inp))


def compare(a, b, c, d):
    """Fisher exact, probability ordering for two tails, and uncorrected Pearson."""
    n = a + b + c + d
    m = a + c
    probs = [math.comb(a + b, i) * math.comb(c + d, m - i) for i in range(m + 1)]
    chi = n * (a * d - b * c) ** 2 / ((a + b) * (c + d) * m * (n - m))
    total = math.comb(n, m)
    assert sum(probs) == total
    return (
        sum(probs[a:]) / total,
        sum(x for x in probs if x <= probs[a]) / total,
        math.erfc(math.sqrt(chi / 2)),
    )


def audit(data):
    # n, T1 intermediate/high, T2 intermediate/high, gad peripheral/mixed/diffuse,
    # then separate extension, bone and vascular counts
    for n, i1, h1, i2, h2, p, m, d, e, b, v in data:
        assert i1 + h1 == i2 + h2 == p + m + d == n
        assert max(e, b, v) <= n and min(e, b, v) >= 0
    totals = list(map(sum, zip(*data)))
    assert totals == [19, 14, 5, 4, 15, 6, 9, 4, 5, 5, 4]
    assert totals[0] == 12 + 7 and data[2][-3:] == [0, 1, 0]
    assert round(100 * sum(r[0] for r in data[:3]) / totals[0]) == 68
    n = data[1][0]
    counts = data[1][-3:]
    assert (max(counts), min(n, sum(counts))) == (2, 3)
    # For both possible nonperipheral codes in the singleton, the contrast is unchanged.
    assert data[2][5:8] == [0, 1, 0]
    for stop, expect in (
        (3, (0.09790, 0.10490, 0.05739)),
        (4, (0.04954, 0.05728, 0.03292)),
    ):
        alt = data[1:stop]
        a = data[0][5]
        b = data[0][0] - a
        c = sum(x[5] for x in alt)
        d = sum(x[0] for x in alt) - c
        result = tuple(round(x, 5) for x in compare(a, b, c, d))
        assert result == expect
        print(
            "Peripheral",
            a,
            "of",
            a + b,
            "vs",
            c,
            "of",
            c + d,
            "Fisher upper and two-sided, Pearson",
            result,
        )
    assert 29 - 18 == 11 and 33 / 10 == 3.3
    assert [
        round(100 * a / b) for a, b in [(40, 83), (35, 76), (9, 12), (3, 7), (16, 26)]
    ] == [48, 46, 75, 43, 62]


entered = [
    [9, 6, 3, 1, 8, 5, 4, 0, 2, 3, 1],
    [3, 2, 1, 0, 3, 0, 1, 2, 2, 0, 1],
    [1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0],
    [6, 6, 0, 2, 4, 1, 3, 2, 1, 1, 2],
]
sources = json.loads((base / "sources.json").read_text())
claims = rows("checks.csv")
coverage = rows("coverage.csv")
links = rows("passages.csv")
assert [c["id"] for c in claims] == [f"joint-{i:02}" for i in range(1, 22)]
assert Counter(c["record"] for c in coverage) == {
    "PMID:38111543": 20,
    "PMID:16220270": 8,
}
for k in {x["record"] for x in coverage}:
    assert {r["area"] for r in coverage if r["record"] == k} == {
        "text",
        "figures",
        "tables",
        "results",
        "supplements",
        "linked sources",
    }
assert len({(r["original"], r["citing"]) for r in links}) == len(links) == 19
for row in links:
    assert (
        row["citing"] in sources["identifiers"]
        and sources["items"][row["receipt"]]["sha256"]
    )
for row in claims + coverage + links:
    assert all(row.values())
for entry in sources["items"].values():
    assert entry["url"].startswith("http") and entry["checked"]
    if "sha256" in entry:
        assert len(entry["sha256"]) == 64
audit(entered)


def verify(raw):
    import pymupdf
    from lxml import etree as et
    from lxml import html

    def norm(e):
        return " ".join("".join(e.itertext()).split())

    def page(k):
        return html.fromstring((raw / k).read_bytes())

    def xml(k):
        return et.parse(str(raw / k))

    def obj(k):
        return json.loads((raw / k).read_text())

    hashed = 0
    for k, r in sources["items"].items():
        if "sha256" in r:
            blob = (raw / k).read_bytes()
            assert (
                len(blob) == int(r["bytes"])
                and hashlib.sha256(blob).hexdigest() == r["sha256"]
            ), k
            hashed += 1
    note = obj("hip54")
    assert (
        not note["is_manuscript"]
        and note["version"] == 1
        and len(note["media_urls"]) == 6
    )
    for f in ["pdf1", "PMC10726336", "gr3", "fig3raw"]:
        digest = hashlib.md5((raw / f).read_bytes()).hexdigest()
        assert digest in str(note)
    art = xml("PMC10726336")
    assert len(art.xpath(".//ref")) == 20 and len(art.xpath(".//fig")) == 5
    assert not art.xpath(".//supplementary-material|.//table-wrap")
    pdf = pymupdf.open(raw / "pdf1")
    assert len(pdf) == 7 and "CC BY-NC-ND" in pdf[0].get_text()
    assert [len(q.get_images()) for q in pdf][3] == 1
    body = norm(art.find(".//body"))
    assert all(
        z in body
        for z in [
            "12 patients by Tateishi",
            "33 mm",
            "proton density",
            "5-, 12- and 18 months",
            "29 months",
            "EWSR1 gene rearrangement",
        ]
    )
    assert "Patient consent No." in norm(xml("PMC10801126").find(".//body"))
    assert "written consent" in body
    assert art.findtext('.//ref[@id="bib0020"]//surname') == "HR"
    assert [
        art.findtext('.//ref[@id="bib0020"]//' + k) for k in ("fpage", "lpage")
    ] == ["174", "180"]
    haug = obj("haugmeta")["message"]
    assert [x["family"] for x in haug["author"]] == ["Haug", "Herzog"] and haug[
        "page"
    ] == "170-182"
    assert [a.findtext(".//Issue") for a in xml("eort2").xpath(".//PubmedArticle")] == [
        "153",
        "415",
    ]
    assert "the hip joint" in norm(
        xml("hipmeta").xpath('.//PubmedArticle[MedlineCitation/PMID="11679947"]')[0]
    )
    indexed = {
        a.findtext(".//PMID"): a for a in xml("metarefs").xpath(".//PubmedArticle")
    }
    # Compare author, issue and locator fields for every linked reference in order.
    for i, ref in enumerate(art.xpath(".//ref")[:19], 1):
        item = indexed[ref.findtext('.//pub-id[@pub-id-type="pmid"]')]
        src = item.find(".//JournalIssue")
        assert ref.findtext(".//surname") == item.findtext(".//Author/LastName")
        assert ref.findtext(".//issue") == src.findtext("Issue")
        if i == 12:
            assert ref.findtext(".//volume") == src.findtext("PubDate/Year") == "2003"
            assert ref.findtext(".//year") == "1980"
        else:
            assert ref.findtext(".//volume") == src.findtext("Volume")
            assert ref.findtext(".//year") == src.findtext("PubDate/Year")
        assert (
            ref.findtext(".//fpage") or ref.findtext(".//object-id")
        ) == item.findtext(".//StartPage")
        assert ref.findtext(".//lpage") == item.findtext(".//EndPage")
    assert next(
        norm(r)
        for r in xml("PMC2779719").xpath(".//tr")
        if "Lower extremity" in norm(r)
    ).startswith("Lower extremity5362%")
    assert round(100 * 53 / 86) == 62
    assert all("HasegawaTadashi" in norm(indexed[k]) for k in ["12599237", "16220270"])
    assert "SMC was most commonly located in the bones around the hip joint" in norm(
        xml("hipmeta").xpath('.//PubmedArticle[MedlineCitation/PMID="9781944"]')[0]
    )
    assert len(obj("hipmatch")["esearchresult"]["idlist"]) == 17
    oc = obj("oc")
    ocd = {
        x.split(":", 1)[1]
        for r in oc
        for x in r["citing"].split()
        if x.startswith("doi:")
    }
    oa = {x["doi"].split("doi.org/")[-1] for x in obj("tatecite")["results"]}
    assert len(oc) == 50 and len(ocd) == 48 and len(oa) == 55 and len(ocd - oa) == 2
    assert {
        x.split(":", 1)[1]
        for r in oc
        if "doi:" not in r["citing"]
        for x in r["citing"].split()
        if x.startswith("pmid:")
    } == {"32014950", "26504046"}
    assert "12 male subjects and seven female subjects" in norm(indexed["16220270"])
    assert not indexed["16220270"].xpath(".//CommentsCorrections")
    assert "40 (48%) of 83" in norm(indexed["10366145"]) and "35 (46%) of 76" in norm(
        indexed["10366145"]
    )
    assert "16220270" in obj("tatepub")["esearchresult"]["idlist"]
    assert obj("xcupd")["message"]["total-results"] == 0
    # Continuation rows omit a variant cell in the rendered table.
    groups = {}
    for tr in page("tate2").xpath(".//tr")[1:]:
        cells = [norm(x) for x in tr]
        if len(cells) == 9:
            label = cells[0]
            groups[label] = (
                int(cells[2]),
                [{} for _ in range(3)],
                list(map(int, cells[6:])),
            )
        else:
            assert len(cells) == 8
        for col, item in zip(groups[label][1], cells[-6:-3], strict=True):
            if item:
                name, val = item.split(":")
                assert name not in col
                col[name] = int(val)
    assert list(groups) == ["EWS-CHN", "TAF2N-CHN", "TFG-TCH", "NOS"]
    recovered = []
    for n, cols, counts in groups.values():
        assert all(sum(d.values()) == n for d in cols)
        recovered.append(
            [n]
            + [d.get(k, 0) for d in cols[:2] for k in ["Intermediate", "High"]]
            + [cols[2].get(k, 0) for k in ["Peripheral", "Mixed", "Diffuse"]]
            + counts
        )
    assert recovered == entered
    for key, parts in [
        ("tate3", ["TAF2N-CHN", "hemorrhage"]),
        ("tf2", ["EWS-CHN", "peripheral enhancement", "beyond fascia"]),
        (
            "tf3",
            [
                "TFG-TCH",
                "extracompartmental extension",
                "intermediate signal",
                "diffuse enhancement",
                "extracompartmental growth",
                "marrow invasion",
            ],
        ),
    ]:
        caption = norm(page(key).find(".//figure"))
        assert all(t in caption for t in parts)
    cite = xml("PMC5929452").xpath('.//table-wrap[@id="T3"]//tr[.//xref[@rid="R233"]]')[
        0
    ]
    cells = [norm(x) for x in cite]
    assert (
        cells[3] == "19"
        and "Peripheral enhancement" in cells[-2]
        and cells[-1] == "<0.05"
    )
    assert (
        len(obj("tatecite")["results"]) == 55 and len(obj("sheffield")["results"]) == 3
    )
    print("Verified", hashed, "raw receipts and selected source claims.")


if len(sys.argv) == 2:
    verify(Path(sys.argv[1]))
else:
    assert len(sys.argv) == 1
print(
    "Checked",
    len(claims),
    "claims,",
    len(coverage),
    "coverage entries and",
    len(links),
    "citation links.",
)
