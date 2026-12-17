import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as E
from zipfile import ZipFile

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


ids = [
    "35910216",
    "36482503",
    "40190554",
    "35118292",
    "38237415",
    "38437684",
    "37760551",
    "30519452",
    "36674874",
    "36980590",
    "34069269",
    "40004005",
    "31765367",
]
pmcs = [
    "9330136",
    "9732080",
    "11969337",
    "8794459",
    "10828804",
    "10916849",
    "10527018",
    "6248264",
    "9862566",
    "10046282",
    "8155983",
    "11855192",
    "6894367",
]
anchors = [
    "p.S546*",
    "extraskeletal mesenchymal",
    "atypical myxoid cartilage",
    "four out of nine",
    "15 adult cases",
    "Rao et al",
    "fibrosarcoma and EMCS",
    "invasion, and adhesion",
    "7.4-not reached",
    "uncertain differentiation",
    "NY-ESO-1",
    "3% of all soft tissue",
    "58.0%",
]


def ledger():
    checks = read("checks.csv")
    coverage = read("coverage.csv")
    assert list(checks[0]) == [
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
    assert list(coverage[0]) == ["record", "area", "locator", "assessment", "outcome"]
    assert len(checks) == 91 and len(coverage) == 169
    assert all(all(r.values()) for r in checks + coverage)
    assert {r["report"] for r in checks} == {"pmid:" + i for i in ids}
    assert {r["record"] for r in coverage} == {"PMID:" + i for i in ids}
    for n, r in enumerate(checks, 1):
        assert r["id"] == f"chondroid-{n:02d}" and r["root"].startswith("chondroid-")
        assert r["status"] in {
            "compatible",
            "conditional",
            "conflict_as_printed",
            "unresolved",
        }
        assert r["stream"] in {"primary", "secondary", "mixed_context", "downstream"}
        assert any(
            v["record"].lower() == r["report"]
            and v["locator"] == r["locator"]
            and r["test"] in v["assessment"]
            for v in coverage
        )
    for i in ids:
        areas = {v["area"] for v in coverage if v["record"] == "PMID:" + i}
        assert {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        } == areas
    assert all(
        v["outcome"] in {"Checked", "Unresolved", "Not applicable"} for v in coverage
    )
    book = json.loads((here / "sources.json").read_text())
    for k, v in book["items"].items():
        assert v["url"].startswith("https://") and v["checked"]
        if v.get("sha256"):
            assert re.fullmatch("[a-f0-9]{64}", v["sha256"])
        else:
            assert v["error"]
    for i, k in zip(ids, pmcs, strict=True):
        assert book["identifiers"]["PMC" + k]["pubmed_url"].endswith("/" + i + "/")
        assert book["items"]["notice" + i]["status"] == 200
    assert (here / "README.md").read_text().count("Full AI pass") == 5


def arithmetic():
    assert (2019 - 2015) * 12 + 12 - 4 == 56
    assert (2021 - 2015) * 12 + 10 - 4 == 78
    assert (2021 - 2019) * 12 + 10 - 12 == 22
    assert (2020 - 2019) * 12 + 6 - 12 == 6
    assert 4 - 3 == 1 and 413 - 300 == 113
    assert 4 + 3 == 7 and 8 + 5 + 1 == 14
    assert round(4 / 9 * 100) == 44 and round(5 / 11 * 100) == 45
    assert round(53 / 86 * 100) == 62 and round(68 / 86 * 100) == 79
    assert round(10 / 23 * 100, 1) == 43.5 and 14 + 1 == 15 and 6 + 2 + 2 == 10
    assert 82 - 50 == 32 and 0 / 5 == 0
    assert 430 + 313 == 743 and 50 + 37 == 87
    assert [round(100 * a / b, 1) for a, b in [(87, 743), (50, 430), (37, 313)]] == [
        11.7,
        11.6,
        11.8,
    ]
    assert 172 + 482 == 654 and 172 + 40 == 212 and 654 + 40 + 49 == 743
    for low, hr, high, p in [
        (0.70, 0.97, 1.34, 0.855),
        (0.65, 0.93, 1.35, 0.718),
        (0.64, 0.99, 1.54, 0.953),
        (0.54, 0.92, 1.57, 0.749),
        (0.63, 1.03, 1.67, 0.912),
        (0.65, 1.11, 1.88, 0.712),
    ]:
        assert low < hr < high and low < 1 < high and p > 0.05
    assert 427 - 286 == 141 and 529 - 286 == 243 and min(0.608, 0.211) > 0.05
    # Manual landmarks on the archived standalone Figure 4B, with three pixels of tolerance.
    assert round(445 + (720 - 445) * 60 / 120) in (582, 583)
    assert 48 < (205 - 117) / (205 - 26) * 100 < 51
    assert (208 - 114) / (208 - 29) * 100 < 58
    assert km_median(["7.4", "13.0", "22.2*", "7.5", "12.5"]) == 12.5
    assert km_median(["0.5*", "0.3", "1.0"]) == 1.0


def km_median(entries):
    # Unique follow-up times in each source arm. Stars indicate censoring.
    times = sorted((float(item.rstrip("*")), item.endswith("*")) for item in entries)
    assert len({t for t, _ in times}) == len(times)
    surv = 1.0
    for j, (t, censor) in enumerate(times):
        if not censor:
            surv *= 1 - 1 / (len(times) - j)
            if surv <= 0.5:
                return t
    return None


def archive(raw):
    book = verify(raw)
    index = E.parse(raw / "pubmed")
    assert {
        p.findtext("./MedlineCitation/PMID") for p in index.findall("PubmedArticle")
    } == set(ids)
    assert not index.findall(".//CommentsCorrections")

    def article(k):
        return E.parse(raw / ("PMC" + str(k)))

    for i, k, a in zip(ids, pmcs, anchors, strict=True):
        doc = article(k)
        assert doc.findtext('.//article-id[@pub-id-type="pmid"]') == i
        assert a in norm(doc.getroot()), (i, a)
        assert not doc.findall(".//related-article")
        assert len(doc.findall(".//supplementary-material")) == (
            2 if i == ids[0] else 0
        )
        for g in doc.findall(".//graphic") + doc.findall(".//media"):
            assert (
                book["items"][g.get("{http://www.w3.org/1999/xlink}href")]["status"]
                == 200
            )
        assert (
            json.loads((raw / ("notice" + i)).read_text())["message"]["total-results"]
            == 0
        )
    for k in ["buiCorr", "endoCorr"]:
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0

    def table(k, n):
        return [
            [norm(c) for c in row]
            for row in article(k).findall(".//table-wrap")[n - 1].findall(".//tr")
        ]

    def txt(f):
        return (raw / f).read_text()

    z = table(9330136, 1)
    assert z[-1][5:10] == ["p.S546*", "exon10", "20.50%", "—", "missense"]
    assert z[2][2].startswith("c.585") and z[2][7] == "missense"
    assert z[1][8] == "3.00" and z[5][8] == "4.13"
    with ZipFile(raw / "Table1.DOCX") as word:
        d = norm(E.fromstring(word.read("word/document.xml")))
        assert "p.S546*" in d and "c.585-2A>T" in d
    with ZipFile(raw / "Table2.XLSX") as w:
        strings = [
            "".join(v.itertext()) for v in E.fromstring(w.read("xl/sharedStrings.xml"))
        ]
        cells = E.fromstring(w.read("xl/worksheets/sheet1.xml")).findall(".//{*}c")
        values = [strings[int(v.findtext("{*}v"))] for v in cells if v.get("t") == "s"][
            1:
        ]
        genes = {v.strip() for v in values}
        assert (len(values), len(set(values)), len(genes)) == (1077, 1000, 999)
        assert (
            "GLANT12" not in genes
            and {"EGFR", "MET", "GALNT12", "SRC", "MDM4", "FBXW7"} <= genes
        )
        rows = E.fromstring(w.read("xl/worksheets/sheet2.xml")).findall(".//{*}row")
        assert (
            len(rows) == 65537
            and sum(
                strings[int(c.findtext("{*}v"))] == "+"
                for r in rows
                for c in r
                if c.get("t") == "s"
            )
            == 16384
        )

    def codon(name, aa):
        s = txt(name)
        start = int(re.search(r"\n     CDS +([0-9]+)\.\.", s)[1])
        offset = start - 1 + (aa - 1) * 3
        return "".join(re.findall("[a-z]+", s.split("ORIGIN")[-1]))[
            offset : offset + 3
        ].upper()

    assert (
        "NM_033632.3" in txt("fbx")
        and "747..888" in txt("fbx")
        and "1581..1806" in txt("fbx")
    )
    assert 747 - 163 + 1 == 585 and 1581 <= 1637 + 162 <= 1806
    c = codon("fbx", 546)
    assert c == "TCA" and c[0] + "A" + c[2] == "TAA"
    assert codon("src", 59) == "GCC" and codon("galt", 41) == "CGT"
    assert "9q31.1" in txt("band") and "GALNT12" in txt("gene")
    refs = {
        p.findtext(".//PMID"): norm(p.find(".//Abstract"))
        for p in E.parse(raw / "refs").findall("PubmedArticle")
    }
    assert "augmented adhesion" in refs["19812376"] and "3-OST3A" in refs["19812376"]
    assert "4/9" in refs["25378537"] and "5/11" in refs["22495377"]
    assert "CVCL_1238" in txt("cellquery") and "Does not harbor" in txt("cellquery")
    assert "5th Edition" in txt("who")
    assert "11-month-old" in txt("nasal2")
    trial = json.loads(txt("trial"))["protocolSection"]
    assert trial["conditionsModule"]["conditions"] == [
        "Solitary Fibrous Tumor",
        "Extraskeletal Myxoid Chondrosarcoma",
    ]
    assert trial["statusModule"]["completionDateStruct"]["date"] == "2023-03-24"
    rows = [
        re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", r)).strip()
        for r in re.findall(r"<tr\b[^>]*>(.*?)</tr>", txt("endo"), re.DOTALL)
    ]
    for hist, nums in [
        ("extraskeletal myxoid", "5 0 0.0"),
        ("conventional", "142 40 28.2"),
        ("dedifferentiated", "30 3 10.0"),
        ("clear cell", "18 0 0.0"),
        ("mesenchymal", "18 0 0.0"),
    ]:
        assert any("Chondrosarcoma, " + hist in r and r.endswith(nums) for r in rows), (
            hist
        )
    assert "82%, 65%, and 58%" in norm(article(2779719).getroot())
    assert "<3%" in norm(article(6766969).getroot())
    assert "14 cases reported" in norm(article(9831112).getroot())
    assert "22.6 months" in norm(article(5574947).getroot())
    rows = table(4946242, 2)
    drug, control = rows[2:7], rows[8:11]
    assert [r[1] for r in drug + control] == ["EMCS"] * 2 + ["MCS"] * 6
    assert [r[4] for r in drug] == ["SD", "SD", "PR", "SD", "SD"]
    assert km_median([r[3] for r in drug]) == 12.5
    assert km_median([r[3] for r in control]) == 1.0
    for n, values in enumerate(
        [
            ["87 (11.7%)", "50 (11.6%)", "37 (11.8%)"],
            ["49.2%", "54.1%"],
            ["57.9%", "65.8%"],
            ["37.5%", "39.5%"],
            ["0.608", "0.211"],
        ],
        1,
    ):
        row = next(r for r in table(6894367, n) if "Myxoid" in r)
        assert set(values) <= set(row)
    assert any("Both" in r and "58.0%" in r and "45.6%" in r for r in table(6894367, 5))


ledger()
arithmetic()
if len(sys.argv) > 1:
    archive(Path(sys.argv[1]))
print(
    "13 reports and 91 checks verified",
    "with originals" if len(sys.argv) > 1 else "without originals",
)
