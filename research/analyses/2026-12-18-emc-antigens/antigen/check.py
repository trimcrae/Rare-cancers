"""Offline arithmetic and optional source replay. Images require visual review."""

import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
SOURCES = json.loads((HERE / "sources.json").read_text())


def read(name, fields):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == fields.split()
        rows = list(reader)
    assert rows and all(None not in row and all(row.values()) for row in rows)
    return rows


def ledger():
    c = read(
        "checks",
        "id report stream domain locator reported test status reader_guidance root",
    )
    a = read("coverage", "record area locator assessment outcome")
    p = read("passages", "citing cited locator file comparison assessment")
    assert [r["id"] for r in c] == [f"antigen-{i:02}" for i in range(1, 44)]
    assert all(r["root"].startswith("antigen-") for r in c)
    assert {r["status"] for r in c} == {
        "compatible",
        "conditional",
        "unresolved",
        "conflict_as_printed",
    }
    assert {r["stream"] for r in c} == {"primary", "secondary", "mixed_context"}
    assert {r["report"] for r in c if r["status"] == "conflict_as_printed"} == {
        "pmid:42556071",
        "pmid:39156101",
    }
    assert {r["outcome"] for r in a} == {"Checked", "Unresolved", "Not applicable"}
    keys = {r["record"] for r in a}
    assert len(keys) == 18 and len(a) == 115
    assert len({r["report"] for r in c}) == 10
    assert {r["report"].upper() for r in c} <= keys
    for key in keys:
        assert {r["area"] for r in a if r["record"] == key} == {
            "text",
            "figures",
            "tables",
            "supplements",
            "linked sources",
            "results",
        }
        assert key.split(":")[1] in SOURCES["identifiers"]
    assert len(p) == 11
    for r in p:
        assert {r["file"], r["comparison"]} <= SOURCES["items"].keys()
    for r in SOURCES["items"].values():
        assert (
            r["url"].startswith("https://") and r["checked"] and len(r["sha256"]) == 64
        )
    return keys


def arithmetic():
    assert 719 + 413 == 1132 and 171 + 97 == 268
    assert round(13900 / 158) == 88 and round((139 + 18) * 100 / 201, 1) == 78.1
    assert 12 + 20 + 39 + 12 + 10 + 7 == 100
    assert [round(n * 100 / d) for n, d in [(36, 38), (34, 36), (2, 36)]] == [95, 94, 6]
    assert round(3400 / 38, 1) == 89.5
    assert (
        sum([2, 2, 1, 1, 11, 11, 7, 3, 10, 9, 2, 2, 7, 2, 2, 1, 1, 2, 8, 2, 20, 5])
        == 111
    )
    assert 350 - 111 == 239
    assert 403 + 839 == 1242 and 300 + 459 == 759
    clinical, specimens, observed = 4, 6, 2
    assert clinical == sum([0, 4, 0]) and observed <= clinical <= specimens
    age, size = 59, 13.5
    assert 53 <= age <= 70 and 12 <= size <= 17.5
    assert (1 + 17 + 2) == 24 - 1 - 3 == 20
    assert 100 / 20 == 5 and 1700 / 20 == 85
    assert round(400 / 22) == 18 and [round(100 * n / 26) for n in [9, 6, 5]] == [
        35,
        23,
        19,
    ]
    assert 33 + 27 + 4 == 64 and 33 + 27 + 3 == 63
    assert 20 - 4 - 1 - 1 == 14 and 14 - 1 - 1 == 12
    keyword_count = 185
    assert 4841 - 204 - 488 == 4149 and 195 > keyword_count > 171
    assert 1 + 30 + 1 + 3 + 2 + 2 == 39


