"""Run with Python 3.11+. Raw replay uses local pdftotext from Poppler."""

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as E
from zipfile import ZipFile

here = Path(__file__).resolve().parent
book = json.loads((here / "sources.json").read_text())
ids = (here / "plan.txt").read_text().splitlines()[-1].split()


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def norm(e):
    return " ".join("".join(e.itertext()).split())


def percent(x, y):
    return round(100 * x / y, 1)


passages = read("passages.csv")
assert len(passages) == 16 and all(all(r.values()) for r in passages)
checks = read("checks.csv")
coverage = read("coverage.csv")
assert len(ids) == len(set(ids)) == 12
assert len(checks) == 51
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
assert all(all(r.values()) for r in checks + coverage)
assert {r["report"] for r in checks} == {book["identifiers"][p]["doi"] for p in ids}
for i, r in enumerate(checks, 1):
    assert r["id"] == f"perisurg-{i:02}" and (
        r["root"] == {17: "immunosarc-PFS", 45: "genes-tcf12"}[i]
        if i in (17, 45)
        else r["root"].startswith("perisurg-")
    )
    assert r["status"] in (
        "compatible",
        "conditional",
        "conflict_as_printed",
        "unresolved",
    )
    assert r["stream"] in ("primary", "secondary", "mixed_context", "downstream")
for p in ids:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + p} == {
        "tables",
        "figures",
        "text",
        "results",
        "supplements",
        "linked sources",
    }
assert all(
    r["outcome"] in ("Checked", "Unresolved", "Not applicable")
    and r["record"].split(":")[-1] in ids
    for r in coverage
)
for key, v in book["items"].items():
    assert (
        key == v["key"]
        and v["url"].startswith("https://")
        and v["checked"]
        and len(v["sha256"]) == 64
    )

# Protocol pp 9, 23–25. Read probability .10 as an exact value only in the sensitivity calculation.
assert 0.60 * 120 == 72 and 120 - 37 - 3 == 80
for risk, mean, median in [
    (0.222, 478.03, 331.35),
    (0.322, 308.79, 214.04),
    (0.422, 218.91, 151.73),
    (0.522, 162.57, 112.68),
]:
    days = -120 / math.log1p(-risk)
    assert (round(days, 2), round(days * math.log(2), 2)) == (mean, median)
for shape, scale, sd in [(14.36, 93.89, 2), (3, 14.06, 7.03)]:
    mu = scale / (shape - 1)
    assert round(mu, 2) == 7.03 and abs(mu / math.sqrt(shape - 2) - sd) < 0.005
assert (
    3.84e-13
    < sum(math.comb(1000, k) * 0.1**k * 0.9 ** (1000 - k) for k in range(40))
    < 3.85e-13
)
assert sum([26, 17, 15, 15, 9, 7, 6, 4, 3, 2, 2, 2, 2, 2, 8]) == 120
assert 213 + 143 == 273 + 52 + 31 == 356
assert (
    41 + 31 == 72
    and 24 + 36 + 27 + 12 + 6 + 67 + 47 == 219
    and round(2400 / 219, 2) == 10.96
)
assert 33 > 49 / 2
# Survival, score and classification arithmetic
assert [percent(a, b) for a, b in [(166, 183), (166, 219), (96, 166), (165, 183)]] == [
    90.7,
    75.8,
    57.8,
    90.2,
]
assert [percent(a, b) for a, b in [(73, 96), (74, 123), (73, 147), (23, 72)]] == [
    76,
    60.2,
    49.7,
    31.9,
]
assert [percent(a, b) for a, b in [(22, 96), (10, 123)]] == [22.9, 8.1]
assert 8 + 16 + 9 == 33 and 38 + 22 + 10 + 9 + 2 + 5 == 86 and 38 + 22 + 2 + 5 == 67
assert 22 + 17 == 39 and 7 / 28 == min(
    [30 / 53, 12 / 19, 9 / 29, 4 / 14, 12 / 26, 7 / 28, 5 / 11, 17 / 39]
)
assert round(math.pi * (625 / 2) ** 2) == 306796
for a, b, hr in [(1.834, 23.670, 6.588), (1.943, 7.233, 3.749)]:
    assert abs(math.sqrt(a * b) - hr) < 0.001
