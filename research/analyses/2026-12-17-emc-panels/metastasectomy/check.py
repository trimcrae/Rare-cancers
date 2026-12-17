"""Replay the public-report comparisons offline or check a downloaded source directory."""

import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
W = "10.5603/ocp.108816"
S = "pmid:42781245"


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as f:
        out = list(csv.DictReader(f))
    assert all(all(r.values()) and None not in r for r in out)
    return out


def months(start, end):
    def index(x):
        y, m = divmod(x, 100)
        assert 1 <= m <= 12
        return 12 * y + m

    return index(end) - index(start)


def quantities():
    # Use operation to operation or documented scan. No imputation of detection dates.
    lung_a = [202311]
    lung_b = [201404, 201412, 201710]
    wall_b_ct = 201901
    assert len(lung_a + lung_b) == 4 and 4 + 1 == 5
    assert [
        months(202204, 202309),
        months(lung_a[0], 202402),
        months(202402, 202406),
    ] == [17, 3, 4]
    assert months(201403, lung_b[0]) == 1
    assert [months(a, b) for a, b in zip(lung_b, lung_b[1:] + [wall_b_ct])] == [
        8,
        34,
        15,
    ]
    assert months(lung_b[-1], 201804) == 6  # local
    assert months(202112, 202203) == 3 and months(202206, 202211) == 5
    assert months(202206, 202209) == 3
    margin_mm = 0.2
    assert 5 * 5 == 25 and 0 < margin_mm < 1
    assert [5 * dose for dose in [12, 100]] == [60, 500]
    assert 220 / 20 == 11 and 75 * 6 == 450 and round(220 / 450, 3) == 0.489
    ef = 46
    assert 41 <= ef <= 49 and ef < 50
    assert [
        round(100 * a / b)
        for a, b in [(221, 226), (226, 2625), (13, 41), (12, 13), (35, 76), (23, 34)]
    ] == [98, 9, 32, 92, 46, 68]
    assert 23 + 10 + 1 == 34 and 34 + 8 == 42
    assert 55 + 19 + 56 == 130
    assert (min([64, 42, 45, 79.5, 33.2, 41, 37]), min([18, 22])) == (33.2, 18)
    assert (
        min([20, 19, 10, 27, 13.4, 6.8, 20]),
        max([20, 19, 10, 27, 13.4, 6.8, 20]),
    ) == (6.8, 27)
    assert [round(a - b, 1) for a, b in zip([1.3, 12, 12], [2.1, 9.5, 16.5])] == [
        -0.8,
        2.5,
        -4.5,
    ]
    assert [round(100 * 4 / 12), round(100 * 13 / 14)] == [33, 93]
    assert [100 - 58, 100 - 7] == [42, 93] and 100 / 12 > 7.5
    assert [
        round(100 * x)
        for x in (Fraction(17, 23), Fraction(12, 23) * Fraction(8, 9) * Fraction(6, 7))
    ] == [74, 40]