class Table(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.field = None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows.append([])
        if tag in {"td", "th"}:
            self.field = ""

    def handle_data(self, data):
        if self.field is not None:
            self.field += data

    def handle_endtag(self, tag):
        if tag in {"td", "th"}:
            self.rows[-1].append(self.field.strip())
            self.field = None


def txt(node):
    return " ".join("".join(node.itertext()).split())


def rows(node):
    return [[txt(c) for c in row] for row in node.findall(".//tbody/tr")]


def article(raw):
    table = Table()
    table.feed((raw / "endo").read_text())
    data = [a for a in table.rows if len(a) == 10 and a[7].isdigit()]
    assert len(data) == 39
    for a in data:
        left, right, total = ([int(v or 0) for v in a[i : i + 2]] for i in (1, 4, 7))
        assert [sum(pair) for pair in zip(left, right)] == total
        assert abs(float(a[9]) - 100 * total[1] / total[0]) <= 0.05001
    assert [sum(int(a[i] or 0) for a in data) for i in (1, 2, 4, 5, 7, 8)] == [
        719,
        171,
        413,
        97,
        1132,
        268,
    ]
    assert [a[1:] for a in data if "extraskeletal myxoid" in a[0]] == [
        ["5", "0", "0.0", "", "", "", "5", "0", "0.0"]
    ]
    assert "more than 50%" in (raw / "endo2").read_text()
    assert (raw / "endoPDF").read_bytes().startswith(b"%PDF")
    he, pr = (
        txt(ET.parse(raw / k).find(".//AbstractText")) for k in ["hePub", "prPub"]
    )
    assert (
        "extraskeletal myxoid chondrosarcoma (n=12)" in he
        and "All the other neoplasms" in he
    )
    assert all(v in he for v in ("36/38", "34/36", "n=138"))
    plus = [int(n) for n in re.findall(r"\((\d+)/\d+", pr)]
    assert len(plus) == 22 and sum(plus) == 111 and sum(plus[:4]) == 6
    assert (
        "extraskeletal myxoid chondrosarcoma" in pr.split("All tested cases")[1]
        and "were negative" in pr
    )


def macrophage(raw, xml):
    t = rows(xml)
    assert t[10][:3] == ["EMC", "6", "4"]
    for b, e in [(0, 13), (13, 30)]:
        assert [sum(int(row[n]) for row in t[b + 1 : e]) for n in (1, 2)] == list(
            map(int, t[b][1:3])
        )
    assert (
        sum(int(a[1]) >= 4 for a in t[1:13] + t[14:30] if not a[0].startswith("Other"))
        == 26
    )
    with ZipFile(next(raw.glob("PMC7153829-*.zip"))) as z:
        assert sum(k.endswith(".eps") for k in z.namelist()) == 3
        emc = []
        for k in z.namelist():
            if k.endswith(".docx"):
                with ZipFile(io.BytesIO(z.read(k))) as doc:
                    tree = ET.fromstring(doc.read("word/document.xml"))
                    for r in tree.findall(".//{*}tr"):
                        cells = [txt(a) for a in r.findall("{*}tc")]
                        if cells and cells[0] == "EMC":
                            emc.append(cells)
        assert len(emc) == 2
        assert ["EMC", "3", "0", "-", "-", "3", "2", "-", "-"] in emc
        assert any(
            a[3:12]
            == ["4", "59 (53-70)", "4", "13.5 (12.0-17.5)", "0", "4", "0", "2", "2"]
            for a in emc
        )


def trials(raw):
    rom = json.loads((raw / "NCT00112463").read_text())
    assert rom["protocolSection"]["statusModule"]["overallStatus"] == "COMPLETED"
    assert (
        "Extraskeletal (myxoid) chondrosarcoma"
        in rom["protocolSection"]["eligibilityModule"]["eligibilityCriteria"]
    )
    results = rom["resultsSection"]
    f = results["participantFlowModule"]["periods"][0]
    assert [int(a["achievements"][0]["numSubjects"]) for a in f["milestones"]] == [
        40,
        1,
        39,
    ]
    d = {r["type"]: int(r["reasons"][0]["numSubjects"]) for r in f["dropWithdraws"]}
    assert sum(d.values()) == 39 and d["Toxicity"] == 3 and d["Progression"] == 30
    a = results["outcomeMeasuresModule"]["outcomeMeasures"][0]
    assert a["denoms"][0]["counts"][0]["value"] == "35"
    assert a["classes"][0]["categories"][0]["measurements"][0]["value"] == "2"
    for k, n in [
        ("00401388", 72),
        ("02066285", 96),
        ("02387125", 79),
        ("04318964", 12),
        ("03250325", 8),
    ]:
        v = json.loads((raw / ("NCT" + k)).read_text())
        assert v["protocolSection"]["designModule"]["enrollmentInfo"]["count"] == n
    s = json.loads((raw / "asco11062").read_text())["message"]["abstract"]
    assert all(v in s for v in ("20/24", "17 (75%)", "1 early death", "NCT02066285"))
    s = json.loads((raw / "link31331701").read_text())["resultList"]["result"][0][
        "abstractText"
    ]
    assert all(
        v in s
        for v in ("23 met", "22 patients", "nine [35%]", "six [23%]", "five [19%]")
    )


def replay(raw, keys):
    updates = set()
    for k, r in SOURCES["items"].items():
        file = raw / k
        assert (
            file.stat().st_size == int(r["bytes"])
            and hashlib.sha256(file.read_bytes()).hexdigest() == r["sha256"]
        ), k
        if "filter=updates:" in r["url"] and str(r["status"]) == "200":
            assert json.loads(file.read_text())["message"]["total-results"] == 0
            updates.add(r["url"].split("updates:")[1].split("&")[0].lower())
    assert updates == {SOURCES["identifiers"][k.split(":")[1]]["doi"] for k in keys}
    article(raw)
    trials(raw)
    articles = {
        k: ET.parse(raw / k) for k in SOURCES["items"] if re.fullmatch("PMC[0-9]+", k)
    }
    assert len(articles) == 15
    for tree in articles.values():
        assert "PMID:" + tree.findtext('.//article-id[@pub-id-type="pmid"]') in keys
    macrophage(raw, articles["PMC7153829"])
    t = rows(articles["PMC11327078"].findall(".//table-wrap")[-1])
    ranks = [(int(a[j]), a[j + 1], int(a[j + 2])) for j in [0, 3] for a in t]
    assert ranks[11] == (12, "Extraskeletal myxoid chondrosarcoma", 185)
    assert [a[2] for a in ranks] == sorted((a[2] for a in ranks), reverse=True)
    assert "top 25 keywords" in txt(articles["PMC11327078"].getroot())
    assert "prematurely terminated" in txt(articles["PMC13640447"].getroot())
    assert "ESMS" in txt(articles["PMC8834928"].getroot())
    t = rows(articles["PMC10439245"].find(".//table-wrap"))
    assert Counter(a[5] for a in t) == {
        "synovial sarcoma": 10,
        "myxoid liposarcoma": 1,
        "dedifferentiated liposarcoma": 1,
    }
    t = rows(articles["PMC3288075"].findall(".//table-wrap")[1])
    assert len(t) == 11 and sum("conventional" in a[1].lower() for a in t) == 9
    assert [sum(float(a[j].rstrip("%")) > 10 for a in t) for j in [3, 4, 5]] == [
        1,
        0,
        3,
    ]
    t = rows(articles["PMC3361576"])
    assert (
        len(t) == 25
        and sum(a[-2] == "1+" for a in t) == 2
        and sum(a[-1] == "Yes" for a in t) == 6
    )
    with ZipFile(next(raw.glob("PMC7714520-*.docx"))) as z:
        assert "3 other STS" in txt(ET.fromstring(z.read("word/document.xml")))


if __name__ == "__main__":
    reports = ledger()
    arithmetic()
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]), reports)
    print(
        "18 records and 43 checks verified",
        "with source replay" if len(sys.argv) > 1 else "offline",
    )
