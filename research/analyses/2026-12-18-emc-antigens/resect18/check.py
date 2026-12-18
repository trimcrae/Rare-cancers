"""Offline arithmetic, provenance and file checks for the twelve mixed cohorts."""

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

here = Path(__file__).resolve().parent
ids = (here / "plan.txt").read_text().splitlines()[-1].split()
keys = [
    "13737483",
    "13115449",
    "12897786",
    "12503512",
    "12586537",
    "12166638",
    "12141934",
    "12039832",
    "4153787",
    "3942092",
    "3517819",
    "3170220",
]
data = json.loads((here / "sources.json").read_text())
db = data["items"]


def rows(name, header):
    with (here / name).open() as f:
        rd = csv.DictReader(f)
        assert rd.fieldnames == header.split()
        items = list(rd)
        assert all(None not in x and all(x.values()) for x in items)
        return items


checks = rows(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
coverage = rows("coverage.csv", "record area locator assessment outcome")
chain = rows("passages.csv", "source citing locator comparison root")
assert len(checks) == 59 and len(chain) == 11
assert all(
    r["id"] == f"resect18-{i:02}"
    and r["status"]
    in ("compatible", "unresolved", "conflict_as_printed", "conditional")
    and r["stream"] in ("primary", "mixed_context")
    and r["root"].startswith("resect18-")
    for i, r in enumerate(checks, 1)
)
assert all(
    x["root"] in {r["root"] for r in checks}
    and x["source"] in data["identifiers"]
    and x["citing"] in data["identifiers"]
    for x in chain
)
assert {r["record"] for r in coverage} == {"PMID:" + i for i in ids}
assert {r["report"] for r in checks} == {
    data["identifiers"][i]["doi"] or "pmid:" + i for i in ids
}
for i in ids:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + i} == {
        "text",
        "tables",
        "results",
        "supplements",
        "figures",
        "linked sources",
    }
assert all(
    r["outcome"] in ("Checked", "Unresolved", "Not applicable") for r in coverage
)
assert all(
    k == r["key"]
    and r["url"].startswith("https://")
    and r["checked"]
    and re.fullmatch("[0-9a-f]{64}", r["sha256"])
    for k, r in db.items()
)


# Independent transcriptions of table cells and visual counts in source order.
def arithmetic():
    late_event = 188
    bars = [2, 2, 4, 5, 6, 5, 3, 3, 5, 0, 3, 3, 6]
    assert sum(bars) == 47 and sum(bars[-2:]) == 9
    assert 13 + 13 + 9 + 3 + 6 == 29 + 6 + 6 + 2 + 1 == 44
    assert (
        round(math.comb(9, 2) / math.comb(44, 2), 3) == 0.038 and round(3500 / 42) == 83
    )
    assert round(2 * math.comb(22, 2) / math.comb(44, 2), 3) == 0.488
    assert round(math.comb(17, 2) / math.comb(37, 2), 3) == 0.204
    assert 6 + 3 + 2 + 2 + 1 + 1 + 1 == 16
    assert (
        8 + 4 + 3 + 2 + 2 + 5 == 18 + 6 == 24 and 61 + 29 + 25 + 19 + 14 + 7 + 24 == 179
    )
    assert (
        101 + 11 + 6 + 1 == 119
        and round(10100 / 119, 1) == 84.9
        and round(10100 / 131, 1) == 77.1
    )
    assert 160 + 19 == 179 and 49 + 12 == 61
    assert (
        16 + 14 + 57 + 45 == 132 == 145 - 13
        and 115 < late_event <= 193
        and divmod(188, 12) == (15, 8)
    )
    assert 1 + 3 + 7 == 11 and 1 + 0 + 14 + 12 == 27 and 1 + 3 == 4
    se = math.log(4.85 / 1.01) / (2 * 1.96)
    assert abs(math.erfc(math.log(2.21) / se / math.sqrt(2)) - 0.048) < 0.001
    assert sum([17, 13, 10, 3, 2, 6, 5, 3, 2, 1]) == 62 == 39 + 23 == 44 + 6 + 12
    assert round(200 / 62, 1) == 3.2 and round(1000 / 55, 1) == 18.2
    assert 220 - 7 + 102 - 7 == 149 + 64 + 95 == 308
    assert 9 + 13 + 2 + 43 == 34 + 20 + 13 == 67 and round(6700 / 308, 1) == 21.8
    assert sum([86, 31, 47, 33, 38, 67]) == 302
    assert {a + b for a, b in [(32, 41), (23, 50), (37, 36), (28, 45), (27, 46)]} == {
        73
    }
    assert (
        round(7300 / 308, 1) == 23.7
        and 27 + 10 + 18 + 16 == 33 + 38
        and 18 + 9 + 19 == 46
        and 17 + 11 + 11 == 39
    )
    assert round(3700 / 95, 1) == 38.9 and 75 + 23 + 37 == 135
    assert sum([18, 17, 7, 5, 4, 3, 3, 6]) == 63 and 63 - 25 - (7 + 51 - 2 - 19) == 1
    assert 50550 - 13222 - 4856 - 8881 - 770 == 22821 == 5820 + 17001
    assert 6190 + 8008 + 1307 + 1498 == 14198 + 2805 == 17003
    assert (
        round(26900 / 2805, 1) == 9.6
        and round(4200 / 978, 1) == 4.3
        and round(4200 / 269, 1) == 15.6
    )
    assert {round(280500 / x, 1) for x in [17001, 17003]} == {16.5}
    assert sum([89, 33, 19, 12, 12, 9, 6, 4, 3, 3, 21]) == 211
    assert (
        7 + 4 + 2 + 2 + 1 + 1 + 1 + 4 == 27 - 5 == 22 and 184 - 36 == 148 and 4 - 1 == 3
    )
    assert 42 + 3 == 45 and 42 + 3 > 40 and 211 - 44 == 167
    assert (
        11 + 6 + 6 + 2 + 5 == 30
        and round(200 / 30) == 7
        and 100 - 63 == 37
        and 6 + 2 + 1 == 9
    )
    assert 95 + 112 == 207 and 174 + 189 - 9 == 91 + 83 + 180 == 354
    assert 50 + 20 + 9 + 95 == 174 and 55 + 19 + 16 + 83 == 173
    assert 50 + 129 == 179 == 92 + 87 and round(20300 / 363) == 56
    assert (
        169 + 172 == 341
        and 38 + 39 == 77
        and 341 - 10 - 2 == 329
        and 341 - 61 - 54 == 226
    )
    assert 5 + 2 + 1 + 1 + 1 + 1 == 11 and 39 + 37 + 36 == 112
    assert (
        39 - 1 - 3 == 37 - 1 - 1 == 32 + 3 == 30 + 5 == 29 + 6 == 35
        and 35 + 35 + 22 == 92
    )
    assert 19 - 1 == 18 and 4 - 1 == 3


