"""Offline consistency and optional source replay for Kapoor et al."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from itertools import permutations
from pathlib import Path
from statistics import median
from subprocess import check_output

HERE = Path(__file__).resolve().parent
DOI = "10.2478/raon-2014-0005"


def rows(file):
    with (HERE / (file + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def pet_test(pet):
    # Exact permutation reference for monotone ranks, conditional on exchangeability.
    def values(col):
        return [float(p[col]) for p in pet]

    def direction(v):
        assert len(v) == len(set(v)) == 3
        return int(v == sorted(v)) - int(v == sorted(v, reverse=True))

    assert values("row") == [7, 12, 5]
    assert values("SUVmax") == [0, 2.8, 7.4]
    assert [p["death_months"] for p in pet] == ["81", "", "18"]
    for col, sign in [
        ("age_years", -1),
        ("highest_HU", 1),
        ("first_spread_months", 1),
        ("lung_HU", 1),
    ]:
        v = values(col)
        assert direction(v) == sign
        ref = [abs(direction(list(k))) for k in permutations(v)]
        assert (sum(ref), len(ref)) == (2, 6)


def quantity(deaths, hu, distant):
    assert sorted(deaths) == [18, 81, 143]
    assert [13 - sum(x <= h for x in deaths) for h in [60, 120]] == [12, 11]
    assert len(hu) == 26 and round(median(hu), 2) == 31.2
    assert len(distant) == 21 and median(distant) == 29.4
    assert min(distant) == 8.2 and max(distant) == 82.9
    assert set(hu) - set(distant) == {23.4, 30.2, 41, 32.2, 72.4}
    assert median([v for v in hu if v != 72.4]) == 30.2
    assert (2011 - 1995) * 12 + 12 - 8 == 196


def citations(raw, passages):
    def get(k):
        return json.loads((raw / k).read_text())

    # Merge graph edges, retaining separate preprint identifiers.
    index = {}
    pmids = {}
    for a in get("oacited")["results"]:
        key = (a["doi"] or a["id"]).split("org/")[-1].lower()
        if "pmid" in a["ids"]:
            pmids[a["ids"]["pmid"].split("/")[-1]] = key
        index[key] = ["oa"]
    for a in get("s2")["data"]:
        ids = a["citingPaper"]["externalIds"]
        key = ids.get("DOI", "").lower() or (
            "pmid:" + ids["PubMed"]
            if "PubMed" in ids
            else "corpusid:" + str(ids["CorpusId"])
        )
        index.setdefault(key, []).append("s2")
        if "PubMed" in ids:
            pmids[ids["PubMed"]] = key
    for a in get("oc"):
        ids = dict(w.split(":", 1) for w in a["citing"].split())
        key = ids.get("doi", "").lower() or pmids[ids["pmid"]]
        index.setdefault(key, []).append("oc")
    assert {p["identifier"]: p["graphs"].split("+") for p in passages} == index
    assert pmids["39086683"] == "10.3389/fmmed.2023.1152550"
    prior = {a["id"] for a in get("ep2")["citationList"]["citation"]}
    assert prior == {p["prior_id"] for p in passages if p["prior_id"]}
    links = get("ncited")["linksets"][0]["linksetdbs"][0]["links"]
    assert len(links) == 13 and set(links) <= prior
    assert get("updates")["message"]["total-results"] == 0
    assert not get("crossref")["message"].get("update-to")
    assert get("meis")["message"]["author"][2]["family"] == "Gunterberg"


def source_test(raw, book, pet, refs, passages):
    for k, m in book["items"].items():
        if "error" in m:
            continue
        data = (raw / k).read_bytes()
        assert (
            len(data) == int(m["bytes"])
            and hashlib.sha256(data).hexdigest() == m["sha256"]
        ), k

    def pdf(k):
        return check_output(["pdftotext", "-layout", str(raw / k), "-"]).decode()

    body = pdf("study.pdf")
    assert body == pdf("opdf") and body.count("\f") == 8
    assert all(
        word in body
        for word in [
            "Guntergerg",
            "Med Mod Imaging",
            "October 2008",
            "December 2008",
            "myxoid stoma",
            "myxoid stroma",
        ]
    )
    for k in ["oa2", "oa29", "s36"]:
        assert "kapoor" in pdf(k).lower()
    md = ET.parse(raw / "pubmed")
    assert md.findtext(".//MedlineCitation/PMID") == "25177237"
    assert not md.findall(".//CommentsCorrections")
    x = ET.parse(raw / "PMC4110079")
    assert x.findtext('.//article-id[@pub-id-type="doi"]') == DOI
    assert not x.findall(".//supplementary-material")
    assets = ET.parse(raw / "assetlist")
    files = [k.text for k in assets.findall(".//{*}Key")]
    assert len(files) == 18 and assets.findtext(".//{*}IsTruncated") == "false"
    assert sum(k.endswith(".jpg") for k in files) == 14
    figs = x.findall(".//fig")
    assert [f.findtext("label") for f in figs] == [
        f"FIGURE {i}."
        for i in [
            "1A",
            "1B",
            "1C",
            "1E",
            "2",
            "3A",
            "3B",
            "3C",
            "4A",
            "4B",
            "4C",
            "4D",
            "4E",
            "4F",
        ]
    ]
    for i in [2, 7]:
        assert "(D)" in "".join(figs[i].itertext())
    pubs = ET.parse(raw / "refs").findall(".//MedlineCitation")
    assert (
        [a.findtext("PMID") for a in pubs]
        == [r["pmid"] for r in refs]
        == [r.text for r in x.findall('.//ref//pub-id[@pub-id-type="pmid"]')]
    )
    assert pubs[1].findall(".//Author/LastName")[2].text == "Gunterberg"
    assert "Mol Imaging" in pubs[-1].findtext(".//ISOAbbreviation")
    tables = [
        [
            [("".join(td.itertext())).strip() for td in tr.findall("td")]
            for tr in tab.findall(".//tbody/tr")
        ]
        for tab in x.findall(".//table-wrap")
    ]
    assert [len(t) for t in tables] == [13, 7, 11, 3]
    one, two, three, four = tables
    c = {r[0]: r for r in one}
    scans = {r[0]: r for r in three}
    assert sum(r[6] == "0" for r in one) == 5
    assert [int(r[-1]) for r in two] == [12, 3, 2, 2, 1, 1, 0]
    assert [sum(bool(v) for v in col) for col in list(zip(*three))[1:]] == [
        2,
        3,
        3,
        1,
        2,
        11,
        2,
        2,
    ]
    assert sorted(float(t) for t in scans["9"][3:] if t) == [32.4, 34.8, 39.7]
    quantity(
        [int(r[7]) for r in one if r[7]],
        [float(v) for r in three for v in r[1:] if v],
        [float(v) for r in three for v in r[3:] if v],
    )
    for p, (name, time, suv, peak) in zip(pet, four, strict=True):
        k = p["row"]
        assert name == "Case " + k
        assert c[k][1] == p["age_years"] and c[k][6] == p["first_spread_months"]
        assert c[k][7] == time == p["death_months"] and suv == p["SUVmax"]
        assert scans[k][6] == p["lung_HU"]
        assert (
            max(float(u) for u in scans[k][1:] if u)
            == float(peak)
            == float(p["highest_HU"])
        )
    citations(raw, passages)


def main():
    book = json.loads((HERE / "sources.json").read_text())
    for m in book["items"].values():
        assert m["url"].startswith("https://") and m["checked"]
        assert m.get("error") or (str(m["status"]) == "200" and len(m["sha256"]) == 64)
    tests = rows("checks")
    assert [t["id"] for t in tests] == [f"images-{i:02d}" for i in range(1, 27)]
    assert all(
        all(t.values())
        and t["report"] == DOI
        and t["status"]
        in {"conditional", "compatible", "unresolved", "conflict_as_printed"}
        for t in tests
    )
    prior = rows("prior-map")
    assert [a["id"] for a in prior] == [f"imaging-{i:02d}" for i in range(1, 30)]
    previous = HERE.parent.parent / "2026-12-16-emc-survival" / "imaging" / "checks.csv"
    if previous.exists():
        with previous.open() as f:
            old = {r["id"]: r for r in csv.DictReader(f) if r["report"] == DOI}
        assert set(old) == {a["id"] for a in prior}
        assert all(
            old[a["id"]][k] == a[k] for a in prior for k in ["domain", "root", "status"]
        )
    coverage = rows("coverage")
    assert len(coverage) == 34 and all(
        all(c.values())
        and c["record"] == "PMID:25177237"
        and c["outcome"] in {"Unresolved", "Checked", "Not applicable"}
        for c in coverage
    )
    assert {c["area"] for c in coverage} == {
        "text",
        "tables",
        "results",
        "linked sources",
        "figures",
        "supplements",
    }
    assert sum(c["area"] == "figures" for c in coverage) == 14
    refs = rows("refs")
    assert [int(r["reference"]) for r in refs] == list(range(1, 17))
    assert all(book["identifiers"][r["pmid"]] == r["source"] for r in refs)
    passages = rows("passages")
    assert len(passages) == len({p["record"] for p in passages}) == 42
    assert sum(bool(r["prior_id"]) for r in passages) == 21
    assert sum(r["status"] == "Article" for r in passages) == 3
    assert [
        sum(p["graphs"].split("+").count(k) for p in passages)
        for k in ["oa", "s2", "oc"]
    ] == [37, 31, 35]
    pet = rows("pet")
    pet_test(pet)
    distant = [
        29.4,
        25.7,
        11,
        20.3,
        14,
        61.1,
        82.9,
        56.4,
        8.2,
        21.2,
        33.6,
        21.4,
        26.8,
        39.7,
        34.8,
        32.4,
        38.1,
        20,
        53.2,
        37.3,
        16.9,
    ]
    quantity([18, 81, 143], distant + [23.4, 30.2, 41, 32.2, 72.4], distant)
    if len(sys.argv) > 1:
        source_test(Path(sys.argv[1]), book, pet, refs, passages)
        print(
            "Source hashes, article copies, XML, references, updates and citation links checked"
        )
    print(
        "29 previous plus 26 new checks, 34 coverage rows, 16 references, 42 citation leads. Three PET observations, two of six absolute rank extremes."
    )


if __name__ == "__main__":
    main()
