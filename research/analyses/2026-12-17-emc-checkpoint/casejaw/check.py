"""Recompute public aggregates and optionally verify the external receipts."""

import csv
import json
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTICE = "10.1259/dmfr.20139005"


def rows(f):
    with (HERE / f).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def record(k):
    return "PMC3578238" if k == NOTICE else k.replace("pmid:", "PMID:")


def compact(s):
    return re.sub(r"\s+", "", s).lower()


def expect(text, *terms):
    for t in terms:
        assert compact(t) in compact(text), t


def scan(a, b):
    """Verify the 13 rows in the two public tables. Last 8 or 9 fields omit spanning headings."""
    assert len(a) == len(b) == 13
    for i, (h, k) in enumerate(zip(a, b, strict=True), start=1):
        assert h[0] == k[0] == str(i)
    assert [i + 1 for i, z in enumerate(a) if z[4] == "–"] == [2, 4]
    assert [i + 1 for i, z in enumerate(b) if z[6] == "–"] == [2, 7, 9]
    assert all((z[-4:] == ["–"] * 4) or set(z[-4:]) <= {"Yes", "No"} for z in a)
    assert [sum(z[i] == "Yes" for z in a) for i in range(4, 8)] == [10, 8, 2, 3]
    assert [sum(z[i] == "Yes" for z in a[8:]) for i in (4, 5)] == [5, 3]
    assert round(sum(float(z[1]) for z in b), 3) == 58.5
    assert round(sum(float(z[1]) for z in b[8:]), 3) == 24.2
    assert [sum(z[3] == "Yes" for z in part) for part in (b[:8], b[8:])] == [6, 1]
    assert [z[0] for z in b if z[2] == "Ill-defined"] == ["6", "7", "8"]
    assert [z[0] for z in b if z[5] == "Destruction"] == ["6", "7", "8"]
    assert [z[0] for z in b[8:] if z[5] == "Remodeling"] == ["10"]
    assert [z[0] for z in b[8:] if z[3] == "Yes"] == ["9"]
    assert Counter(z[7] for z in b) == {"High": 8, "Slight high": 2, "–": 3}
    assert Counter(z[8] for z in b) == {
        "Homogeneous": 1,
        "Peripheral": 3,
        "Heterogeneous": 6,
        "–": 3,
    }


def verify(raw, items):
    from lxml import etree, html

    def page(k):
        return html.fromstring(
            (raw / k).read_bytes(), parser=html.HTMLParser(encoding="utf-8")
        )

    def txt(z):
        return " ".join(z.itertext())

    def pdf(k):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(raw / k), "-"]
        ).decode()

    def table(k, n):
        return [
            [txt(t).strip() for t in z.xpath("./td|./th")][-n:]
            for z in page(k).xpath("//tbody/tr")
        ]

    for k, s in items.items():
        if "sha256" in s:
            b = (raw / k).read_bytes()
            assert len(b) == s["bytes"] and sha256(b).hexdigest() == s["sha256"], k
    for k, n in [
        ("23230139", 5),
        ("27194880", 7),
        ("26904332", 8),
        ("27066425", 4),
        ("29657686", 3),
        ("27602220", 2),
        ("17923790", 4),
        ("38440485", 4),
    ]:
        assert len(page("ht" + k).xpath("//article//figure")) == n
        for i in range(1, n + 1):
            assert f"img{k}_{i}" in items
    expect(
        txt(page("nerr")),
        "incorrect digital object identifier",
        "10.1259/dmfr.20100355",
        "10.1259/dmfr/31808012",
        "published again",
    )
    assert (
        json.loads((raw / "p1").read_text())["message"]["title"]
        == json.loads((raw / "neda").read_text())["message"]["title"]
    )
    for k in items:
        if k.startswith("retryup") or k in ("uV", "up23230139"):
            assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
    assert [
        json.loads((raw / f"search{i}").read_text())["hitCount"] for i in range(4)
    ] == [30, 0, 0, 4]
    assert not json.loads((raw / "sKr1").read_text())["data"]
    assert not etree.parse(str(raw / "c270")).findall(".//LinkSetDb/Link")
    expect(txt(page("ht23230139")), "6660 cGy given in 40 fractions", "widely excised")
    expect(
        pdf("kpdf1"),
        "pre-surgical proportion",
        "post-resection dimensions",
        "about eleven months",
        "stable for about one year",
        "lasted six months",
        "eight cycles",
        "before the last cycle",
        "t(11;22)",
        "5-7 mitotic figures",
    )
    expect(pdf("kpdf2"), "6개월째", "20~30", "1.2×1.5", "grade II")
    expect(
        pdf("angpdf"),
        "102-year-old",
        "one-year follow-up",
        "stroma, but not in tumor matrix",
        "20%",
    )
    expect(
        pdf("vpdf"),
        "four months after first surgery",
        "6000",
        "30 fractions",
        "six weeks followed by six cycles",
        "three years",
        "0/2",
        "22 lymph nodes",
    )
    expect(
        txt(page("ht29657686")),
        "DFS of one year",
        "66 Gray (Gy) in 33 fractions",
        "positive for tumor",
        "5% of all head and neck malignancies",
        "EWSR1/TAF15-NR4A3",
    )
    expect(
        txt(page("ht17923790")),
        "4128/100",
        "4530/110",
        "t (9;26)",
        "t(9;22)",
        "were unavailable",
        "subtotal resection",
        "17th day",
        "pSUV = 2.7",
    )
    expect(
        txt(page("ht27066425")),
        "four cases in head and neck",
        "which he refused",
        "middle cranial fossa",
    )
    expect(
        txt(page("ht26904332")), "inadequate removal", "10 months", "intermediate grade"
    )
    expect(
        txt(page("ht27194880")),
        "pyogenic granuloma",
        "45-year-old",
        "approximately 5% of the cases",
        "palatal gingival",
    )
    expect(
        txt(page("ht27602220")),
        "December 24, 2014",
        "January 27, 2015",
        "9 months",
        "epithelial membrane antigen (EMA)",
        "EMA focally expressed",
        "58% of tumours",
        "63% of the cases",
    )
    expect(
        txt(page("ht38440485")),
        "51-year-old diabetic, hypertensive female",
        "4.1 × 2.9 × 4.5",
        "4.1 × 2.9 × 4.1",
        "30 fractions",
        "15 lymph nodes",
    )
    t = table("ht38440485", 9)
    assert len(t) == 8 and t[7][1] == "51/M" and t[0][1] == "105/F"
    assert all("surgery" in row[5].lower() for row in t)
    assert Counter(row[6] for row in t[:-1]) == {"No": 4, "RT": 2, "CTRT": 1}
    assert ["".join(re.findall(r"\d+", z[8])) for z in t[:-1]] == [
        "12",
        "15",
        "24",
        "25",
        "2",
        "26",
        "27",
    ]
    scan(table("tb1", 8), table("tb2", 9))
    expect(txt(page("art")), "90.9%", "72.7%", "4.5 cm", "10.1259/dmfr/31808012")
    for m, n in zip((3, 4, 5), (4, 6, 13), strict=True):
        expect(txt(page("fg" + str(m))), f"case {n},")
    rec = {}
    for j in ("refsm0", "refsm36", "refsm72"):
        for a in etree.parse(str(raw / j)).iter("PubmedArticle"):
            rec[a.findtext(".//MedlineCitation/PMID")] = txt(a)
    expect(
        rec["10366145"],
        "40 (48%) of 83",
        "23 (58%)",
        "35 (46%) of 76",
        "distinguish EMC from low-grade",
    )
    expect(rec["18951519"], "82%, 65%, and 58%")
    expect(
        rec["24703573"],
        "six patients",
        "two were stable, two progressed",
        "refractory cases carried the alternative TAF15",
    )
    expect(rec["31765367"], "undifferentiated myxoid and dedifferentiated")
    expect(rec["16475145"], "none of the lesions", "seven chondrosarcomas")
    expect(rec["9781944"], "7 of 9 EMC", "0 of 6 SMC")


