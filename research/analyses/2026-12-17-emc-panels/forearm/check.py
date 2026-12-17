"""Offline audit of published comparisons. Pass a receipt-keyed directory for source tests."""

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REG = json.loads((HERE / "sources.json").read_text(encoding="utf8"))
REPORTS = {
    "DOI:10.15106/j00764.2011288556",
    "DOI:10.15106/j00764.2006040974",
    "DOI:10.11359/cjaost.105.0.268.0",
    "10.5035/nishiseisai.69.26",
    "PMID:41634171",
}


def rows(key, header):
    with (HERE / (key + ".csv")).open(encoding="utf8", newline="") as fh:
        rd = csv.DictReader(fh)
        assert rd.fieldnames == header.split()
        rs = list(rd)
    assert all(None not in r and None not in r.values() for r in rs)
    return rs


def km(times, ev, skip=()):
    # Illustrative endpoint times only. Include ties in risk sets, censor at last observation.
    assert not set(skip) & set(ev)
    assert all(0 < val <= times[idx - 1] for idx, val in ev.items())
    exits = [ev.get(i, t) for i, t in enumerate(times, 1) if i not in skip]
    return math.prod(
        1 - count / sum(v >= time for v in exits)
        for time, count in Counter(ev.values()).items()
        if time <= 60
    )


def mie():
    # p513, Table 1, transcribed by row in print order. M = marginal, A = additional wide.
    age = [79, 39, 38, 72, 48, 71, 59, 68, 86, 89, 66]
    sex = "FMFFMFFMMMM"
    size = [8, 4, 5, 5, 6, 6, 3, 8, 13, 8, 4]
    tx = "WAMAWWMWMRM"
    assert len(tx) == len(age) == len(sex) == len(size) == 11
    assert sum(age) == 715 and sex.count("M") == 6 and sum(size) == 70
    assert tx.count("A") == 2 and tx.count("W") == tx.count("M") == 4 and tx[9] == "R"
    assert [i for i, s in enumerate(tx, 1) if s == "M"] == [3, 7, 9, 11]
    outcome = [
        "CDF",
        "NED",
        "DOD",
        "CDF",
        "CDF",
        "DOD",
        "CDF",
        "AWD",
        "DOD",
        "DOOC",
        "AWD",
    ]
    codes = ["CDF", "NED", "AWD", "DOD", "DOOC"]
    assert [outcome.count(k) for k in codes] == [4, 1, 2, 3, 1]
    assert sum([4, 3, 2, 3, 1]) == 13
    local, spread, lung = {2, 3, 9}, {2, 3, 6, 8, 11}, {2, 3, 8, 11}
    assert lung < spread and len(local | spread) == 6
    assert sorted(outcome[i - 1] for i in lung) == ["AWD", "AWD", "DOD", "NED"]
    months = [28, 126, 79, 82, 80, 7, 60, 64, 7, 10, 12]
    assert sum(months) == 555 and (sum(months) - months[9]) / 10 == 54.5
    deaths = {
        i: months[i - 1] for i, c in enumerate(outcome, 1) if c in ("DOD", "DOOC")
    }
    cancer = {i: v for i, v in deaths.items() if outcome[i - 1] == "DOD"}
    assert [
        round(100 * v, 1)
        for v in [km(months, deaths), km(months, cancer), km(months, cancer, [10])]
    ] == [72.7, 81.8, 80]
    # Counterexamples only, not imputed events. Assume row 2 already had pulmonary disease.
    loc = {2: 36, 3: 36, 9: 4}
    dfs = {3: 36, 8: 36, 11: 11, 6: 4, 9: 4}
    assert set(dfs) == (local | spread) - {2}
    assert set(loc) == local
    assert round(100 * km(months, loc), 2) == 60.61
    assert round(100 * km(months, dfs, [2]), 2) == 41.14
    assert 3 * 12 + 1 - 4 == 33


