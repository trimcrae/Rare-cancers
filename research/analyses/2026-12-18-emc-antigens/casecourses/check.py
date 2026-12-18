"""Offline replay. Supply the shared courses18 raw directory for content tests."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
PMCS = ["12451337", "11456709", "4832855", "8080480"]
PMIDS = ["40913836", "39030807", "26850678", "33910620"]
TRIALS = ["NCT03536728", "NCT06202599", "NCT00921336"]
DOIS = [
    "10.1016/j.esmoop.2025.105576",
    "10.1111/os.14163",
    "10.1111/cas.12906",
    "10.1186/s13256-021-02753-1",
]


def table(name, header):
    with (HERE / name).open(encoding="utf8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == header.split()
        rows = list(reader)
        assert all(None not in r and all(r.values()) for r in rows)
        return rows


def packet():
    c = table(
        "checks.csv",
        "id report stream domain locator reported test status reader_guidance root",
    )
    v = table("coverage.csv", "record area locator assessment outcome")
    assert [q["id"] for q in c] == [f"casecourses-{i:02d}" for i in range(1, 22)]
    assert {q["report"] for q in c} == set(DOIS)
    assert {q["record"] for q in v} == {"PMID:" + x for x in PMIDS}
    for p in PMIDS:
        assert {r["area"] for r in v if r["record"] == "PMID:" + p} == {
            "text",
            "results",
            "tables",
            "figures",
            "supplements",
            "linked sources",
        }
    assert all(r["outcome"] in ("Checked", "Unresolved", "Not applicable") for r in v)
    assert all(
        q["status"]
        in ("compatible", "conditional", "conflict_as_printed", "unresolved")
        for q in c
    )
    assert round(100 * 17 / 35) == 49 and round(100 * 2 / 35) == 6
    assert 14 - sum([7, 3, 1, 1, 1]) == 1
    assert 6 + 7 + 2 == 15 and 42 + 39 - 38 == 43
    assert 56 + 28 + 33 + 7 == 124 and sum([4, 7, 2, 5, 3, 3, 9]) == 33
    assert round(2800 / 33, 1) == 84.8 and round(100 / 13, 1) == 7.7
    print(len(c), "checks,", len(v), "coverage rows")


def txt(x):
    return " ".join("".join(x.itertext()).split())


def rows(a, n):
    return [
        [txt(c) for c in r] for r in a.findall(".//table-wrap")[n - 1].findall(".//tr")
    ]


def count(a, n, key):
    return [int(r[-1].split()[0]) for r in rows(a, n) if r[0].startswith(key)]


def sources(raw):
    manifest = HERE.parent / "courses18" / "sources.json"
    m = json.loads(manifest.read_text())
    files = ["pm", "40913836pub", "33910620pub", *TRIALS]
    articles = []
    for i, n in enumerate(PMCS):
        key = "PMC" + n
        assert m["identifiers"][key]["doi"] == DOIS[i]
        a = ET.parse(raw / key)
        assert a.findtext('.//article-id[@pub-id-type="pmid"]') == PMIDS[i]
        assert not a.findall(".//related-article")
        articles.append(a)
        files.extend([key, "list" + n])
        for el in ET.parse(raw / ("list" + n)).findall(".//{*}Key"):
            f = el.text.split("/")[-1]
            if f.endswith((".pdf", ".jpg", ".docx", ".tiff")):
                files.append(f)
    for f in files:
        assert (
            hashlib.sha256((raw / f).read_bytes()).hexdigest()
            == m["items"][f]["sha256"]
        ), f
    records = {
        x.findtext(".//PMID"): x
        for x in ET.parse(raw / "pm").findall(".//PubmedArticle")
    }
    for p in PMIDS:
        assert not records[p].findall(".//CommentsCorrections")
    for k, num in zip(TRIALS, [56, 124, 13], strict=True):
        j = json.loads((raw / k).read_text())
        assert (
            not j["hasResults"]
            and j["protocolSection"]["designModule"]["enrollmentInfo"]["count"] == num
        )
    a, b, c, d = articles
    label = "Extraskeletal myxoid chondrosarcoma"
    assert count(a, 2, label) == count(a, 2, "Chondrosarcoma") == [1]
    tr = rows(a, 2)
    assert (
        sum(
            int(r[-1].split()[0]) for r in tr[tr.index(["Tumor type, n (%)", ""]) + 1 :]
        )
        == 56
    )
    assert "no grade 4 or 5 TEAEs" in txt(a.find(".//abstract"))
    for key, num in [
        ("Grade 4", 1),
        ("Grade 5", 15),
        ("TEAEs with fatal", 15),
        ("Treatment-related grade 4", 0),
        ("TEAEs related to either", 42),
        ("TEAEs related to both", 38),
    ]:
        assert count(a, 4, key) == [num]
        for r in rows(a, 4):
            if r[0].startswith(key):
                assert (
                    count(a, 3, key)[0] + sum(int(x.split()[0]) for x in r[-3:-1])
                    == num
                )
    for key in ["Nausea", "Diarrhea", "Vomiting"]:
        assert count(a, 6, key) == [26, 6]
    assert count(a, 6, "Hypocalcemia") == [3, 5]
    assert "SD was not maintained" in txt(a.find("body"))
    assert "extra skeletal myxoid chondrosarcoma" in txt(b.findall(".//table-wrap")[0])
    br = rows(b, 1)
    ix = next(i for i, x in enumerate(br) if x[0] == "Soft tissue sarcoma")
    assert sum(int(q[1]) for q in br[ix + 1 : ix + 8]) == int(br[ix][1]) == 33
    ix = next(i for i, x in enumerate(br) if x[0].startswith("Number of TKIs"))
    assert [round(100 * int(r[1]) / 124, 1) for r in br[ix + 1 : ix + 5]] == [
        41.1,
        43.5,
        13.7,
        1.6,
    ]
    assert [
        int(r[-2].split()[0])
        for r in rows(b, 3)
        if r[0].startswith(("PR,", "SD,", "PD,"))
    ] == [7, 21, 5]
    assert "No combination (n = 18)" in txt(b.findall(".//table-wrap")[3])
    with ZipFile(raw / "OS-16-2380-s001.docx") as z:
        s = txt(ET.fromstring(z.read("word/document.xml")))
        assert (
            "Monotherapy(n=17)Combination therapy(n=107)" in s
            and "Combination therapyNo171Yes107" in s
        )
        assert len([x for x in z.namelist() if x.endswith("tiff")]) == 2
    with ZipFile(raw / "CAS-107-499-s002.docx") as z:
        assert "Pre-clinical" in txt(ET.fromstring(z.read("word/document.xml")))
    assert count(c, 1, label) == [1] and count(c, 1, "Surgery") == count(
        c, 1, "Presence of metastatic"
    ) == [13]
    assert "Three patients did not have" in txt(
        c.find("body")
    ) and "four patients (40%)" in txt(c.find("body"))
    for i, phrase in [
        (9, label.lower()),
        (12, "positive"),
        (13, "chemotherapy was administered"),
        (16, "chemotherapy was planned"),
    ]:
        assert phrase in txt(d.find(f'.//p[@id="Par{i}"]'))
    assert "December 2020" in txt(d.find(".//abstract"))
    print(len(files), "original files verified. Visual readings require inspection.")


if __name__ == "__main__":
    packet()
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]))