def main():
    d = json.loads((HERE / "sources.json").read_text())
    a = rows("checks.csv")
    b = rows("coverage.csv")
    links = rows("linked.csv")
    cites = rows("passages.csv")
    assert [len(x) for x in (a, b, links, cites)] == [46, 79, 129, 36]
    assert [z["id"] for z in a] == [f"casejaw-{n:02}" for n in range(1, len(a) + 1)]
    seen = {record(z["report"]) for z in a}
    assert len(seen) == 13 and seen == {z["record"] for z in b}
    assert all(all(z.values()) for z in a + b)
    assert all(
        (
            z["root"] == "neck-notice"
            if z["id"] == "casejaw-36"
            else z["root"].startswith("casejaw-")
        )
        for z in a
    )
    assert [z["report"] for z in a if z["status"] == "publicly_corrected"] == [NOTICE]
    for k in seen:
        assert {z["area"] for z in b if z["record"] == k} == {
            "text",
            "figures",
            "tables",
            "supplements",
            "linked sources",
            "results",
        }
    assert {z["record"] for z in b if z["outcome"] == "Unresolved"} == {"PMID:38108955"}
    assert len({(z["cited"], z["citing"]) for z in cites}) == len(cites)
    assert all(
        z["file"] in d["items"] and (not z["version"] or z["version"] in d["items"])
        for z in cites
    )
    assert [
        z["pmid"] for z in links if z["seed"] == "27602220" and z["num"] in ("14", "16")
    ] == ["23058004"] * 2
    assert all(x["url"].startswith("https://") for x in d["items"].values())
    assert all(z["report"].replace("pmid:", "") in d["identifiers"] for z in a)
    assert (date(2015, 1, 27) - date(2014, 12, 24)).days == 34
    assert 6660 / 100 == 66.6 and 66 / 33 == 6000 / 100 / 30 == 2 and 6 * 5 == 30
    assert 6 + 2 + 2 == 10 and 4 + 2 + 1 == 7
    assert [
        round(100 * i / j, 1) for i, j in [(10, 11), (8, 11), (8, 13), (5, 13), (6, 8)]
    ] == [90.9, 72.7, 61.5, 38.5, 75]
    assert [round(100 * i / j) for i, j in [(40, 83), (23, 40), (35, 76)]] == [
        48,
        58,
        46,
    ]
    assert (
        round(sum([5, 5, 4.2, 5, 5.7, 5, 1.4, 3, 3.5, 3.7, 3.5, 7, 6.5]) / 13, 2) == 4.5
    )
    assert round(sum([3.5, 3.7, 3.5, 7, 6.5]) * 10 / 5, 1) == 48.4
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), d["items"])
    print(
        "casejaw verified",
        len(a),
        "checks and",
        len(cites),
        "citation edges",
        "including source files" if len(sys.argv) > 1 else "offline",
    )


if __name__ == "__main__":
    main()
