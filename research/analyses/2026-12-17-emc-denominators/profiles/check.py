"""Replay the reporting audit from its ledgers and optionally cached public sources."""

import csv
import hashlib
import io
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
ids = [
    "32351889",
    "33799327",
    "36430703",
    "31965673",
    "23967081",
    "32825119",
    "35808975",
    "40563544",
    "34203801",
    "24714847",
    "22567356",
    "18528664",
]
keys = [
    "PMC7175964",
    "PMC7999686",
    "PMC9693140",
    "PMC7079105",
    "PMC3742753",
    "PMC7565474",
    "PMC10084007",
    "PMC12191211",
    "PMC8232650",
    "PMC4055444",
    "PMC3335514",
    "PMC2778709",
]


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def norm(e):
    return " ".join("".join(e.itertext()).split())


def workbook(path):
    # Return all cells and bold coordinates by sheet. No macro or formula evaluation.
    with zipfile.ZipFile(path) as z:

        def xml(k):
            return ET.fromstring(z.read("xl/" + k + ".xml"))

        strings = (
            [norm(x) for x in xml("sharedStrings")]
            if "xl/sharedStrings.xml" in z.namelist()
            else []
        )
        styles = xml("styles")
        bold = [f.find("{*}b") is not None for f in styles.find("{*}fonts")]
        fmt = [bold[int(x.get("fontId", "0"))] for x in styles.find("{*}cellXfs")]
        for i, x in enumerate(xml("workbook").find("{*}sheets"), 1):
            data = {}
            heavy = set()
            for cell in xml(f"worksheets/sheet{i}").findall(".//{*}c"):
                k = cell.get("r")
                val = cell.findtext("{*}v", "")
                if cell.get("t") == "s":
                    val = strings[int(val)]
                if cell.get("t") == "inlineStr":
                    val = norm(cell)
                if val:
                    data[k] = val
                    if fmt[int(cell.get("s", "0"))]:
                        heavy.add(k)
            yield x.get("name"), data, heavy


def table(article, i=1):
    t = article.findall(".//table-wrap")[i - 1]
    return [
        [norm(c) for c in r.findall("td")]
        for r in t.findall(".//tr")
        if r.findall("td")
    ]


def word(path):
    with zipfile.ZipFile(path) as z:
        return [
            norm(e)
            for e in ET.fromstring(z.read("word/document.xml")).findall(".//{*}tr")
        ]


def ledgers():
    c = read("checks.csv")
    v = read("coverage.csv")
    assert list(c[0]) == [
        "id",
        "report",
        "stream",
        "domain",
        "locator",
        "reported",
        "test",
        "status",
        "reader_guidance",
        "root",
    ]
    assert list(v[0]) == ["record", "area", "locator", "assessment", "outcome"]
    assert len(c) == 66 and len(v) == 112
    assert {r["report"] for r in c} == {"pmid:" + k for k in ids}
    assert {r["record"] for r in v} == {"PMID:" + k for k in ids}
    for j, r in enumerate(c, 1):
        assert r["id"] == f"profiles-{j:02}" and r["root"].startswith("profiles-")
        assert r["status"] in {
            "compatible",
            "conditional",
            "unresolved",
            "conflict_as_printed",
            "publicly_corrected",
        }
        assert r["stream"] in {"primary", "secondary", "mixed_context", "downstream"}
    for r in c + v:
        assert None not in r and all(r.values())
    for k in ids:
        assert {r["area"] for r in v if r["record"] == "PMID:" + k} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "results",
            "linked sources",
        }
    assert {r["outcome"] for r in v} == {"Checked", "Unresolved", "Not applicable"}
    assert [
        round(100 * n / d)
        for n, d in [(11, 18), (15, 18), (40, 83), (35, 76), (4, 22), (44, 52)]
    ] == [61, 83, 48, 46, 18, 85]
    assert 11 + 13 - 15 == 9 and 50 + 10 + 1 + 1 == 62 and round(0.75**3, 3) == 0.422
    assert [
        round(100 * n / d, 1)
        for n, d in [(5, 108), (5, 113), (36, 113), (16, 108), (26, 30), (28, 29)]
    ] == [4.6, 4.4, 31.9, 14.8, 86.7, 96.6]
    assert 26 + 4 == 38 - 8 == 30 and 7 + 5 + 3 + 2 + 9 == 26
    assert 6 + 2 + 2 == 10 and 23 - 1 == 22
    assert 18 + 8 * 2 + 2 * 3 + 7 == 47 and 35 - 19 == 16
    citations = read("citations.csv")
    passages = read("passages.csv")
    assert len(passages) == 7 and {r["pmid"] for r in citations} == set(ids)
    for row in citations:
        assert int(row["selected_edges"]) == sum(
            p["source"] == "PMID:" + row["pmid"] for p in passages
        )
        assert row["returned_count"] == row["loaded"]
    print(len(c), "checks,", len(v), "coverage rows,", len(ids), "reports")


