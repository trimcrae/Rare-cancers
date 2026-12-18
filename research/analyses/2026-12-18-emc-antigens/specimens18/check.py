"""Offline replay. Bar, Sankey and flowchart counts transcribed visually."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as E
from zipfile import ZipFile

here = Path(__file__).resolve().parent
ids = [
    "35722640",
    "30809375",
    "42449767",
    "42194972",
    "41906255",
    "42058762",
    "40939238",
    "36164527",
    "22034177",
    "22408686",
    "42661400",
    "23112466",
    "22919424",
]
manifest = json.loads((here / "sources.json").read_text())
emc = "extraskeletal myxoid chondrosarcoma"


def text(e):
    return " ".join("".join(e.itertext()).split())


def csvfile(name, header):
    with (here / (name + ".csv")).open() as f:
        rows = csv.DictReader(f)
        assert rows.fieldnames == header.split()
        rows = list(rows)
    assert rows and all(None not in x and all(x.values()) for x in rows)
    return rows


def counts(seq):
    return [int(x.split()[0]) for x in seq]


def table(root, n):
    return [
        [text(y) for y in x] for x in root.findall(".//table-wrap")[n - 1].iter("tr")
    ]


def words(f):
    with ZipFile(f) as z:
        r = E.fromstring(z.read("word/document.xml"))
    return [
        [[text(y) for y in x.findall("{*}tc")] for x in tab.findall("{*}tr")]
        for tab in r.iterfind(".//{*}tbl")
    ]


def samples(f):
    with ZipFile(f) as z:
        strings = [text(e) for e in E.fromstring(z.read("xl/sharedStrings.xml"))]
        for row in E.fromstring(z.read("xl/worksheets/sheet1.xml")).iterfind(
            ".//{*}row"
        ):
            if row.get("r") == "1":
                continue
            cells = {}
            for c in row.findall("{*}c"):
                x = c.findtext("{*}v")
                if x:
                    cells[c.get("r")[0]] = strings[int(x)] if c.get("t") == "s" else x
            for names in ["ABCDEFG", "IJKLMNO"]:
                if cells.get(names[1]):
                    yield [cells.get(ch) for ch in names]


def verify(raw):
    for name, r in manifest["items"].items():
        b = (raw / name).read_bytes()
        assert hashlib.sha256(b).hexdigest() == r["sha256"] and len(b) == r["bytes"], (
            name
        )
        assert r["status"] == 200 and r["checked"] and r["url"].startswith("https://")
    data = {}
    for p in E.parse(raw / "pm").iter("PubmedArticle"):
        keys = {
            x.get("IdType"): x.text
            for x in p.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        uid = keys["pubmed"]
        i = ids.index(uid) + 1
        root = E.parse(raw / keys["pmc"])
        data[i] = root.getroot()
        doi = manifest["identifiers"][uid]["doi"]
        assert (
            keys["doi"].lower()
            == doi
            == root.findtext('.//article-id[@pub-id-type="doi"]').lower()
        )
        assert root.findtext('.//article-id[@pub-id-type="pmid"]') == uid
        assert not p.findall(".//CommentsCorrections") and not root.findall(
            ".//related-article"
        )
        assert (
            json.loads((raw / f"{i}_cr").read_text())["message"]["total-results"] == 0
        )
        if i != 9:
            assert (raw / f"pdf{i}").read_bytes().startswith(b"%PDF")
        for e in root.iter():
            if e.tag in {
                "graphic",
                "media",
                "supplementary-material",
                "inline-graphic",
            }:
                name = e.get("{http://www.w3.org/1999/xlink}href")
                if name:
                    assert f"{i}_{name}" in manifest["items"]
    assert len(data) == 13
    ref = {}
    for k in ["refs", "r2", "ref3", "ref4"]:
        for a in E.parse(raw / k).iter("PubmedArticle"):
            ref[a.findtext(".//PMID")] = text(a.find(".//Article"))
    assert "39-year-old" in text(data[1].findall(".//fig")[7])
    assert (
        "39-year-old"
        in json.loads((raw / "jugularcr").read_text())["message"]["abstract"]
    )
    assert (
        "63-year-old" in ref["15581026"]
        and "41/44" in ref["41074947"]
        and "14/14" in ref["39256245"]
    )
    a = list(samples(next(raw.glob("2_*MOESM1*xlsx"))))
    assert len(a) == len({r[0] for r in a}) == 228
    assert sum(r[1] not in ("PDS", "AFX") for r in a) == 196
    assert sum(r[1] not in ("PDS", "AFX", "cSCC", "BCC", "Mel") for r in a) == 156
    assert Counter(r[6] for r in a if r[1] == "AFX") == {"450k": 2, "EPIC": 15}
    b = [r for r in a if r[1] == "EMCS"]
    assert len(b) == 9 and all(r[2] == "P" and r[-1] == "450k" for r in b)
    assert (
        Counter(r[4] for r in b) == {"m": 5, "f": 4}
        and sum(r[5] == "U" for r in b) == 2
    )
    assert "0/18" in text(data[3])
    ctrl = table(E.parse(raw / "PMC4567944"), 2)
    assert ["Chondrosarcoma, extraskeletal myxoid", "0/18", ""] in ctrl
    assert "0/11" in ref["23097005"]
    assert "NR4A3-rearranged" in text(data[4])
    assert "10 extraskeletal myxoid" in ref["21415703"]
    assert all(
        emc not in text(E.fromstring(ZipFile(f).read("word/document.xml"))).lower()
        for f in raw.glob("5_*.docx")
    )
    assert (
        "EWSR1-CREB1" in ref["29924341"]
        and "None of the cases showed rearrangement" in ref["29924341"]
    )
    assert "the 2 cases" in text(data[6])
    seven(data[7], raw)
    eight(data[8])
    rows = table(data[9], 1)[2:-1]
    assert [sum(int(x[n].replace("-", "0")) for x in rows) for n in [-3, -2, -1]] == [
        74,
        13,
        87,
    ]
    assert sum(int(x[-1]) for x in rows if x[-4] != "-") == 46
    assert [x[1:] for x in rows if x[0].lower() == emc] == [["EWS-CHN", "2", "-", "2"]]
    for f in raw.glob("9_N*"):
        assert b"Preparing to download" in f.read_bytes()
    assert "SNF mutations" in text(data[10]) and "4 EMCS" in ref["18580682"]
    eleven(data[11])
    assert (
        "evident cytoplasm" in text(data[12])
        and "scant, pale cytoplasm" in ref["30353688"]
    )
    assert "extra-skeletal myxoid chondrosarcoma" in text(data[13])
    print(
        "Verified cached source bytes, notices, article identities, supplements and result anchors."
    )


def seven(r, raw):
    a = words(raw / "7_mmc5.docx")[0][1:]
    assert len(a) == 102 and sum(counts(x[-1] for x in a)) == 694
    assert a[23][1].lower() == emc and a[23][-1] == "7 (1)"
    assert round(700 / 694, 1) == 1
    assert {
        x[-1] for t in words(raw / "7_mmc6.docx") for x in t if "NR4A3" in x[-1]
    } == {"EWSR1-NR4A3", "TFG-NR4A3", "TAF15-NR4A3"}
    t = table(r, 1)
    assert sum(counts(x[1] for x in t[3:6])) == 692
    assert sum(counts(x[1] for x in t[-4:])) == 694
    changes = table(r, 2)[2:]
    assert len(changes) == 58 and sum(counts(x[2] for x in changes)) == 62
    assert {x[0] for x in changes if x[1].lower() == emc} == {
        "Myxofibrosarcoma",
        "Sarcoma NOS",
    }
    for j in [0, 1]:
        assert sum(int(x[2].split()[0]) for x in changes if x[j] == "Melanoma") == 1
    for name, n, m, pc in [
        ("Myxofibrosarcoma", 5, 31, 16),
        ("Undifferentiated spindle cell sarcoma", 9, 26, 35),
    ]:
        assert sum(int(x[2].split()[0]) for x in changes if x[0] == name) == n
        assert round(100 * n / m) == pc
    assert "(B) fusions, and (C) amplifications" in text(r)
    assert "NR4A3 (4 tumors)" in text(r)
    durations = [float(x[-1]) for x in table(r, 3)[1:]]
    assert (
        len(durations) == 17
        and sum(x > 6 for x in durations) == 3
        and sum(x >= 6 for x in durations) == 5
    )
    assert (
        "longer than 6 months" in text(r)
        and "24 cases" in text(r)
        and "8 out of 694" in text(r)
    )


def eight(r):
    t = table(r, 2)
    probes = counts(
        x[1]
        for x in t
        if x[0] in ["EWSR1", "SS18", "MDM2", "FOXO1", "EWSR1/SS18", "MDM2/SS18"]
    )
    assert sum(probes) == 215 and sum(probes) + sum(probes[-2:]) == 230
    assert "226 FISH tests" in text(r) and "one " + emc in text(r)
    assert [counts(x[1:4]) for x in table(r, 4)[1:3]] == [[80, 6, 86], [55, 60, 115]]
    assert "0.760" in text(r)
    assert "0,615" in text(r) and "35 cases" in text(r)


def eleven(r):
    rom = table(r, 2)[1:]
    assert [sum(counts(x[j] for x in rom)) for j in [1, 2, 3]] == [169, 196, 366]
    assert rom[-1][1:4] == ["3", "155", "159"]
    rows = table(r, 3)
    assert counts(rows[-1][1:]) == [503, 378, 29, 9, 10, 15, 45, 17]
    c = Counter()
    for n in [4, 5]:
        for x in table(r, n)[2:]:
            c.update([x[len(x) // 2 - 1], x[-1]])
            if x[1].lower() == emc:
                assert (
                    x[3] == "F"
                    and "restrained atypia" in x[2]
                    and x[5] == "Leiomyosarcoma"
                )
    assert c["F"] == 45 and c["D"] == 9 and c["E"] == 16 and c["C"] == 9
    assert all(
        x in text(r) for x in ["1449", "89%", "88%", emc.capitalize(), "23/90", "8/37"]
    )


def replay():
    # Plotted Fig 2C. Count labeled bars only. The final NA has no number.
    bars = [24, 15, 13, 7, 6, 5, 5, 4, 4, 4] + [3] * 7 + [2] * 13 + [1] * 45
    assert sum(bars) == 179 and bars[7] == 4 and bars[29] == 2
    assert sum([24, 6, 4, 3, 2, 2, 2, 2, 1, 1, 1, 1, 1]) == 50
    assert 269 + 179 + 71 == 519 and round(519 / 331, 2) == 1.57
    assert 563 + 124 == 687 and round(6200 / 694, 1) == 8.9
    assert [round(100 * x / 694, 1) for x in [17, 18, 135, 136]] == [
        2.4,
        2.6,
        19.5,
        19.6,
    ]
    assert [round(100 * x / y, 1) for x, y in [(45, 136), (51, 136), (21, 135)]] == [
        33.1,
        37.5,
        15.6,
    ]
    assert 363 + 167 + 24 + 136 + 4 == 694
    assert 35 + 3 + 29 + 6 == 73 and round(3500 / 63) == 56

    def binary(tp, fn, tn, fp):
        ratios = [tp / (tp + fn), tn / (tn + fp), tp / (tp + fp), tn / (tn + fn)]
        return [round(100 * x) for x in ratios], round(sum(ratios[:2]) / 2, 3)

    assert binary(80, 55, 60, 6) == ([59, 91, 93, 52], 0.751)
    assert round(14000 / 201) == 70
    assert binary(86, 9, 106, 0) == ([91, 100, 100, 92], 0.953)
    assert binary(89, 6, 60, 46) == ([94, 57, 66, 91], 0.751)
    expected = (9 * 8 + 1 * 2) / 100
    assert round((0.9 - expected) / (1 - expected), 3) == 0.615
    assert 1449 - 959 == 490 and 1449 - 503 == 946
    assert 366 + 137 == 503 and 503 - 378 == 125 != 90 + 37
    assert binary(164, 20, 148, 11)[0] == [89, 93, 94, 88]
    assert binary(68, 10, 48, 0)[0] == [87, 100, 100, 83]
    assert round(100 * (164 + 148 + 68 + 48) / 503) == 85 and round(14800 / 169) == 88
    assert [round(15500 / x) for x in [159, 158]] == [97, 98]
    assert 165 + 54 == 219 and 197 + 82 == 279
    assert [round(100 * (503 - x) / 503) for x in [17, 18]] == [97, 96]


def main():
    checks = csvfile(
        "checks",
        "id report stream domain locator reported test status reader_guidance root",
    )
    cov = csvfile("coverage", "record area locator assessment outcome")
    links = csvfile("passages", "direction source locator claim comparison use url")
    assert len(checks) == 58 and len(cov) == 123
    assert {x["report"] for x in checks} == {
        manifest["identifiers"][i]["doi"] for i in ids
    }
    assert all(
        x["id"] == f"specimens18-{i:02}"
        and x["root"].startswith("specimens18-")
        and x["stream"] in ["primary", "secondary", "mixed_context"]
        and x["status"]
        in ["compatible", "conditional", "unresolved", "conflict_as_printed"]
        for i, x in enumerate(checks, 1)
    )
    assert all(x["outcome"] in ["Checked", "Unresolved", "Not applicable"] for x in cov)
    for uid in ids:
        assert {x["area"] for x in cov if x["record"] == "PMID:" + uid} == {
            "text",
            "results",
            "tables",
            "figures",
            "supplements",
            "linked sources",
        }
    assert all(x["source"] in manifest["identifiers"] for x in links)
    assert all(
        re.fullmatch("[0-9a-f]{64}", v["sha256"]) for v in manifest["items"].values()
    )
    replay()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print("58 provisional checks, 13 reports. Human verification pending.")


if __name__ == "__main__":
    main()
