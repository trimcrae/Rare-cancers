"""Check extracted counts offline or verify source copies with lxml and pdftotext."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent


def compact(s):
    return " ".join(unicodedata.normalize("NFKC", s).split())


def verify(raw, prose, labels):
    from lxml import etree, html

    def content(node):
        return compact(" ".join(node.itertext()))

    def pdf(name, page):
        return subprocess.check_output(
            [
                "pdftotext",
                "-layout",
                "-f",
                str(page),
                "-l",
                str(page),
                str(raw / name),
                "-",
            ],
            text=True,
        )

    def read(name):
        return json.loads((raw / name).read_bytes())

    for name, item in json.loads((HERE / "sources.json").read_text()).items():
        assert (
            hashlib.sha256((raw / name).read_bytes()).hexdigest() == item["sha256"]
        ), name

    koh = html.parse(str(raw / "o71"))
    h = content(koh.getroot())
    page = pdf("kfull", 3)
    # Prose runs down the left column. Restore hyphenated words at line ends.
    left = "\n".join(line[:80].strip() for line in page.splitlines())
    p = compact(left.replace("-\n", ""))
    for doc in h, p:
        assert all(f"{k} ({v})" in doc for k, v in prose.items())
    for doc in h, compact(pdf("kfull", 2)):
        assert "Eighteen patients were treated with oral pazopanib" in doc
        assert "One patient was treated with sunitinib" in doc
    rows = koh.find(".//table").findall(".//tr")[1:]
    assert len(rows) == 19
    for idx, row in enumerate(rows, 1):
        cells = [content(i) for i in row.findall("td")]
        assert len(cells) == 6 and cells[:2] == [str(idx), labels[idx]]
        assert content(row) in [compact(line) for line in page.splitlines()]
    assert "14 Myxo Vertebral lesions MUT MUT 92" in h

    data = etree.parse(str(raw / "case.xml"))
    tables = [content(i) for i in data.findall(".//table-wrap")]
    assert (
        "2 Extraskeletal myxoid chondrosarcoma Sunitinib, radiation, nivolumab 19 SD"
        in tables[0]
    )
    assert "2 Extraskeletal myxoid chondrosarcoma PD 2" in tables[2]
    assert any(
        content(row).startswith("Patient 2 ") and "EWSR1-NR4A3" in content(row)
        for row in data.findall(".//table-wrap")[3].findall(".//tr")
    )
    assert (
        "At the time of progression, all eight evaluable patients continued on pazopanib"
        in content(data.getroot())
    )
    assert "Other 17 (35) 9 (22)" in content(
        etree.parse(str(raw / "o34.xml")).find(".//table-wrap")
    )
    other = content(etree.parse(str(raw / "o35.xml")).find(".//table-wrap-foot"))
    assert all(
        x in other
        for x in [
            ", chondrosarcoma ( n = 1)",
            "mesenchymal chondrosarcoma ( n = 1)",
            "myxoid sarcoma ( n = 1)",
        ]
    )
    assert "Treatment received prior to pazopanib is shown in Table 1" in content(
        data.getroot()
    )
    assert not read("ocr")["message"]["relation"]
    pm = etree.parse(str(raw / "puboha"))
    assert (
        len(pm.findall(".//PubmedArticle"))
        == int(read("puboh")["esearchresult"]["count"])
        == 21
    )
    match = pm.xpath('//MedlineCitation[PMID="26646755"]')
    assert len(match) == 1 and match[0].find(".//CommentsCorrections") is None
    assert read("ept")["hitCount"] == 7
    assert [read(key)["hitCount"] for key in ["ep1", "ep2"]] == [94, 70]

    criterion = "Patients who have received previous antiangiogenic agents."
    assert "3. " + criterion in compact(pdf("a.pdf", 3))
    assert (
        criterion
        in read("ct")["protocolSection"]["eligibilityModule"]["eligibilityCriteria"]
    )
    for key in ["it", "es", "fr"]:
        country = content(html.parse(str(raw / key)).getroot())
        assert (criterion if key != "fr" else "Prior antiangiogenic agents") in country
    interim = read("jco")["message"]["abstract"]
    assert "24 advanced EMC pts entered" in interim
    assert "18 (86%) naive; 2 (9%) 1 line, 1 (5%)" in interim
    mature = next(
        a for a in read("ep2")["resultList"]["result"] if a["id"] == "31331701"
    )["abstractText"]
    assert "26 patients entered the study and started pazopanib" in mature
    assert (
        "22 patients" in mature
        and "four (18%" in mature
        and "had a RECIST objective response" in mature
    )
    assert "antiangiogenic lines were reported in 11 of 52 patients" in compact(
        pdf("imms.pdf", 9)
    )
    assert "Extraskeletal myxoid chondrosarcoma 0 4 (7)" in content(
        etree.parse(str(raw / "54.xml")).getroot()
    )
    assert (
        "Previous therapy with antiangiogenics is allowed."
        in read("ct2")["protocolSection"]["eligibilityModule"]["eligibilityCriteria"]
    )
    assert (
        "(6/23) previously treated with antiangiogenic"
        in read("jco2025")["message"]["abstract"]
    )

    assert "7mos vs 13 mos, p = 0.11" in read("jco2025")["message"]["abstract"]


def main():
    with (HERE / "labels.csv").open() as f:
        rows = list(csv.DictReader(f))
    prose = {r["results"]: int(r["count"]) for r in rows if r["results"]}
    labels = {int(i): r["table1"] for r in rows for i in r["rows"].split()}
    assert sum(prose.values()) == sum(len(r["rows"].split()) for r in rows) == 19
    assert set(labels) == set(range(1, 20))
    assert prose["myxoid chondrosarcoma"] == 2
    assert not any(
        re.search("myxoid chondro", v, re.IGNORECASE) for v in labels.values()
    )
    assert [k for k, v in labels.items() if v == "Myxo"] == [14]
    assert [k for k, v in labels.items() if v == "Mesenchymal chondro"] == [3, 16]
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), prose, labels)
        print("Source digests, two formats and selected study details checked.")
    print(
        "19 in Results, 19 in Table 1. Two myxoid chondrosarcomas in prose, zero explicitly labelled rows."
    )


if __name__ == "__main__":
    main()
