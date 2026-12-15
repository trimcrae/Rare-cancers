"""Source checks and exact bounds from Japanese sarcoma reports."""

import csv
import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parent


def bounds(n, a, b):
    return max(0, a + b - n), min(a, b)


def check():
    # Biological subtype and extra-pulmonary site unknown in lung cohort.
    assert bounds(92, 4, 7) == bounds(92, 4, 9) == (0, 4)
    assert bounds(63, 3, 1) == (0, 1) and bounds(63, 3, 12) == (0, 3)
    # Each row is a feasible cross-tab for partial margins, never an estimate.
    outcomes = set()
    for both in range(9):
        totals = (both, 16 - both, 8 - both, 29 - 16 - 8 + both)
        for nonlung in product(range(3), repeat=4):
            if sum(nonlung) == 2 and all(
                x <= y for x, y in zip(nonlung, totals, strict=True)
            ):
                outcomes.add(tuple(y - x for x, y in zip(nonlung, totals, strict=True)))
    assert all(sum(s) == 27 for s in outcomes)

    def rng(it):
        xs = list(it)
        return min(xs), max(xs)

    assert rng(a + b for a, b, _, _ in outcomes) == (14, 16)
    assert rng(a + c for a, _, c, _ in outcomes) == (6, 8)
    assert rng(d for _, _, _, d in outcomes) == (3, 13)
    assert bounds(29, 27, 6) == (4, 6)
    assert bounds(29, 27, 1) == (0, 1)
    counts = (7, 2, 2, 1, 1, 1, 4, 2)
    assert sum(counts) == 20
    assert [bounds(29, 27, x) for x in counts] == [
        (5, 7),
        (0, 2),
        (0, 2),
        (0, 1),
        (0, 1),
        (0, 1),
        (2, 4),
        (0, 2),
    ]
    print(
        "Registry:",
        len(outcomes),
        "compatible lung-group cross-tabs, 14–16 with recorded advanced chemotherapy, 3–13 with neither treatment",
    )


def build(cache):
    from xml.etree.ElementTree import parse

    from lxml import etree, html

    def read(key):
        return json.loads((cache / key).read_text())

    def text(e):
        return " ".join("".join(e.itertext()).split())

    qs = [read("q" + str(i))["esearchresult"]["idlist"] for i in range(9)]
    a = {
        r.findtext("MedlineCitation/PMID"): r
        for k in ["med0", "med1"]
        for r in parse(cache / k).findall("PubmedArticle")
    }
    assert set(a) == set().union(*map(set, qs))

    def names(i):
        return {
            tuple(t.findtext(k) for k in ["LastName", "ForeName"])
            for t in a[str(i)].findall(".//Author")
        }

    bone, lung, knee, femur = map(names, [40698671, 34785953, 40514656, 42837990])
    assert (
        len(bone & lung),
        len(bone & knee),
        len(bone & femur),
        len(bone & lung & knee),
        len(lung & knee),
    ) == (9, 6, 7, 6, 8)
    print(
        "Shared bylines",
        len(bone & lung),
        len(bone & knee),
        len(bone & femur),
        len(bone & lung & knee),
        len(lung & knee),
    )
    rows = []
    for i, p in sorted(a.items()):
        title = text(p.find(".//ArticleTitle"))
        k = p.findtext(".//ArticleId[@IdType='pmc']", "")
        if k and (cache / k).is_file():
            t = text(etree.parse(str(cache / k)).find("body"))
        elif k and (cache / (k + "html")).exists():
            k += "html"
            t = text(html.parse(str(cache / k)).find(".//article"))
        else:
            t = ""
        match = bool(
            re.search(
                r"extra[-\s]?skeletal|myxoid chondro|NR4A3|\bEMC\b", t, re.IGNORECASE
            )
        )
        rows.append(
            [
                i,
                " ".join("q" + str(j) for j, q in enumerate(qs) if i in q),
                k,
                str(int(match)) if t else "",
                title,
            ]
        )
    return rows