def rfa():
    assert 77 + 3 + 2 + 1 + 1 == 84 and 14 - 3 - 2 - 1 - 1 == 7
    assert 18 + 34 == 16 + 16 + 11 + 9 == 27 + 25 == 52
    assert (16 + 16, 11 + 9) != (18, 34)
    assert 49 - 22 == 27 and 3 + 22 == 25
    previous, shared, current = 63, 59, 209
    assert 52 + 20 - 18 == 54 and shared < previous < current
    assert 14 + 36 + 1 + 1 == 52 and 11 + 5 + 1 + 4 == 21 and 4 + 21 + 1 + 1 == 27
    assert [a + b for a, b in zip([27, 13, 6, 3, 1], [25, 2, 0, 0, 0])] == [
        52,
        15,
        6,
        3,
        1,
    ]
    assert int(27 * 2.5) + int(25 * 6.5) < 52 * 4.5
    assert max(7, 17) < 20 and max(35, 33) < 40
    lo, hi = 0.9626, 0.9955
    mid = math.sqrt(lo * hi)
    se = math.log(hi / lo) / 3.92
    assert (
        0.7989 < lo
        and round(mid, 4) == 0.9789
        and round(math.erfc(abs(math.log(mid) / se) / math.sqrt(2)), 3) == 0.013
    )
    for lo, value, hi in ((0.9639, 0.981, 0.9984), (1.603, 3.217, 6.456)):
        assert lo < value < hi
    assert [round(26600 / n) for n in (342, 324)] == [78, 82]
    assert round(3000 / 266) == 11 and 10 + 20 == 30 and 28 + 235 == 263
    assert (
        round(13700 / 209, 2) == 65.55
        and round(7500 / 137, 1) == 54.7
        and round(7500 / 209) == 36
    )
    drainage = 76
    assert drainage + 1 + 1 == 78 and drainage > 52
    assert 11 + 7 + 5 + 5 + 4 + 3 + 3 + 2 + 2 + 2 + 4 == 48
    assert 23 + 22 + 12 + 8 + 7 + 4 + 4 + 12 == 92