def raw(root):
    for k, v in db.items():
        b = (root / k).read_bytes()
        assert (
            len(b) == int(v["bytes"]) and hashlib.sha256(b).hexdigest() == v["sha256"]
        ), k
        if k.endswith((".jpg", ".webp")) and v["status"] == "200":
            assert b.startswith((b"RIFF", b"\xff\xd8"))
    for i, (j, k) in enumerate(zip(ids, keys, strict=True), 1):
        x = ET.parse(root / ("PMC" + k))
        assert x.findtext('.//article-id[@pub-id-type="pmid"]') == j
        doc = " ".join("".join(x.getroot().itertext()).lower().split())
        assert re.search("extra-?skeletal myxoid chondrosarcoma", doc), i
        assert (
            len(x.findall(".//table-wrap"))
            == [4, 3, 6, 5, 3, 6, 1, 6, 2, 1, 5, 5][i - 1]
        )
        assert len(x.findall(".//fig")) == [3, 4, 4, 1, 4, 3, 4, 3, 2, 2, 5, 5][i - 1]
        phrase = [
            "emc 1",
            "extra-skeletal myxoid chondrosarcoma (n = 1)",
            "after 188 months",
            "extraskeletal myxoid chondrosarcoma2",
            "67/308 (23.7%)",
            "extraskeletal myxoid chondrosarcoma3",
            "9.6%",
            "4 cases of extraskeletal",
            "7 cm extraskeletal",
            "other sts",
            "nct 00003052",
            "extraskeletal myxoid chondrosarcoma (n = 1)",
        ][i - 1]
        assert phrase in doc, i
        core = json.loads((root / f"{i}_core").read_text())["resultList"]["result"][0]
        assert core["id"] == j and (core["hasSuppl"] == "Y") == (i in (5, 7, 10))
        assert json.loads((root / f"{i}_cit").read_text())["request"]["id"] == j
        if i != 9:
            assert (
                json.loads((root / f"{i}_cross").read_text())["message"]["DOI"].lower()
                == data["identifiers"][j]["doi"]
            )

    def text(k, part):
        return "".join(ET.parse(root / k).find(part).itertext())

    for a in (".//body", ".//abstract", ".//back"):
        assert text("PMC12503512", a) == text("PMC12503512.2", a)
    assert db["4_v2.jpg"]["sha256"] == db["4_cdn1.jpg"]["sha256"]
    with ZipFile(next(root.glob("5_*docx"))) as z:
        s = "".join(ET.fromstring(z.read("word/document.xml")).itertext())
        assert all(t in s for t in ("32/145", "41/163", "ST7", "67.3", "70.3", "63.8"))

    def pdf(k):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(root / k), "-"], text=True
        )

    s = pdf("7_mmc1.pdf")
    for k, expected in [("S2", [14198, 2805]), ("S4", [1548, 978])]:
        a = s.split("Table " + k)[1].split("*PNET =")[0]
        assert [
            sum(map(int, re.findall(r"\s(\d+)\s+\(\d+\.\d+\)", b)))
            for b in a.split("Ultra-rare")
        ] == expected
    assert re.findall(r"Extraskeletal myxoid chondrosarcoma\s+(\d+)", s) == [
        "269",
        "42",
    ]
    assert "(N=83)" in pdf("10_145764.f1.pdf")
    assert "greater than 95%" in text("PMC4153787", ".//body")
    assert (
        "> or = 95%"
        in json.loads((root / "11432887_core").read_text())["resultList"]["result"][0][
            "abstractText"
        ]
    )
    assert "extraskeletal myxoid chondrosarcoma" in (root / "late").read_text().lower()
    assert json.loads((root / "NCT00003052").read_text())["protocolSection"][
        "designModule"
    ]["enrollmentInfo"] == {"count": 340, "type": "ESTIMATED"}
    assert "pembrolizumab" in (root / "NCT03092323").read_text().lower()


arithmetic()
if len(sys.argv) > 1:
    raw(Path(sys.argv[1]))
print(
    len(ids),
    "reports,",
    len(checks),
    "checks,",
    len(coverage),
    "coverage rows,",
    len(chain),
    "linked passages. Raw files tested",
    len(sys.argv) > 1,
)