def verify(cache, rows, meta):
    from lxml import etree

    def text(e):
        return " ".join("".join(e.itertext()).split())

    for key, record in meta.items():
        if record.get("sha256"):
            assert (
                hashlib.sha256((cache / key).read_bytes()).hexdigest()
                == record["sha256"]
            ), key
    assert rows == build(cache)

    def xml(k):
        return etree.parse(str(cache / k))

    def table(d):
        return [[text(c) for c in t] for t in d.xpath("//tr")]

    knee = xml("PMC12166638")
    assert ["Extraskeletal myxoid chondrosarcoma", "3"] in table(knee) and [
        "Distant metastasis",
        "1",
    ] in table(knee)
    assert (
        "local recurrence and distant metastasis were observed in 4 and 12 patients"
        in text(knee.find("body"))
    )
    lung = xml("PMC8590959")
    assert ["Extrapulmonary metastasis", "Yes", "9"] in table(lung)
    assert all(
        x in text(lung.find("body"))
        for x in ["knee (n=7)", "4 extra-skeletal chondrosarcoma", "H2020-208"]
    )
    s = next(
        text(p)
        for p in xml("PMC12398172").xpath("//body//p")
        if text(p).startswith("A total of 29 patients had distant")
    )
    assert (
        "27 patients had lung metastases" in s
        and "16 patients (55.2%) received chemotherapy" in s
        and "eight patients (27.6%) underwent metastasectomy" in s.lower()
    )
    assert (
        "including six, one, and one who underwent lung, bone, and lymph node resections"
        in s
    )
    assert re.findall(r"([a-z]+) received ", s.split("advanced disease: ")[1]) == [
        "seven",
        "two",
        "two",
        "one",
        "one",
        "one",
        "four",
        "two",
    ]
    d = xml("PMC6736902")
    assert ["Extraskeletal chondrosarcoma", "0", "0", "1", "0"] in [
        z[:5] for z in table(d)
    ]
    assert next(t for t in table(d) if t[0] == "Previous chemotherapy")[1:5] == [
        "3",
        "3",
        "2",
        "6",
    ]
    with ZipFile(cache / "10637_2018_713_MOESM2_ESM.docx") as z:
        doc = etree.fromstring(z.read("word/document.xml"))
    obs = [
        [text(e) for e in tr.xpath('./*[local-name()="tc"]')]
        for tr in doc.xpath('//*[local-name()="tr"]')
    ]
    assert len(obs) == 11
    assert [r[3:] for r in obs if r[1] == "Extraskeletal chondrosarcoma"] == [
        ["No treatment", "8 mg/kg weekly", "SD", "NA", "133"]
    ]
    study = json.loads((cache / "reg").read_text())
    assert (
        study["hasResults"] is False
        and study["protocolSection"]["identificationModule"]["nctId"] == "NCT01773434"
    )
    assert study["protocolSection"]["designModule"]["enrollmentInfo"] == {
        "count": 46,
        "type": "ACTUAL",
    }
    assert (
        "failed or are resistant"
        in study["protocolSection"]["eligibilityModule"]["eligibilityCriteria"]
    )
    records = json.loads((cache / "reglist").read_text())["studies"]
    trials = {
        r["protocolSection"]["identificationModule"]["nctId"]: r["protocolSection"]
        for r in records
    }
    for k, code, n, country in [
        ("NCT00847054", "MORAb-004-001", 80, "United States"),
        ("NCT01773434", "MORAb-004-J081-103", 46, "Japan"),
    ]:
        info = trials[k]
        assert (
            info["identificationModule"] in meta["reglist"]["selected_identifications"]
        )
        assert info["identificationModule"]["orgStudyIdInfo"]["id"] == code
        assert info["designModule"]["enrollmentInfo"]["count"] == n
        assert {
            site["country"] for site in info["contactsLocationsModule"]["locations"]
        } == {country}
    us = xml("PMC4612616")
    assert "NCT00847054" in text(us.find("body"))
    assert [t[1:] for t in table(us) if "Chondrosarcoma" in t] == [
        ["8", "Chondrosarcoma", "4", "115", "SD", "8"]
    ]
    assert any(
        "NCT01773434" in text(t)
        and "first-in-human" in text(t)
        and "Thirty-six" in text(t)
        for t in xml("PMC6398180").xpath("//body//p")
    )
    print("Matched search inventory, original sources, supplement and registry")


if __name__ == "__main__":
    check()
    rows = list(csv.reader((root / "screen.csv").open()))[1:]
    meta = json.loads((root / "sources.json").read_text())
    assert len(rows) == len({r[0] for r in rows}) == 94
    assert sum(bool(r[2]) for r in rows) == 58 and sum(r[3] == "1" for r in rows) == 18
    assert all(not r[2] or meta[r[2]].get("sha256") for r in rows)
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), rows, meta)