assert 634 - sum([369, 7, 19, 4, 7, 15, 48]) == 165 == 111 + 54
assert sum([32, 22, 15, 15, 10, 4, 2, 2, 2] + [1] * 7) == 111
assert (percent(104, 111), percent(44, 54)) == (93.7, 81.5)
assert (percent(47 - 3, 47), percent(120 - 19 - 6, 120)) == (93.6, 79.2)
assert 28 + 5 == 31 + 2 == 33
assert (percent(33, 49), percent(33, 50), percent(1, 2)) == (67.3, 66, 50)
assert 4 + 1 + 1 == 6 and 1 + 2 == 3
assert [percent(i, 356) for i in (138, 119, 259, 317, 273)] == [
    38.8,
    33.4,
    72.8,
    89,
    76.7,
]
assert 49 + 116 + 35 + 18 + 138 == 317 + 39 == 273 + 83 == 356
assert (157 + 119, 61 + 259, 356 - 157, 356 - 61) == (276, 320, 199, 295)
assert percent(24, 264) == 9.1 and percent(6, 8) == 75


def replay(raw):
    def js(k):
        return json.loads((raw / k).read_text())

    def pdf(k):
        return " ".join(
            subprocess.check_output(["pdftotext", "-layout", str(raw / k), "-"])
            .decode()
            .split()
        )

    for key, r in book["items"].items():
        with (raw / key).open("rb") as f:
            assert hashlib.file_digest(f, "sha256").hexdigest() == r["sha256"], key
        assert (raw / key).stat().st_size == int(r["bytes"])
    corpus = []
    for p, counts in zip(
        ids,
        [
            (3, 3, 0),
            (3, 3, 1),
            (3, 6, 0),
            (1, 4, 1),
            (3, 4, 0),
            (0, 2, 0),
            (4, 1, 0),
            (4, 4, 1),
            (19, 0, 9),
            (3, 1, 0),
            (3, 5, 2),
            (1, 4, 0),
        ],
        strict=True,
    ):
        rec = book["identifiers"][p]
        x = E.parse(raw / rec["pmcid"])
        keys = [norm(e).lower() for e in x.findall(".//article-id")]
        assert p in keys and rec["doi"] in keys
        assert (
            tuple(
                len(x.findall(".//" + tag))
                for tag in ["fig", "table-wrap", "supplementary-material"]
            )
            == counts
        )
        assert not js(p + "cr")["message"].get("update-to")
        ep = js(p + "ep")["resultList"]["result"][0]
        assert ep["id"] == p and ep.get("isRetracted") != "Y"
        assert all(
            z["type"] == "Comment in"
            for z in ep.get("commentCorrectionList", {}).get("commentCorrection", [])
        )
        corpus.append(x)

    def article(i):
        return norm(corpus[i].getroot())

    def table(i, j):
        return [
            [norm(c) for c in row]
            for row in corpus[i].findall(".//table-wrap")[j - 1].findall(".//tbody/tr")
        ]

    def has(i, *words):
        for word in words:
            assert word in article(i), (i, word)

    appendix = pdf("S1470204522006386-mmc1.pdf")
    assert (
        "FACT-G" in appendix
        and "EQ5D" in appendix
        and "FACT-G" in (raw / "PMC11695168").read_text()
    )
    assert "10 males, 13 females" in (raw / "22678528ep").read_text()
    assert "10-year survival rates in the 70%" in (raw / "geyer").read_text()
    assert "373 (85%)" in (raw / "32856598ep").read_text()
    for w in [
        "HYPORT-STS",
        "at least 60%",
        "each month from the start",
        "every two months",
        "7.03 .322 0.039 116.6",
        "2 cm in length",
        "greater than six weeks",
        "longer than four weeks",
        "Fisher exact test",
        "14.36, 93.89",
        "308.79",
        "214.04",
    ]:
        assert w in appendix, w
    has(
        3,
        "Extraskeletal myxoid chondrosarcoma",
        "0·10",
        "log-rank test",
        "37 (31%",
        "December 18, 2018",
    )
    assert (
        js("hyport")["protocolSection"]["designModule"]["enrollmentInfo"]["count"]
        == 122
    )
    has(
        1,
        "90.1%",
        "166/183",
        "76.0% vs. 60.2%",
        "died of disease",
        "9 isolated regional nodal",
    )
    for row in (
        ["Complex", "74", "60.2", "73", "76.0", ""],
        ["Dead of this cancer", "38", "76.0", "22", "61.1", ""],
    ):
        assert row in table(1, 1), row
    with ZipFile(raw / "cancers-18-01685-s001.zip") as z:
        wb = z.read(next(k for k in z.namelist() if k.endswith(".xlsx")))
    with ZipFile(BytesIO(wb)) as z:
        shared = [norm(e) for e in E.fromstring(z.read("xl/sharedStrings.xml"))]
        for n in range(1, 10):
            data = []
            for row in E.fromstring(z.read(f"xl/worksheets/sheet{n}.xml")).findall(
                ".//{*}row"
            ):
                line = []
                for c in row.findall("{*}c"):
                    v = c.findtext("{*}v")
                    if v is not None:
                        line.append(shared[int(v)] if c.get("t") == "s" else v)
                data.append(line)
            if n == 2:
                for label, num in [
                    ("Other**", "39"),
                    ("Dead", "86"),
                    ("Dead of this cancer", "60"),
                    ("Dead of other cause", "19"),
                    ("Unknown", "7"),
                ]:
                    assert any(r[:2] == [label, num] for r in data), label
            assert ("extraskeletal myxoid" in str(data).lower()) == (n in {2, 6})
    has(
        2,
        "6.588",
        "3.749",
        "7.179",
        "3.694",
        "625 µm",
        "10/HPF",
        "9/HPF",
        "November 2022",
    )
    has(
        4,
        "Extraskeletal myxoid chondrosarcoma (n = 2)",
        "104/111",
        "44/54",
        "634 patients",
    )
    has(5, "NCT03277924", "June 2025", "41 to 55")
    assert "COHORT 2 - Extraskeletal" in (raw / "immuno").read_text()
    assert (
        js("immuno")["protocolSection"]["statusModule"]["completionDateStruct"]["date"]
        == "2024-06-30"
    )
    assert "48% (95% CI 41 to 55) and 51% (95% CI 44 to 58)" in norm(
        E.parse(raw / "PMC7674086").getroot()
    )
    assert article(6).lower().count("extraskeletal myxoid") == 1
    has(
        7,
        "167 lesions in 164 cases",
        "1 myxofibrosarcoma, 1 soft tissue metastasis of carcinoma, 1 malignant lymphoma",
        "other 44",
        "Nineteen of the 99",
    )
    assert "3 or more lesions" in pdf("Supplementary_Data.pdf")
    has(
        8,
        "right shoulder mass",
        "core-needle-biopsy",
        "4-month follow-up",
        "Case 2",
        "3 years after",
    )
    assert len(list(raw.glob("jbjs*.mp4"))) == 9
    has(9, "TFC12-NR4A3", "EWSR1-NR4A3", "TAF15-NR4A3")
    assert (
        "TCF12" in (raw / "11156374ep").read_text()
        and "6 of 8" in (raw / "9060841ep").read_text()
    )
    has(10, "FOXP3+ 0.1", "3.6%", "33 patients (75%)", "Chondrosarcoma")
    for j, expected in [
        (2, [49, 26, 22, 44, 4, 37, 11, 16, 32]),
        (3, [50, 6, 49, 15, 45, 29]),
    ]:
        rows = [r for r in table(10, j) if r[0] != "TOTAL"]
        assert len(rows) == 21
        totals = [
            sum(int(v.split()[0]) for v in col)
            for col in list(zip(*rows, strict=True))[1:]
        ]
        assert totals == expected
        emc = next(r for r in rows if r[0].startswith("Extraskeletal"))
        assert emc[1].startswith(str(j - 1))
        if j == 3:
            assert emc[-2:] == ["2 (100%)", "1 (100%)"]
    with ZipFile(raw / "S0046817714004572-mmc1.docx") as z:
        assert "GIST" in norm(E.fromstring(z.read("word/document.xml")))
    assert "Two cases had no" in norm(E.parse(raw / "PMC9527174").getroot())
    has(
        0,
        "9180-9249",
        "soft tissue including heart",
        "13848.8%",
        "11955.9%",
        "25982.9%",
        "0.048",
        "p < 0.008",
    )
    assert re.search("Age < 50", pdf("PMC8110404paper"))
    assert "Soft Tissue including Heart" in (raw / "seer").read_text()
    has(11, "extraskeletal locations was excluded", "24(9.1%)")
    print("Verified source receipts and comparisons")


if len(sys.argv) > 1:
    replay(Path(sys.argv[1]))
print(f"{len(checks)} checks across {len(ids)} records, {len(coverage)} coverage rows")