def evidence(raw, book):
    for k, m in book["items"].items():
        if "sha256" in m:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"], k
    a = [ET.parse(raw / k) for k in keys]
    for i, x in enumerate(a):
        assert x.findtext('.//article-id[@pub-id-type="pmid"]') == ids[i]
        assert len(x.findall(".//fig")) == [2, 0, 3, 2, 1, 6, 4, 4, 16, 2, 6, 11][i]
        for j, e in enumerate(e for e in x.iter() if e.tag in ["graphic", "media"]):
            assert book["items"][f"{i}_{j}"]["url"].endswith(
                e.get("{http://www.w3.org/1999/xlink}href")
            )
    assert set(ids) == {
        e.text
        for e in ET.parse(raw / "meta").findall("./PubmedArticle/MedlineCitation/PMID")
    }
    assert ET.parse(raw / "meta").findtext(".//CommentsCorrections/PMID") == "32656080"
    assert "Ethics Statement was incomplete" in norm(ET.parse(raw / "corr").getroot())
    first, second = table(a[0])[1:], table(a[0], 2)
    assert len(first) == 27 and len(second) == 123
    assert [
        (
            sum(r[k] not in {"NFD", "nd"} for r in first),
            sum(r[k] != "nd" for r in first),
        )
        for k in range(4, 7)
    ] == [(20, 20), (22, 26), (6, 9)]
    assert "ATF1-EWSR1" in first[5][7] and "TS-PanCancer" in first[5][7]
    assert [r[5:7] for r in first if "Myxoid Chondrosarcoma" in r[1]] == [
        ["NFD", "NFD"],
        ["EWSR1-NR4A3", "nd"],
    ]
    assert sum(r[5] != "NFD" for r in second[:81]) == 71
    em = [r for r in second if "Myxoid Chondrosarcoma" in r[1]]
    assert Counter(r[5] for r in em) == {"EWSR1-NR4A3": 10, "TAF15-NR4A3": 1, "NFD": 1}
    assert sum(r[3] == "FISH" for r in em) == 4
    runs = {
        r["sample_alias"]
        for r in csv.DictReader((raw / "ena").read_text().splitlines(), delimiter="\t")
    }
    assert {"7_F", "7_I", "7_P", "12_T", "12_F"} | {"A" + r[0] for r in em} <= runs
    for k in (2, 3, 4):
        sheets = {
            re.sub(r"\s", "", name): cells
            for name, cells, _ in workbook(raw / f"0_{k}")
        }
        for t in ["Sample12", "Sample7_TS_FusionPanel", "Sample7_TS_PanCancer"]:
            s = sheets[t]
            has = "NR4A3" in " ".join(s.values())
            assert has == (k != 4 or "PanCancer" not in t)
            if k == 2 and "Sample7" in t:
                assert "medium" in s.values() and "out-of-frame" in s.values()
            if k == 3 and "Sample7" in t:
                assert any(
                    v == "NR4A3" and s.get("C" + r[1:]) == "EWSR1"
                    for r, v in s.items()
                    if r.startswith("A")
                )
    assert "27 (86.7%)" in norm(a[2].getroot())
    assert table(a[2])[-3][1:] == ["1 (3.3)", "22 (73.3)"]
    assert sum("CDKN2A/B" in r[-1] for r in table(a[2], 4)) == 5
    assert all(any("EMCS" in r for r in table(a[2], j)) for j in [2, 4, 5, 6])
    assert not any("EMCS" in r for r in table(a[2], 3))
    assert table(a[2], 5)[-3][-3:] == ["Pazopanib", "Sunitinib", "3 trials"]
    assert table(a[2], 5)[-2][-1] == "10 trials"
    course = table(a[2], 6)[-1][-1]
    assert (
        re.findall(r"× (\d+) cycles", course) == ["7", "3", "3", "4"]
        and course.count("DP") == 4
        and "18 months" in course
    )
    row = next(r for r in table(a[3]) if "myxoid chondrosarcoma" in r[0].lower())
    assert [int(x.replace("—", "0")) for x in row[1:]] == [5, 2, 0, 1, 0, 1, 1]
    assert "2 EWS- NR4A3" in "".join(word(raw / "3_2"))
    t = table(a[4])[1:]
    ranks = [int(r[4]) for r in t if r[4].isdigit()]
    assert (len(t), len(ranks), ranks.count(1), sum(k <= 3 for k in ranks)) == (
        16,
        15,
        8,
        11,
    )
    assert [r[4] for r in t if "NR4A3" in r[2]] == ["1"]
    g = (raw / "geo").read_text()
    titles = re.findall(r"^!Sample_title = (.*)$", g, re.MULTILINE)
    assert len(titles) == 18 and len({v.split(" vol ")[0] for v in titles}) == 16
    assert (
        sum(
            "Extraskeletal myxoid chondrosarcoma" in part
            for part in g.split("^SAMPLE = ")
        )
        == 1
    )
    entries = [v for v in word(raw / "4_3") if "myxoid chondrosarcoma" in v.lower()]
    assert len(entries) == 5
    for f, h, chrom in [("gene", "hgnc", "4"), ("ten", "nr", "9")]:
        info = json.loads((raw / f).read_text())
        assert info["seq_region_name"] == chrom and info["id"] in (raw / h).read_text()
        assert any(info["display_name"] + info["id"] in v for v in entries)
    with zipfile.ZipFile(raw / "5_0") as z:
        data = io.BytesIO(z.read(next(k for k in z.namelist() if k.endswith(".xlsx"))))
    (_, s, b), (_, s2, _) = list(workbook(data))
    rows = [str(j) for j in range(3, 76) if "A" + str(j) in s]
    positive = [r for r in rows if s["G" + r] != "None"]
    assert len(rows) == 55 and median(int(s["B" + r]) for r in rows) == 49
    assert len(positive) == 29 and median(int(s["B" + r]) for r in positive) == 51
    assert Counter(s["F" + r] for r in positive) == {"R": 10, "S": 19}
    assert Counter(s["C" + r] for r in positive) == {"M": 15, "F": 14}
    assert [r for r in rows if "myxoid chondrosarcoma" in s["E" + r].lower()] == [
        "10",
        "29",
        "73",
    ]
    assert s["G73"] == "EWS-NR4A3" and s["G10"] == "YTHDF2-GMEB1" and s["G29"] == "None"
    assert "NR4A3" in s2.values()
    events = Counter()
    for j in range(3, 76):
        if "A" + str(j) in s:
            current = s["A" + str(j)]
        if s["G" + str(j)] != "None":
            events[current] += 1
    assert Counter(events.values()) == {1: 18, 2: 8, 3: 2, 7: 1}
    heavy = {f"G{j}" for j in range(3, 76)} & b
    assert len(heavy) == 35 and {"G73", "G10"} <= heavy
    abs_text = {
        e.findtext("MedlineCitation/PMID"): norm(e.find("MedlineCitation/Article"))
        for e in ET.parse(raw / "refs").findall("PubmedArticle")
    }
    for pmid, terms in {
        "19775727": ["11/18", "13/18", "15/18"],
        "32572850": ["Only patients with NR4A3 rearrangement", "50 (80%)", "10 (16%)"],
        "24703573": ["Six patients", "two were stable", "two progressed"],
        "31331701": ["22 patients", "four (18%"],
        "10366145": ["40 (48%) of 83", "35 (46%) of 76"],
        "11153986": ["event free", "14%"],
        "12599237": ["36% at 10 years"],
        "12378528": ["10 tumors", "two cases"],
        "23252871": ["could not demonstrate", "NR4A3"],
    }.items():
        assert all(term in abs_text[pmid] for term in terms), pmid
    for i, term in [
        (1, "Four out of 22"),
        (6, "61% to 100%"),
        (7, "NCT03600649"),
        (8, "mean age of 50"),
        (9, "t(7;9;17)(q32"),
        (10, "14% to 36%"),
        (11, "RBP56"),
    ]:
        assert term in norm(a[i].getroot()), i
    for i in [8, 10, 11]:
        assert (
            sum(
                "NR4A3" in "".join(r)
                for j in range(1, len(a[i].findall(".//table-wrap")) + 1)
                for r in table(a[i], j)
            )
            == {8: 3, 10: 4, 11: 4}[i]
        )
    assert all(
        v in (raw / "article1868116").read_text()
        for v in ["q32;q22;q11", "q23;q22;q11", "Relative gains", "50% had recurrent"]
    )
    for j, status in [(1, "COMPLETED"), (2, "UNKNOWN")]:
        t = json.loads((raw / f"trial{j}").read_text())["protocolSection"]
        assert (
            t["statusModule"]["overallStatus"] == status
            and "extraskeletal myxoid chondrosarcoma" in str(t).lower()
        )
    for i, k in enumerate(ids):
        cross = json.loads((raw / f"cross{i}").read_text())["message"]
        assert cross["DOI"].lower() == book["identifiers"][k]["doi"]
        assert bool(cross.get("updated-by")) == (i == 0)
    for entry in read("citations.csv"):
        hit = json.loads((raw / entry["receipt"]).read_text())
        assert hit["request"]["id"] == entry["pmid"]
        assert (
            len(hit["citationList"]["citation"])
            == int(entry["loaded"])
            == hit["hitCount"]
        )
    for p in read("passages.csv"):
        hits = json.loads((raw / p["receipt"]).read_text())["citationList"]["citation"]
        assert p["citing"][5:] in {h["id"] for h in hits}
        body = ET.parse(raw / p["body"])
        assert body.findtext('.//article-id[@pub-id-type="pmid"]') == p["citing"][5:]
        ref = p["ref"]
        assert p["source"][5:] in norm(body.find(f'.//ref[@id="{ref}"]'))
        assert body.find(f'.//xref[@rid="{ref}"]') is not None
    assert "10% effective fusions" in norm(ET.parse(raw / "PMC9630092").getroot())
    assert round(100 * 10 / 81, 2) == 12.35
    print("Cached hashes and source comparisons passed")


if __name__ == "__main__":
    ledgers()
    book = json.loads((here / "sources.json").read_text())
    assert all(
        book["identifiers"][k]["pubmed_url"].endswith("/" + k + "/") for k in ids
    )
    if len(sys.argv) == 2:
        evidence(Path(sys.argv[1]), book)
