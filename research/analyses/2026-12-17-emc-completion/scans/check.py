"""Replay the imaging audit. Optionally give the path to the source cache."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
REG = json.loads((HERE / "sources.json").read_text())
ITEMS = REG["items"]


def text(e):
    return " ".join("".join(e.itertext()).split())


def read(key):
    with (HERE / (key + ".csv")).open() as f:
        records = list(csv.DictReader(f))
    assert all(None not in r and all(r.values()) for r in records)
    return records


def data(doc):
    for tr in doc.findall(".//tr")[1:]:
        row = list(map(text, tr))
        assert len(row) == 12 and (row[9] == "/") == (row[10] == "/")

        def label(index, letters, row=row):
            return (
                "-"
                if row[index] == "/"
                else letters[row[index].lower().split()[0].rstrip(",")]
            )

        yield {
            "row": row[0],
            "age": row[1],
            "maximum_mm": str(int(max(Decimal(v) for v in row[5].split("x")) * 10)),
            "ct": label(6, {"low": "L", "isodensity": "I", "uneven": "U"}),
            "range_hu": row[7] if row[7] != "/" else "-",
            "mineral": str(int("calcification" in row[6])),
            "ct_contrast": label(8, {"minimal": "m", "moderate": "M"}),
            "t1": "-"
            if row[9] == "/"
            else (
                "L"
                if "low" in row[9]
                else "H"
                if "high" in row[9]
                else "I"
                if row[9].startswith("Iso")
                else "X"
            ),
            "dark": str(int("dark" in row[9])),
            "t2": "-"
            if row[10] == "/"
            else "B"
            if "lobulated" in row[10]
            else "H"
            if "high" in row[10].lower()
            else "I",
            "mr_contrast": label(
                11, {"enhancing": "S", "heterogeneous": "H", "rim": "R"}
            ),
        }


def audit():
    rows = read("features")
    assert [int(r["row"]) for r in rows] == list(range(1, 14))

    def take(key, values):
        return {i for i, r in enumerate(rows, 1) if r[key] in values}

    assert sum(int(r["age"]) for r in rows) == 597
    assert sum(int(r["maximum_mm"]) for r in rows) == 746
    focus = [int(r["maximum_mm"]) for i, r in enumerate(rows, 1) if i in (5, 6, 7, 13)]
    assert sum(focus) == 118 and 118 / 40 == 2.95 and round((746 - 118) / 90, 2) == 6.98
    ct = take("ct", "LIU")
    assert (
        take("ct", "L") == {2, 9, 10}
        and take("ct", "I") == {4, 6}
        and take("ct", "U") == {12, 13}
    )
    intervals = [
        list(map(int, r["range_hu"].split("-"))) for r in rows if r["range_hu"] != "-"
    ]
    assert len(intervals) == 5 and sum(20 <= a <= b <= 40 for a, b in intervals) == 3
    assert all(a <= 40 and b >= 20 for a, b in intervals)
    assert take("mineral", "1") == {4, 12} == take("ct_contrast", "M")
    assert take("ct_contrast", "m") == {2, 6, 10, 13}
    assert len(ct) == 7 and all(n / d <= 0.5 for n in (2, 3) for d in (6, 7, 9, 13))
    assert Decimal("19.05") - Decimal("16.20") == Decimal("2.85")
    mr = take("t1", "ILHX")
    assert mr == take("t2", "BHI") and len(mr) == 10
    assert (
        len(take("t1", "IL")) == 8
        and take("dark", "1") == {3, 4, 8, 9}
        and take("t1", "HX") == {5, 12}
    )
    assert mr - take("t2", "B") == {5, 7, 11} and take("t2", "I") == {5}
    assert (
        take("mr_contrast", "S") == {1, 3, 4, 8, 9}
        and take("mr_contrast", "H") == {5, 11}
        and take("mr_contrast", "R") == {12}
    )
    assert (
        ct & mr == {4, 9, 12, 13}
        and ct & mr & take("ct_contrast", "-") == {9}
        and ct & mr & take("mr_contrast", "-") == {13}
    )
    assert take("ct_contrast", "mM") & take("mr_contrast", "SHR") == {4, 12}
    checks = read("checks")
    assert [r["id"] for r in checks] == [f"scans-{i:02d}" for i in range(1, 25)]
    assert {r["status"] for r in checks} == {
        "conditional",
        "compatible",
        "unresolved",
        "conflict_as_printed",
    }
    assert [r["report"] for r in checks] == ["10.1155/2018/9684268"] * 23 + [
        "10.1136/bcr-2021-242039"
    ]
    areas = read("coverage")
    assert all(
        r["record"] == "PMID:29977924"
        and r["outcome"] in ("Checked", "Unresolved", "Not applicable")
        for r in areas
    )
    assert {r["area"] for r in areas} == {
        "text",
        "results",
        "figures",
        "tables",
        "linked sources",
        "supplements",
    }
    assert len([r for r in areas if r["area"] == "figures"]) == 7
    assert [int(r["ref"]) for r in read("references")] == list(range(1, 29))
    assert [int(r["candidate"]) for r in read("passages")] == list(range(24))
    assert all(r["source"] in ITEMS for r in read("references") + read("passages"))
    assert all(("sha256" in r) or "error" in r for r in ITEMS.values())


def verify(folder):
    n = 0
    for k, r in ITEMS.items():
        if "sha256" in r:
            raw = (folder / k).read_bytes()
            assert hashlib.sha256(raw).hexdigest() == r["sha256"] and int(
                r["bytes"]
            ) == len(raw), k
            n += 1

    def xml(key):
        return ET.parse(folder / key)

    def js(key):
        return json.loads((folder / key).read_text())

    z = xml("xml")
    assert list(data(z)) == read("features")
    assert (
        len(z.findall(".//fig")) == 7
        and len(z.findall(".//table-wrap")) == 1
        and not z.findall(".//supplementary-material")
    )
    keys = [e.text for e in xml("objects").iter() if e.tag.endswith("}Key")]
    assert len(keys) == 11 and sum(k.endswith(".jpg") for k in keys) == 7
    src = z.findall(".//ref")
    assert len(src) == 28
    for r, ref in zip(read("references"), src, strict=True):
        if r["ref"] != "14":
            p = ref.findtext('.//pub-id[@pub-id-type="pmid"]')
            assert r["url"] == f"https://pubmed.ncbi.nlm.nih.gov/{p}/"
    assert (
        "three cases of tumor showed funicular spots or patchy calcification"
        in text(z.find(".//abstract"))
    )
    assert "center of 2 tumors" in text(
        z.find(".//body")
    ) and "within the tumors in 3 cases" in text(z.find(".//body"))
    assert "majority demonstrating a low-density mass with calcification on CT" in text(
        xml("PMC8395296").find(".//body//p")
    )
    background = xml("PMC8395296").find(".//body//p")
    cit = list(background)
    assert (
        len(
            [
                t
                for i, t in enumerate(cit)
                if i > 0
                and t.get("rid") == "R2"
                and "calcification on CT with mild or no enhancement."
                in cit[i - 1].tail
            ]
        )
        == 1
    )
    assert "9684268" in text(xml("PMC8395296").find('.//ref[@id="R2"]'))
    for k in ("corr", "bmjcorr"):
        assert js(k)["message"]["total-results"] == 0
    assert js("pubmedcorr")["esearchresult"]["idlist"] == ["29977924"]
    cases = xml("PMC3961448")
    old = {e.findtext("title"): text(e) for e in cases.findall(".//body//sec")}
    assert "24944710" in text(src[21])
    for i, terms, patterns in [
        (
            8,
            ["47-year-old man", "five-year", "left buttock", "8×6×6-cm", "MRI"],
            ["47", "M", "Left buttocks", "5 years", "8x6"],
        ),
        (
            9,
            [
                "45-year-old woman",
                "one week",
                "right knee",
                "8.0×6.6×3.3 cm",
                "CT",
                "MRI",
            ],
            ["45", "F", "Right knee", "1 week", "8.0x6.6"],
        ),
    ]:
        case = old[f"Case {i - 7}"]
        assert all(t in case for t in terms)
        assert "low signal" in case and "T1WI" in case
        assert read("features")[i - 1]["t1"] == "I"
        assert read("features")[i - 1]["ct"] == ("-" if i == 8 else "L")
        assert list(map(text, z.findall(".//tr")[i]))[1:6] == patterns
    assert "~23 HU" in text(cases.findall(".//fig")[1])
    assert "Yantaishan" in text(cases.find(".//aff"))
    assert (
        len(z.findall(".//contrib/name")) == len(cases.findall(".//contrib/name")) == 5
    )
    assert {text(a) for a in z.findall(".//contrib/name")}.isdisjoint(
        {text(a) for a in cases.findall(".//contrib/name")}
    )
    abstracts = {
        e.findtext(".//PMID"): e
        for k in ("meta", "calc")
        for e in xml(k).findall(".//PubmedArticle")
    }
    assert abstracts["9060841"].findtext(
        ".//Author/LastName"
    ) == "Brody" and "Boyd" in text(src[12])
    assert (
        abstracts["27418251"].findtext(".//Volume") == "16"
        and src[7].findtext(".//volume") == "14"
    )
    for p, f in [
        ("24703573", "Six patients"),
        ("10195015", "calcific septations"),
        ("26819696", "partial calcification"),
        ("24803896", "trabectedin"),
        ("10366145", "median tumor size was 7 cm"),
        ("25177237", "9.3 cm"),
    ]:
        assert f in text(abstracts[p].find(".//Abstract"))
    for k, pmid in [("meta", "29977924"), ("metac", "34446510")]:
        art = next(
            e
            for e in xml(k).findall(".//PubmedArticle")
            if e.findtext(".//PMID") == pmid
        )
        assert not art.findall(".//CommentsCorrections")
    assert "13 EMC patients, 3 of whom showed calcification" in text(
        xml("PMC10756670").find(".//body")
    )
    assert "37%-48%" in text(xml("PMC7642565").find(".//body"))
    assert len(js("citingoa")["results"]) == 22
    assert [r["doi"] for r in js("citingoa")["results"]] == [
        r["url"] for r in read("passages")[:22]
    ]
    assert (
        len(js("cites2")["data"]) == 21
        and len(js("citeoc")) == 11
        and len(js("citing")["linksets"][0]["linksetdbs"][0]["links"]) == 10
    )
    print(f"{n} cached files verified including published inputs and linked statements")


if __name__ == "__main__":
    audit()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print(
        "13 rows, 24 checks including one downstream, 7 figures, 28 references and 24 citation leads checked"
    )
