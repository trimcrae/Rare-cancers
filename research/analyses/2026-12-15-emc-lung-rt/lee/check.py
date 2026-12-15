"""Check labeled lung results, overlap bounds and two reviews. No network calls."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

base = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Use ordinary Python without -O")


def txt(x):
    return " ".join("".join(x.itertext()).split())


def table(t, key):
    return [[txt(c) for c in r] for r in t.findall(f'.//table-wrap[@id="{key}"]//tr')]


def cells(path):
    with ZipFile(path) as z:
        t = ET.fromstring(z.read("word/document.xml"))
        return [[txt(c) for c in r.findall("{*}tc")] for r in t.findall(".//{*}tr")]


def n(v):
    return int(v.split()[0])


def extract(raw):
    l, d, a, r = [
        ET.parse(raw / k)
        for k in ["PMC10105948", "PMC5901828", "PMC12701755", "PMC12804006"]
    ]
    x = table(l, "Tab1")
    y = table(l, "Tab2")
    z = table(d, "tab1")
    more = table(d, "tab3")
    arm = table(a, "TAB1")
    assert (
        "Histology" in x[20][0] and "Total number of treated lung lesions" in x[52][0]
    )
    assert "Histologic diagnosis" in arm[16][0]
    assert "Primary tumor histology" in z[3][0]
    assert all("myxoid" not in txt(t.find("body")).lower() for t in [d, l])
    assert not d.findall(".//supplementary-material") and not a.findall(
        ".//supplementary-material"
    )
    assert len(l.findall(".//supplementary-material")) == 1
    assert "44 who were previously reported by Lindsay" in txt(a.find("body"))
    assert "A total of 20 patients were excluded" in txt(a.find("body"))
    assert "6 of 177 pulmonary nodules" in txt(d.find("body"))
    assert "Twenty patients (27%)" in txt(d.find(".//abstract"))
    assert "12 patients (27%)" in txt(d.find("body"))
    assert "3-year LCpT and LCpP rates for the whole cohort was 73.6% and 78.1%" in txt(
        l.find("body")
    )
    assert "78.1 %−98.5 %" in txt(r.find("body"))
    assert "Crude rate 95%" in txt(l.find('.//table-wrap[@id="Tab5"]'))
    supp = cells(raw / "supp")
    assert "71" in supp[0][1]
    review = cells(raw / "mmc5.docx")
    assert review[1][13] == "LC SBRT [%]"
    assert "84.6 (2 yr) / 78.1 (3 yr)" in review[10][13]
    assert review[27][13] == "95.0 (1 yr)"
    return {
        "Lee_people_by_treated_lesions": {r[0]: n(r[1]) for r in x[53:58]},
        "Lee_histology": {r[0]: n(r[1]) for r in x[21:33]},
        "Lee_low_high_BED_last_response": {
            r[0]: [n(v) for v in r[1:3]] for r in y[-4:]
        },
        "Lee_supplement_tumors_in_table_order": [n(r[1]) for r in supp[1:]],
        "Lindsay_histology": {r[0]: n(r[1]) for r in z[4:16]},
        "Lindsay_patients_rounds_2_3": [n(i) for i in more[1][1:]],
        "Lindsay_nodules_rounds_2_3": [n(i) for i in more[2][1:]],
        "Armington_histology_both_surgery_SBRT": {
            r[0]: [n(v) for v in r[1:4]] for r in arm[17:]
        },
    }


def verify_raw(raw, data):
    from lxml import html

    sources = json.loads((base / "sources.json").read_text())
    for k, v in sources.items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    assert data == extract(raw)
    for k in ["upA", "upD2", "upL"]:
        assert json.loads((raw / k).read_bytes())["message"]["total-results"] == 0
    for k in ["q0", "q1", "q2"]:
        query = json.loads((raw / k).read_bytes())["esearchresult"]
        assert len(query["idlist"]) == int(query["count"])
    q = {
        p
        for k in ["q0", "q1", "q2"]
        for p in json.loads((raw / k).read_bytes())["esearchresult"]["idlist"]
    }
    assert q == {
        r.text
        for r in ET.parse(raw / "pub").findall("./PubmedArticle/MedlineCitation/PMID")
    }
    assert any(
        x["id"] == "41393724"
        for x in json.loads((raw / "eD").read_bytes())["citationList"]["citation"]
    )
    sing = html.parse(str(raw / "pmc121"))
    (row,) = [r for r in sing.xpath('//*[@id="T1"]//tr') if "Lindsay" in txt(r)]
    assert "63.3%" in txt(row[8]) and "87%" in txt(row[7])

    def pdf(name):
        return " ".join(
            subprocess.check_output(
                ["pdftotext", "-layout", str(raw / name), "-"], text=True
            ).split()
        )

    lee = pdf("PMC10105948pdf")
    assert "20 (51.3%)" in lee and "39 patients and 71 lesions" in lee
    lindsay = pdf("PMC5901828pdf")
    assert "Twenty patients (27%)" in lindsay and "82% at two years" in lindsay
    assert "Median overall survival was 63.3" in lindsay
    assert "of 177" in lindsay
    assert "Myxoid chondrosarcoma (extraskeletal) 0 (0.0%) 1 (2.9%) 0 (0.0%)" in pdf(
        "flpdf"
    )


def verify(data):
    p = data["Lee_people_by_treated_lesions"]
    assert sum(p.values()) == 39 and sum(int(k) * v for k, v in p.items()) == 75
    hist = data["Lee_histology"]
    assert sum(hist.values()) == 39 and hist["Chondrosarcoma"] == 2
    resp = data["Lee_low_high_BED_last_response"]
    assert [sum(v) for v in zip(*resp.values(), strict=True)] == [29, 42]
    assert [sum(x) for x in resp.values()] == [42, 9, 13, 7]
    supp = data["Lee_supplement_tumors_in_table_order"]
    assert len(supp) == 19 and [sum(supp[:9]), sum(supp[9:])] == [42, 29]
    hist = data["Lindsay_histology"]
    assert (
        sum(hist.values()) == 44
        and hist["Chondrosarcoma"] == 1
        and hist["UPS/MFH"] == 21
    )
    assert data["Lindsay_patients_rounds_2_3"] == [12, 5]
    assert data["Lindsay_nodules_rounds_2_3"] == [20, 6]
    assert [round(100 * k / 44) for k in (12, 20)] == [27, 45]
    assert [round(100 * (1 - 6 / k)) for k in (117, 177)] == [95, 97]
    arm = data["Armington_histology_both_surgery_SBRT"]
    assert [sum(r) for r in zip(*arm.values(), strict=True)] == [37, 34, 28]
    assert arm["Myxoid chondrosarcoma (extraskeletal)"] == [0, 1, 0]
    assert arm["Mesenchymal chondrosarcoma (extraskeletal)"] == [0, 1, 0]
    assert 75 + 44 - 20 == sum(sum(r) for r in arm.values())
    retained = {44 - x for x in range(21) if 44 - x <= 37 + 28 and 75 - (20 - x) >= 34}
    assert (min(retained), max(retained)) == (24, 44)


if __name__ == "__main__":
    data = json.loads((base / "tables.json").read_text())
    verify(data)
    if len(sys.argv) > 1:
        verify_raw(Path(sys.argv[1]), data)
    print(
        "Lee: 75 vs 71. Lindsay: 12 people, 20 nodules. Armington: 24–44 conditional overlap."
    )
