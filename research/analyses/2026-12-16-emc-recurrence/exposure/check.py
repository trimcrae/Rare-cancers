"""Check treatment sets and whether the published KM levels fit ten records."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent
meta = json.loads((here / "sources.json").read_text())


def verify(name, rows):
    dest = here / (name + ".csv")
    if "--create" in sys.argv:
        with dest.open("w") as out:
            w = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    assert rows == list(csv.DictReader(dest.open())), name


def txt(x):
    return " ".join(" ".join(x.itertext()).split())


def extract(pdf):
    import fitz

    doc = fitz.open(pdf)
    page = doc[3]
    text = " ".join(page.get_text().split())
    assert "Time on treatment" in text and "Overall Survival" in text
    draw = page.get_drawings()
    out = []
    for fig, i, j, k, w, q in [(1, 1, 9, 10, 1500, 2), (2, 16, 25, 26, 2000, 8)]:
        x0, bot, x1, _ = draw[i]["rect"]
        top = draw[j]["rect"].y0
        assert abs((top + bot) / 2 - draw[j - 1]["rect"].y0) < 0.01
        records = [
            (a.x, b.y, "drop")
            for mode, a, b in draw[k]["items"]
            if a.x == b.x and a.y < b.y
        ]
        for d in draw[k + 1 : k + 1 + q]:
            x, y, xr, yy = d["rect"]
            assert x == xr and 1 < yy - y < 3
            records.append((x, yy, "mark"))
        assert len(records) == 11
        for x, y, kind in sorted(records):
            out.append(
                {
                    "figure": str(fig),
                    "type": kind,
                    "day_plot": f"{(x - x0) / (x1 - x0) * w:.1f}",
                    "pct_plot": f"{(bot - y) / (bot - top) * 100:.3f}",
                }
            )
    return out


def curves():
    rows = list(csv.DictReader((here / "curves.csv").open()))
    for f in ("1", "2"):
        path = [r for r in rows if r["figure"] == f]
        assert len(path) == 11 and sum(r["type"] == "drop" for r in path) == (
            9 if f == "1" else 3
        )
        levels = [float(r["pct_plot"]) for r in path]
        assert levels[0] > 90 and levels[1] > 80
        # Upper bound if ten baseline records enter together, with any intervening censoring.
        assert min(levels[0] - 90, levels[1] - 80) > 0.8
        # One viable ordinary risk-set path. Do not treat it as reconstructed patient data.
        s = Fraction(1)
        errors = []
        for i, (r, v) in enumerate(zip(path, levels, strict=True)):
            if r["type"] == "drop":
                s *= Fraction(10 - i, 11 - i)
            errors.append(abs(float(100 * s) - v))
        assert max(errors) < 0.1
        # An unresolved first drop or tied events still cannot give >90% after any event in ten.
        assert all(
            abs(100 * (1 - d / n) - levels[0]) > 0.8
            for n in range(1, 11)
            for d in range(1, n + 1)
        )
        print(
            "Figure",
            f,
            "largest residual in percentage points for eleven start units",
            max(errors),
        )


def tables(j, l, k):
    def get(t):
        return [
            [[txt(c) for c in r] for r in tb.iter("tr")] for tb in t.iter("table-wrap")
        ]

    a, b = get(j)
    c = get(l)[0]
    assert [r[11] for r in c[3:]] == [
        "8",
        "Chondro-sarcoma",
        "Any line",
        "0%",
        "75%",
        "25%",
        "75%",
        "NA",
        "NR",
        "5/8 Convent-ional CS 1/8 ESMC 1/8 MC 1/8 clear cell",
    ]
    assert "pazopanib monotherapy" in txt(next(l.iter("table-wrap")))
    assert "10.1007/s12032-017-1030-2" in txt(l.find(".//ref[@id='CR75']"))
    assert len(a) == len(b) == 11
    for i, (u, v) in enumerate(zip(a[1:], b[1:], strict=True), 1):
        assert u[0] == v[0] and int(u[0].split()[0]) == i
    assert {a[i][3] for i in (6, 7)} == {"EMC", "ESMC"}
    assert all(
        "Lung" in a[i][6] and "Fatigue" in b[i][2] and b[i][3] == "Stable disease"
        for i in (6, 7)
    )
    assert [b[i][4] for i in (6, 7)] == [">26", "8"]
    assert (
        a[2][1] == "F" and b[2][1] == "Pazopanib" and b[2][3] == "Progressive disease"
    )
    assert a[8][7] == "None" and a[8][3] == "Clear Cell"
    assert (
        sum(r[7] == "Yes" for r in a[1:]) == 9
        and sum(r[8] != "None" for r in a[1:]) == 6
    )
    assert (
        sum(
            r[4].strip(">")
            and (int(r[4].strip(">")) >= 6 if ">" in r[4] else int(r[4]) > 6)
            for r in b[1:]
        )
        == 7
    )
    assert median([int(r[2]) for r in a[1:]]) == 54.5
    assert "without initial P" in txt(k.getroot())
    assert "10.1186/s12885-016-2618-1" in txt(j.find(".//ref[@id='CR12']"))
    for term in [
        "Patient 2",
        "He was subsequently entered a Phase I trial of ramucirumab",
        "Patient 8",
        "Median overall survival has not been met",
        "no patient discontinued therapy due to toxicity",
        "pazopanib was stopped",
        "Three patients died of progressive disease",
        "2010 and 2016",
        "All patients had progressive disease",
        "median age of this cohort was 53 years",
    ]:
        assert term in txt(j.getroot()), term
    sets = []
    for name, ids in [
        ("all", list(range(1, 11))),
        (
            "conventional and clear cell",
            [i for i in range(1, 11) if a[i][3] in ("Conventional", "Clear Cell")],
        ),
        (
            "pazopanib containing",
            [i for i in range(1, 11) if b[i][1].startswith("Pazopanib")],
        ),
        ("pazopanib alone", [i for i in range(1, 11) if b[i][1] == "Pazopanib"]),
    ]:
        sets.append(
            {
                "population": name,
                "case_numbers": " ".join(map(str, ids)),
                "n": str(len(ids)),
                "stable": str(sum(b[i][3] == "Stable disease" for i in ids)),
                "progressive": str(sum(b[i][3] == "Progressive disease" for i in ids)),
                "conventional": str(sum(a[i][3] == "Conventional" for i in ids)),
                "median_age_diagnosis": str(median([int(a[i][2]) for i in ids])),
                "male": str(sum(a[i][1] == "M" for i in ids)),
            }
        )
    return sets


def citation_map(raw):
    out = []
    for source, key, needed in [
        (
            "jc",
            "Jones",
            (
                "12032-017-1030-2",
                "28852958",
                "clinical benefit of antiangiogenic therapy in advanced",
            ),
        ),
        (
            "lc",
            "Lee",
            (
                "41392-019-0049",
                "31123606",
                "pazopanib in advanced soft tissue sarcomas",
            ),
        ),
    ]:
        rec = json.loads((raw / source).read_text())
        assert len(rec["results"]) == rec["meta"]["count"]
        for ref in rec["results"]:
            ids = ref["ids"]
            pmc = (
                ("PMC" + ids["pmcid"].split("/")[-1].replace("PMC", ""))
                if "pmcid" in ids
                else ""
            )
            urls = ref["doi"] or ref["id"]
            regions = []
            state = "No PMC link in OpenAlex"
            if pmc:
                state = "PMC v1 missing"
                if (raw / pmc).is_file():
                    t = ET.parse(raw / pmc)
                    refs = {
                        r.get("id")
                        for r in t.iter("ref")
                        if any(p in txt(r).lower() for p in needed)
                    }
                    for typ in ["table-wrap", "p"]:
                        for i, v in enumerate(t.iter(typ), 1):
                            if any(
                                x.get("ref-type") == "bibr" and x.get("rid") in refs
                                for x in v.iter("xref")
                            ):
                                regions.append(typ + str(i))
                            if typ == "table-wrap":
                                v.clear()
                    state = (
                        "Linked passage, interpretation pending"
                        if regions
                        else "No direct XML link located"
                    )
                    if pmc in meta["reports"]:
                        state = "Selected direct comparison in ledger"
            out.append(
                {
                    "source": key,
                    "record": ref["id"].split("/")[-1],
                    "link": urls,
                    "pmc": pmc,
                    "year": str(ref["publication_year"]),
                    "regions": " ".join(regions),
                    "screen": state,
                }
            )
    return out


def archive(raw):
    for k, v in meta["routes"].items():
        if v.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    for a, b in [("j.pdf", "pubJ.pdf"), ("l.pdf", "pubL.pdf"), ("katz.pdf", "kpub")]:
        assert (raw / a).read_bytes() == (raw / b).read_bytes()
    for n in ("med", "kmed", "pms"):
        assert not ET.parse(raw / n).findall(".//CommentsCorrections")
    for n in ("jup", "lup", "kup", "upPMC12955024", "upPMC8155983", "upPMC8167291"):
        assert json.loads((raw / n).read_text())["message"]["total-results"] == 0
    verify("curves", extract(raw / "pubJ.pdf"))
    verify(
        "populations",
        tables(*(ET.parse(raw / k) for k in ("PMC5574947", "PMC6522548", "katz.xml"))),
    )
    verify("citations", citation_map(raw))
    for m, terms in {
        "PMC8167291": ["mean progression free survival of 22.6 months"],
        "PMC8155983": [
            "no patient discontinued therapy due to toxicity",
            "22.6 months",
        ],
        "PMC7409290": ["Median PFS was 22.6 months"],
        "PMC11880466": ["22.6 months", "advanced conventional and clear cell"],
        "PMC13640447": ["22.6 months in those with CCS and CCCS"],
        "PMC12955024": [
            "Jones RL 2017 7 0 - 0 None 71.4",
            "Jones RL 2017 52 3 4",
            "Jones RL 2017 NR NR NR Fatigue",
        ],
    }.items():
        text = txt(ET.parse(raw / m).getroot())
        for term in terms:
            assert term in text, (m, term)


def main():
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]))
    curves()
    rows = list(csv.DictReader((here / "populations.csv").open()))
    assert len(rows) == 4
    _all_rows, hist, agent, mono = rows
    for r in rows:
        assert (
            int(r["stable"]) + int(r["progressive"])
            == len(r["case_numbers"].split())
            == int(r["n"])
        )
    assert [int(r["n"]) for r in rows] == [10, 8, 8, 7]
    assert [int(r["conventional"]) for r in rows] == [7, 7, 5, 4]
    assert [int(r["stable"]) for r in rows] == [8, 6, 6, 5]
    assert set(agent["case_numbers"].split()) - set(mono["case_numbers"].split()) == {
        "10"
    }
    assert set(hist["case_numbers"].split()) - set(agent["case_numbers"].split()) == {
        "4",
        "5",
    }
    assert set(agent["case_numbers"].split()) - set(hist["case_numbers"].split()) == {
        "6",
        "7",
    }
    assert round(100 * 5 / 7, 1) == 71.4 and 6 / 8 == 0.75
    assert mono["male"] == "3" and mono["median_age_diagnosis"] == "53"
    data = list(csv.DictReader((here / "citations.csv").open()))
    for label, expected in [("Jones", (51, 30, 27)), ("Lee", (114, 55, 49))]:
        part = [r for r in data if r["source"] == label]
        assert (
            len(part),
            sum(bool(r["pmc"]) for r in part),
            sum(bool(r["regions"]) for r in part),
        ) == expected
    checks = list(csv.DictReader((here / "checks.csv").open()))
    assert {r["report"] for r in checks} == {v["doi"] for v in meta["reports"].values()}
    print(
        "Two distinct eight-record groups and seven pazopanib-only records confirmed;",
        len(checks),
        "checks",
    )


if __name__ == "__main__":
    main()