class Data(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = []

    def handle_data(self, s):
        self.values.append(s)


def txt(node):
    return " ".join("".join(node.itertext()).split())


def rawcheck(root, items):
    def file(k):
        return root / k

    def as_json(k):
        return json.loads(file(k).read_bytes())

    def xml(k):
        return ET.parse(file(k))

    def html(k):
        parser = Data()
        parser.feed(file(k).read_text())
        return " ".join(" ".join(parser.values).split())

    def pdf(k):
        s = subprocess.check_output(["pdftotext", "-raw", str(file(k)), "-"]).decode()
        return [
            " ".join(x.replace("-\n", "").split()) for x in s.split("\f") if x.strip()
        ]

    for k, v in items.items():
        if v.get("sha256"):
            assert hashlib.sha256(file(k).read_bytes()).hexdigest() == v["sha256"], k
    wp = pdf("waz")
    assert len(wp) == 8
    for n, terms in {
        1: ["5 metastasectomies", "6 and 34 months", "24 months"],
        2: ["35–%", "12.5 months", "5.2 months"],
        3: [
            "April 2022",
            "0.2 mm",
            "9 nodules",
            "February 2024",
            "35–40%",
            "outcomes are unknown",
            "April 2014",
            "December 2014",
            "October 2017",
            "April 2018",
            "January 2019",
            "December 2021",
            "March 2022",
        ],
        4: ["June 2022", "three full cycles", "November 2022", "46%", "HFpEF"],
        5: [
            "33.2 to 79.5",
            "220 mg",
            "was withheld",
            "therapy was switched",
            "primary driver",
            "58% versus 7%",
        ],
        6: ["Supplementary material"],
        7: ["2006", "52(1)", "Interaction of Chemotherapy"],
    }.items():
        for term in terms:
            assert term in wp[n - 1], (n, term)
    pol = pdf("polpdf")
    assert "EWS-CHN(NR4A3)" in pol[4] and "referencyjnego" in pol[3]
    rr = xml("PMC13598529")
    assert len(pdf("radpdf")) == 7
    assert len(list(rr.iter("fig"))) == 4 and len(list(rr.iter("ref"))) == 7
    assert not list(rr.iter("table-wrap")) and not list(
        rr.iter("supplementary-material")
    )
    assert [
        x.text.split("/")[-1]
        for x in xml("list").iter()
        if x.tag.endswith("Key") and x.text.endswith(".webp")
    ] == [f"gr{i}.webp" for i in range(1, 5)]
    for f, a in zip(rr.iter("fig"), ["CT-scan", "H&E", "MRI", "X-ray"]):
        assert a in txt(f.find("caption"))
    for phrase in (
        "thoracoabdominal",
        "13×11,2×9,2",
        "18 cm",
        "almost all",
        "3-6 months",
        "no long-term",
    ):
        assert phrase in txt(rr.find(".//body")), phrase
    assert (
        len(
            [
                q
                for q in rr.iter("xref")
                if q.get("rid") == list(rr.iter("ref"))[-1].get("id")
            ]
        )
        == 2
    )
    pub = {
        x.findtext(".//PMID"): x
        for k in (
            "refs",
            "extra",
            "radextra",
            "drespub",
            "genepm",
            "dapapm",
            "nev",
            "cohospm",
        )
        for x in xml(k).iter("PubmedArticle")
    }
    for p, terms in {
        "31134646": ["22, 18, 8, and 5", "19 (15%)"],
        "10366145": ["35 (46%) of 76"],
        "35437939": ["41-49%"],
        "25948538": ["2625", "n=221", "n=226"],
        "24508382": ["23 yielded", "10 for TAF15", "1 for TCF12"],
        "36376703": ["19 cases", "7 tumors"],
        "31331701": ["26 patients", "23 met", "22 patients"],
    }.items():
        for t in terms:
            assert t in txt(pub[p].find(".//Abstract")), (p, t)
    assert pub["6850545"].findtext(".//PubDate/Year") == "1983"
    assert as_json("coc")["message"]["published"]["date-parts"][0][:2] == [1983, 7]
    assert "New LVEF reduction by ≥10" in html("icpmc")
    g = html("gnt2")
    for t in ("free 12 4 58%", "affected 14 13 7%", "Local recurrence-free survival"):
        assert t in g, t
    table = list(xml("PMC8107546").iter("table-wrap"))[1]
    for s in ("55): 22", "19): 18", "79.5", "33.2", "8.6%", "6.8"):
        assert s in txt(table), s
    lung = next(xml("PMC4110079").iter("table-wrap"))
    times = [txt(list(r)[6]) for r in list(lung.iter("tr"))[1:]]
    assert len(times) == 13 and times.count("0") == 5
    for k, s in [
        ("PMC7771031", "HR 3.9"),
        ("PMC2779719", "82%, 65%, and 58%"),
        ("PMC4946242", "13.0SD"),
        ("PMC4946242", "7.4SD"),
        ("PMC8019325", "LVEF <40%"),
        ("PMC11520218", "450 mg/m2"),
    ]:
        assert s in txt(xml(k).find(".//body")), (k, s)
    assert not as_json("ctg")["hasResults"]
    for k in ["updates", "radupd"]:
        assert as_json(k)["message"]["total-results"] == 0
    assert (
        as_json("sem")["data"][0]["citingPaper"]["externalIds"]["PubMed"] == "42781245"
    )
    assert (
        as_json("oacites")["meta"]["count"] == 1
        and as_json("radforward")["meta"]["count"] == 0
    )
    assert (
        not as_json("radsem")["data"] and not as_json("cites") and not as_json("radoc")
    )
    print("Source hashes and selected public passages verified")


def main():
    c = rows("checks")
    assert [r["id"] for r in c] == [f"OCPMA-{i:02}" for i in range(1, 76)]
    assert {r["report"] for r in c} == {W, S}
    assert {r["status"] for r in c} == {
        "compatible",
        "conditional",
        "unresolved",
        "conflict_as_printed",
    }
    items = json.loads((HERE / "sources.json").read_text())["items"]
    refs = rows("references")
    assert all(items[r["key"]].get("sha256") for r in refs)
    for report, n in [(W, 67), (S, 7)]:
        assert [
            int(r["reference"])
            for r in refs
            if r["report"] == report and r["reference"].isdigit()
        ] == list(range(1, n + 1))
        a = [r["area"] for r in rows("coverage") if r["record"].lower() == report]
        assert set(a) == {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        }
        assert a.count("figures") == (2 if report == W else 4)
    quantities()
    print(
        "75 checks, 74 numbered citations, 8 additional comparisons and both report coverage maps verified"
    )
    if len(sys.argv) > 1:
        rawcheck(Path(sys.argv[1]), items)


if __name__ == "__main__":
    main()