def source(root, links):
    def read(key):
        return (root / key).read_text(encoding="utf8")

    def get(key):
        return json.loads(read(key))

    def xml(key):
        return ET.parse(root / key)

    def pdf(key):
        return re.sub(
            r"\s+",
            "",
            subprocess.check_output(
                ["pdftotext", "-layout", str(root / key), "-"]
            ).decode(),
        )

    for key, info in REG["items"].items():
        if "sha256" in info:
            assert (
                hashlib.sha256((root / key).read_bytes()).hexdigest() == info["sha256"]
            ), key
        else:
            assert info.get("error")
    js = get("searchCi")
    assert int(js["opensearch:totalResults"]) == len(js["items"]) == len(links)
    for x, r in zip(js["items"], links):
        assert x["@id"] == r["source"] and x["title"] == r["title"]
        assert [
            k["@value"].lower()
            for k in x.get("dc:identifier", [])
            if k["@type"] == "cir:DOI"
        ] == ([r["doi"]] if r["doi"] else [])
    assert {v.text.lower() for v in xml("jstage").findall(".//{*}doi")} <= {
        r["doi"] for r in links
    }
    ndl = xml("nomen").findall(".//item")
    assert len(ndl) == 15 and all(
        z.findtext("link").split("-I")[-1] in {r["crid"] for r in links} | {"032316677"}
        for z in ndl
    )
    assert ndl[8].findtext("title") == links[61]["title"]
    for i, j in [(1, 2), (3, 4), (41, 62)]:
        assert all(
            js["items"][i - 1].get(k) == js["items"][j - 1].get(k)
            for k in [
                "dc:creator",
                "prism:volume",
                "prism:publicationName",
                "prism:startingPage",
                "prism:endingPage",
            ]
        )
    a, b = get("qci19")["items"]
    assert (
        a["title"] == b["title"]
        and len(set(a["dc:creator"]) & set(b["dc:creator"])) == 4
    )
    assert b["prism:startingPage"] == "S1151"
    for key, th, art, when in [
        ("qci25", 1, 2, "2004-03-25"),
        ("qci55", 0, 1, "2006-03-23"),
    ]:
        v = get(key)["items"]
        assert v[th]["dc:date"] == when and v[th]["title"] == v[art]["title"]
        assert v[th]["dc:creator"][0].replace(",", "") == v[art]["dc:creator"][0]
        assert v[th]["dc:type"] == "Dissertation" and v[art]["dc:type"] == "Article"
    for k in ("oc22", "oc23", "oc40", "oc68"):
        assert not get(k)
    for k in ("cor22", "cor23", "cor2_40", "cor2_68", "rfa_update"):
        assert get(k)["message"]["total-results"] == 0
    assert "02992-6" in get("rfa_oc")[0]["citing"] and "41721153" in read("pm_sib")
    assert all(
        x in read("doi8")
        for x in [
            "no evidence of diseaseが3例",
            "82.1%",
            "61%",
            "41%",
            "男6例",
            "3例は現在も全例生存",
        ]
    )
    assert all(x in read("doi49") for x in ["術後4ヵ月", "3年1ヵ月", "呼吸不全"])
    for k in ("doi8img", "doi49img"):
        assert (root / k).read_bytes().startswith(b"\x89PNG")
    for k in ("ci_doi22", "ci_doi23"):
        assert "電子付録 (0)" in read(k) and "被引用文献 (0)" in read(k)
    assert all(
        x in read("ci_doi23")
        for x in ["EWS-CHN", "42×50mm", "局所再発を認めず", "ADMとIFO", "2-D-O-8"]
    )
    n = pdf("ciPDF22")
    assert all(
        x in n
        for x in [
            "4534",
            "4563",
            "EWSR1",
            "NR4A3",
            "Grade3",
            "エリブリン",
            "転移病変はSD",
            "両側多発肺転移",
        ]
    )
    assert {
        a.findtext(".//PMID"): a.findtext(".//MedlinePgn")
        for a in xml("pm22").iter("PubmedArticle")
    } == {
        "15998372": "453-63",
        "12599237": "1285-92",
        "10366145": "636-50",
        "10955458": "900-8",
        "8847071": "381-2",
    }
    entries = {
        a.findtext(".//PMID"): "".join(a.itertext())
        for a in xml("pmnadrefs").iter("PubmedArticle")
    }
    assert len(entries) == 29 and set(entries) == set(
        get("pmnad")["esearchresult"]["idlist"]
    )
    assert (
        "clavicular periosteum" in entries["16786132"]
        and "63 RF sessions" in entries["19514086"]
    )
    f = pdf("rfa_pdf")
    assert all(
        x in f
        for x in [
            "77osteosarcomas",
            "0.7989",
            "0.9626",
            "0.9955",
            "137of209",
            "76patients",
            "324lungmetastases",
            "342tumors",
            "59sessions",
            "235tumors",
        ]
    )
    s = "".join(xml("PMC13017976s").getroot().itertext())
    assert "myxoid" not in s.lower() and "3 extraskeletal chondrosarcomas" in s
    assert "extraskeletal chondrosarcoma, n=3" in "".join(
        xml("PMC5293497s").getroot().itertext()
    )
    assert "4 extra-skeletal chondrosarcoma" in "".join(
        xml("PMC8590959s").getroot().itertext()
    )
    print(
        "Receipts and public sources checked. Re-read first-page images and figures manually."
    )


def main():
    a = rows(
        "checks",
        "id report stream domain locator reported test status reader_guidance root",
    )
    b = rows("coverage", "record area locator assessment outcome")
    l = rows("links", "rank crid source title year doi record basis")
    assert (
        len(l) == 78
        and len({r["record"] for r in l}) == 70
        and sum(r["basis"] == "new" for r in l) == 10
    )
    assert {x["report"] for x in a} == {i.removeprefix("DOI:").lower() for i in REPORTS}
    assert len(a) == 35 and len(b) == 40
    for n, x in enumerate(a, 1):
        assert x["id"] == f"forearm-{n:02d}" and x["root"].startswith("forearm-")
        assert x["status"] in {
            "compatible",
            "conditional",
            "conflict_as_printed",
            "unresolved",
        }
        assert (x["stream"] == "mixed_context") == x["report"].startswith("pmid:")
    for r in REPORTS:
        assert {x["area"] for x in b if x["record"] == r} == {
            "text",
            "figures",
            "tables",
            "results",
            "supplements",
            "linked sources",
        }
    assert {x["outcome"] for x in b} == {"Checked", "Not applicable", "Unresolved"}
    passages = rows("passages", "record file locator assessment")
    assert len(passages) == 11
    for p in passages:
        assert p["record"].removeprefix("PMID:") in REG["identifiers"]
        assert REG["items"][p["file"]]["sha256"]
    mie()
    rfa()
    if len(sys.argv) > 1:
        source(Path(sys.argv[1]), l)
    print("Japanese search links, report checks, coverage and arithmetic verified.")


if __name__ == "__main__":
    main()
