"""Run here, optionally with the additional raw directory to replay article checks."""

import csv
import hashlib
import io
import json
import math
import sys
import xml.etree.ElementTree as et
import zipfile
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parent
m = json.loads((root / "sources.json").read_text())


def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()


def read(f):
    return list(csv.DictReader(f.read_text().splitlines()))


def txt(x):
    return " ".join(" ".join(x.itertext()).split())


def fisher(i):
    return Fraction(math.comb(19, i) * math.comb(54, 22 - i), math.comb(73, 22))


p = sum(fisher(i) for i in range(20) if fisher(i) <= fisher(9))
assert (
    round(float(p), 5) == 0.08123
    and 9 / 22 > 10 / 51
    and 9 + 10 == 19
    and 22 + 51 == 73
)
for k, h in m["local"].items():
    assert digest(root / k) == h
triage = read(root / "triage.csv")
assert (
    len(triage) == len({r["pmid"] for r in triage}) == 24
    and len(read(root / "checks.csv")) == 5
)
linked = root.parent / "metadata/linked.csv"
if linked.exists():
    assert digest(linked) == m["parent"]["linked.csv"]
    assert [v["pmid"] for v in read(linked) if v["signal"] == "read"] == [
        v["pmid"] for v in triage
    ]
assert round(700 / 65, 1) == 10.8 and 42 + 10 + 4 + 4 == 60 and 79 + 5 == 84
print("24 screens, 5 checks, two-sided Fisher", float(p))


def verify(raw):
    md = raw.parent.parent / "metadata/raw"
    for base, index in [(md, "metadata_raw"), (raw, "additional_raw")]:
        for k, s in m[index].items():
            if "sha256" in s:
                assert digest(base / k) == s["sha256"], k
    papers = {
        a.findtext("MedlineCitation/PMID"): a
        for k in m["metadata_raw"]
        if k.endswith(".xml")
        for a in et.parse(md / k).getroot()
    }
    assert all(r["pmid"] in papers for r in triage)
    assert sum(bool(papers[r["pmid"]].findall(".//AbstractText")) for r in triage) == 22
    assert not len(et.parse(raw / "ncbi.xml").getroot())
    assert json.loads((raw / "title.json").read_text())["esearchresult"]["count"] == "0"
    a, b = [
        json.loads((raw / k).read_text())["resultList"]["result"][0]
        for k in ("article.json", "epdoi.json")
    ]
    assert (
        a["abstractText"] == b["abstractText"]
        and a["id"] == m["proton"]["pmid"]
        and a["doi"] == m["proton"]["doi"]
    )
    assert (
        "mixed hyaline and myxoid" in a["abstractText"]
        and "extraskeletal" not in a["abstractText"].lower()
        and a["abstractText"].count("7 patients (6%)") == 2
    )
    x = next(
        x
        for x in et.parse(raw / "possible.xml").getroot()
        if x.findtext("MedlineCitation/PMID") == "39303998"
    )
    assert "79, 94%" in txt(x) and "5 (6%) had mesenchymal" in txt(x)
    for a in et.parse(raw / "versions.xml").getroot():
        assert not a.findall(".//CommentsCorrections[@RefType='ErratumIn']")
    g = et.parse(raw / "PMC6894367.xml")
    q = next(t for t in g.findall(".//body//p") if "Drilon" in txt(t))
    r = next(v for v in q.findall("xref") if v.text == "20")
    assert "lower incidence of distant metastasis" in txt(q) and "18951519" in txt(
        g.find(".//ref[@id='{}']".format(r.get("rid")))
    )
    dr = et.parse(raw / "drilon.xml")
    assert "neoadjuvant, intraoperative, or adjuvant" in txt(dr.getroot())
    assert "higher risk of distant disease recurrence" in txt(dr.getroot())
    assert any(
        "Distant 20% (10) 41% (9) 26% (19)" in txt(tr) for tr in dr.findall(".//tr")
    )
    assert "Extraskeletal myxoid chondrosarcoma (3)" in txt(
        et.parse(raw / "PMC7565474.xml").getroot()
    )
    with (
        zipfile.ZipFile(raw / "supp.zip") as z,
        zipfile.ZipFile(
            io.BytesIO(z.read(next(k for k in z.namelist() if k.endswith(".xlsx"))))
        ) as w,
    ):
        strings = [
            "".join(i.itertext()) for i in et.fromstring(w.read("xl/sharedStrings.xml"))
        ]
        cells = {
            c.get("r"): strings[int(c.findtext("{*}v"))]
            for c in et.fromstring(w.read("xl/worksheets/sheet1.xml")).iterfind(
                ".//{*}c"
            )
            if c.get("t") == "s"
        }
        assert [
            k
            for k, v in cells.items()
            if k.startswith("E") and "myxoid chondrosarcoma" in v
        ] == ["E10", "E29", "E73"]
        assert (
            "NOS" in cells["J10"]
            and "J29" not in cells
            and cells["G73"] == "EWS-NR4A3"
            and cells["J73"] == cells["E73"]
        )
    print("Raw sources and supplement verified")


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]).resolve())
