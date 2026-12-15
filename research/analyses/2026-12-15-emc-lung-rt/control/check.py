"""Audit time-specific local control inputs without estimating a new clinical effect."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from statistics import mean, median
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without optimization")


def txt(element):
    return " ".join("".join(element.itertext()).split())


def extract(raw):
    for name, row in json.loads((HERE / "sources.json").read_text()).items():
        assert hashlib.sha256((raw / name).read_bytes()).hexdigest() == row["sha256"]
    pediatrics = ET.parse(raw / "PMC11127211")
    expected = [
        "Osteosarcoma",
        "Osteosarcoma",
        "Telangiectatic Osteosarcoma",
        "Ewing",
        "Embryonal rhabdomyosarcoma",
        "Ewing",
        "Synovial sarcoma",
    ]
    tables = pediatrics.findall(".//table-wrap")
    assert [
        txt(r[1]) for r in tables[0].findall(".//tbody/tr") if len(r) > 1
    ] == expected
    assert len(tables[1].findall(".//tbody/tr")) == 14
    selected = json.loads((HERE / "sources.json").read_text())["included"][
        "selected_record"
    ]
    paper = next(
        r
        for r in ET.parse(raw / "included").findall("PubmedArticle")
        if r.findtext(".//PMID") == selected["pmid"]
    )
    assert paper.findtext(".//ArticleTitle") == selected["title"]
    assert paper.findtext('.//ArticleId[@IdType="doi"]') == selected["doi"]
    assert "metastatic osteosarcoma who underwent metastasectomy" in txt(
        paper.find(".//Abstract")
    )
    article = ET.parse(raw / "PMC12804006")
    abstract = txt(article.find('.//abstract[@id="ab010"]'))
    assert re.search(
        r"weighted median LC was 89.6 % .*87.8 % .SBRT, 15 studies", abstract
    )
    (section,) = [x for x in article.findall(".//body//p") if "78.1" in txt(x)]
    assert "95.1 %" in txt(section) and "per-met level in 15 studies" in txt(section)
    refs = [int(x.text[1:-1]) for x in section.iter("xref") if x.text.startswith("[")]
    assert refs[-17:-15] == [29, 73]
    assert set(refs[-15:]) == {
        11,
        12,
        24,
        29,
        30,
        31,
        32,
        41,
        48,
        51,
        53,
        55,
        64,
        74,
        75,
    }
    with ZipFile(raw / "mmc5.docx") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
    table = [[txt(c) for c in r.findall("{*}tc")] for r in doc.findall(".//{*}tr")]
    assert table[1][12:14] == ["LC surg.[%]", "LC SBRT [%]"]
    assert len(table[2:-1]) == 53
    crosswalk = HERE.parents[1] / "2026-12-15-emc-bone" / "rad" / "crosswalk.csv"
    result = []
    for row, data in zip(csv.DictReader(crosswalk.open()), table[2:-1], strict=True):
        assert row["supp_name"] in data[0]
        for i, arm in enumerate(("surgery", "SBRT")):
            cell = data[12 + i]
            if cell in ("", "N/A"):
                continue
            n, targets = data[4 + i].split(" / ")
            assert n == row[arm]
            pts = re.findall(r"([0-9.]+) \((\d+) yrs?\)", cell)
            assert len(pts) == cell.count("(") > 0
            for value, year in pts:
                result.append(
                    [
                        row["row"],
                        row["matched_ref"],
                        row["supp_name"],
                        arm,
                        n,
                        targets,
                        year,
                        value,
                    ]
                )
    abstracts = {
        x.findtext(".//PMID"): txt(x.find(".//Abstract"))
        for x in ET.parse(raw / "included").findall("PubmedArticle")
        if x.find(".//Abstract") is not None
    }
    for k, phrase in [
        ("39680241", "92.3% and 57.3% in the SABR"),
        ("36914598", "1/3-year LC rates were 96%/88%"),
        ("35987453", "Twelve-month local control was 98.5%"),
        ("21277105", "Fifteen patients underwent SBRT to 74 lesions"),
        ("21277105", "Three-year LC was 82%"),
        ("24198717", "At 43 months, local control was 94%"),
    ]:
        assert phrase in abstracts[k]
    a = txt(ET.parse(raw / "PMC10105948").find(".//body"))
    assert "100.0%, 88.3%, and 73.6%" in a and "100.0%, 84.6%, and 78.1%" in a
    b = txt(ET.parse(raw / "PMC9976442").find(".//body"))
    assert (
        "1- and 2-year local control rate were 100% and 96%" in b
        and "Of the 26 metastases" in b
    )
    c = txt(ET.parse(raw / "PMC3807836").find(".//body"))
    assert "After 10 months from treatment" in c and "one local failure (LC = 94%)" in c
    return result


def summaries(values):
    """One value per study. Integer replication defines the weighted medians."""
    for j in [0, 1, 2]:
        v = [x[0] for x in values for _ in range(1 if j == 0 else x[j])]
        if v:
            yield len(v), mean(v), median(v)
        else:
            yield None, None, None


def audit(rows):
    def pick(arm, year):
        return {
            (name + " " + ref if name in {"Baumann", "Navarria"} else name): (
                float(x),
                int(n),
                int(t) if t != "N/A" else 0,
            )
            for _, ref, name, a, n, t, y, x in rows
            if a == arm and int(y) == year
        }

    assert len({ref for _, ref, _, arm, *_ in rows if arm == "SBRT"}) == 13
    assert {int(ref) for _, ref, _, arm, *_ in rows if arm == "SBRT"} == {
        11,
        12,
        29,
        30,
        31,
        32,
        41,
        48,
        51,
        53,
        55,
        64,
        75,
    }
    assert len({(r[1], r[3], r[6]) for r in rows}) == len(rows)
    one = pick("SBRT", 1)
    three = pick("SBRT", 3)
    two = pick("SBRT", 2)
    surgery = pick("surgery", 3)
    assert (len(one), len(three), len(surgery)) == (9, 5, 2)
    assert (one["Lee"][0], two["Lee"][0], three["Lee"][0]) == (100, 84.6, 78.1)
    assert sorted(v[0] for v in three.values()) == [78.1, 82, 88, 92.3, 98.5]
    plus = {**one, "Gutkin": (100, 18, 26)}
    changed = {**three, "Lee": (73.6, 39, 71)}
    mehta = {"Mehta": (94, 16, 25)}
    scenarios = [
        ("surgery_3", surgery),
        ("SBRT_1_displayed", one),
        ("SBRT_1_plus_Gutkin", plus),
        ("SBRT_1_plus_Gutkin_and_Mehta_proxy", plus | mehta),
        ("SBRT_1_no_Lindsay", {k: v for k, v in plus.items() if k != "Lindsay"}),
        ("SBRT_3_displayed", three),
        ("SBRT_3_Dhakal_15", three | {"Dhakal": (82, 15, 74)}),
        ("SBRT_3_Lee_per_tumor", changed),
        ("SBRT_3_Lee_per_tumor_Dhakal_15", changed | {"Dhakal": (82, 15, 74)}),
        ("SBRT_3_Mehta_proxy", three | mehta),
        ("SBRT_3_no_Lee", {k: v for k, v in three.items() if k != "Lee"}),
    ]
    output = []
    for key, data in scenarios:
        for label, (n, avg, med) in zip(
            ["reports", "people", "lesions"], summaries(data.values()), strict=True
        ):
            if n:
                output.append([key, label, str(n), f"{avg:.6f}", f"{med:.6f}"])
    assert [r[3] for r in output if r[0] == "SBRT_3_displayed"] == [
        "87.780000",
        "88.801639",
        "87.553562",
    ]
    assert [r[4] for r in output if r[0] == "SBRT_3_displayed"] == ["88.000000"] * 3
    assert [r[3:5] for r in output if r[0] == "SBRT_1_plus_Gutkin"] == [
        ["95.060000", "96.000000"],
        ["94.017787", "96.000000"],
        ["92.945690", "95.000000"],
    ]
    assert all(
        abs(x - 87.8) < 0.05
        for x in [
            mean(r[0] for r in three.values()),
            list(summaries(changed.values()))[1][1],
        ]
    )
    return output


if __name__ == "__main__":
    points = list(csv.reader((HERE / "points.csv").open()))[1:]
    if len(sys.argv) > 1:
        assert extract(Path(sys.argv[1])) == points
    assert audit(points) == list(csv.reader((HERE / "scenarios.csv").open()))[1:]
    print("Checked local control time points, units and alternate summaries.")
