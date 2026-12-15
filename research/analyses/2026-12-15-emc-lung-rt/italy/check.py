"""Audit Table 5, the mixed clinical cohorts and the trial record."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

root = Path(__file__).parent


def text(x):
    return " ".join("".join(x.itertext()).split())


def load(p):
    return json.loads(p.read_text())


def table(p):
    with p.open() as f:
        return list(csv.reader(f))[1:]


def denominators(n, v):
    # Round to nearest tenth with positive half ties rounded up.
    s = int(Decimal(v) * 10)
    return {d for d in range(n, 1001) if (2 * s - 1) * d <= 2000 * n < (2 * s + 1) * d}


def extract(raw):
    t = ET.parse(raw / "PMC11544818")
    refs = {r.get("id"): r for r in t.findall(".//ref")}
    pub = {
        x.findtext(".//PMID"): x
        for x in ET.parse(raw / "included").findall("PubmedArticle")
    }
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "PMC11544818pdf"), "-"], text=True
    )
    pairs = []
    for row in t.findall('.//table-wrap[label="Table 5"]//tbody/tr'):
        c = [text(e) for e in row]
        if "present" in c[0]:
            continue
        name, year, n = re.match(r"(\w+)\s*\((\d+)\) \[(\d+)\]", c[0]).groups()
        old = refs[row.find(".//xref").get("rid")]
        assert old.findtext("label").rstrip(".") == n
        wanted = "Gutkin" if name == "Gutik" else name
        [match] = [
            r
            for r in refs.values()
            if r.findtext(".//surname") == wanted and r.findtext(".//year") == year
        ]
        m = match.findtext("label").rstrip(".")
        pm = match.findtext('.//pub-id[@pub-id-type="pmid"]')
        art = pub[pm]
        assert (
            art.findtext(".//LastName") == wanted
            and art.findtext(".//PubDate/Year") == year
        )
        assert match.findtext('.//pub-id[@pub-id-type="doi"]') in [
            a.text for a in art.findall(".//PubmedData/ArticleIdList/ArticleId")
        ]
        patient_term = {"28": "Twenty-eight", "18": "Eighteen"}.get(c[1], c[1])
        assert patient_term + " patients" in text(art.find(".//Abstract"))
        assert re.search(re.escape(c[0]) + r"\s+" + c[1] + r"\s", pdf)
        for num, author in [(n, old.findtext(".//surname")), (m, wanted)]:
            assert re.search(r"(?m)^\s*" + num + r"\.\s+" + author + ",", pdf)
        pairs.append(
            [name, year, c[1], n, old.findtext(".//surname"), m, wanted, pm, c[-1]]
        )
    return pairs


def validate(raw):
    for key, m in load(root / "sources.json").items():
        if "sha256" in m:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == m["sha256"]
            ), key
    pmcs = {
        "PMC" + v
        for k in ["pmcs", "pmcn", "pmcnct", "pmcE", "pmc55"]
        for v in load(raw / k)["esearchresult"]["idlist"]
    }
    receipts = load(root / "sources.json")
    assert len(pmcs) == 54 and sum("sha256" in receipts[k] for k in pmcs) == 48
    assert extract(raw) == pairs
    longhi = ET.parse(raw / "PMC11544818")
    assert "Extra-skeletal Myxoid Chondrosarcoma5" in text(
        longhi.find('.//table-wrap[label="Table 2"]')
    )
    survival = text(longhi.find('.//table-wrap[label="Table 1"]'))
    assert re.search(
        "Survival from 1st SBRT.*37%.*Survival from 1st metastases.*49%", survival
    )
    assert "49% (5 years)" in text(longhi.find('.//table-wrap[label="Table 5"]'))
    assert "1992–2017" in text(
        ET.parse(raw / "PMC8028220").find('.//table-wrap[label="Table 3"]')
    )
    assert any(
        "Navarria" in text(tr) and "2008–2014" in text(tr)
        for tr in ET.parse(raw / "PMC10105948").findall(
            './/table-wrap[label="Table 5"]//tr'
        )
    )
    assert (
        "Istituto Clinico Humanitas"
        in load(raw / "reg")["protocolSection"]["identificationModule"]["organization"][
            "fullName"
        ]
    )
    allpub = {
        a.findtext(".//PMID"): a
        for a in ET.parse(raw / "p_all").findall("PubmedArticle")
    }
    assert set(allpub) == {
        pm for i in range(4) for pm in load(raw / f"q{i}")["esearchresult"]["idlist"]
    }
    assert [
        [k, text(v.find(".//ArticleTitle"))] for k, v in sorted(allpub.items())
    ] == table(root / "search.csv")
    abstracts = {
        k: text(v.find(".//Abstract"))
        for k, v in allpub.items()
        if v.find(".//Abstract") is not None
    }
    s = abstracts["31982870"]
    assert all(
        x in s
        for x in [
            "61 patients",
            "44 (66.7%)",
            "17 (25.8%)",
            "Twenty-nine (47.5%)",
            "32 (52.5%)",
            "chemotherapy and stereotactic radiotherapy",
            "55.1 vs. 13.1%",
        ]
    )
    assert "Bone Neoplasms" in [
        e.text for e in allpub["31982870"].findall(".//DescriptorName")
    ]
    assert "20.5% from sarcomas" in abstracts["28258344"]
    assert "154 patients" in abstracts["30048248"]
    assert "96.2% and 60.5%" in abstracts["25686482"]
    assert "65months" in abstracts["25686482"] and "21months" in abstracts["25686482"]
    assert all(
        x in abstracts["35987453"]
        for x in [
            "March 2015",
            "44 patients",
            "71 LMs",
            "98.5%",
            "up to 4",
            "treated lesions free from progression",
        ]
    )
    assert "46% (95% CI, 38%-55%)" in text(
        next(
            x
            for x in ET.parse(raw / "included").findall("PubmedArticle")
            if x.findtext(".//PMID") == "32588468"
        ).find(".//Abstract")
    )
    assert all(
        "myxoid chondrosarcoma" not in abstracts[k].lower()
        for k in ["31982870", "35987453", "25686482", "28258344", "30048248"]
    )
    reg = load(raw / "reg")
    info = reg["protocolSection"]
    assert not reg["hasResults"] and info["designModule"]["enrollmentInfo"] == {
        "count": 37,
        "type": "ACTUAL",
    }
    assert info["designModule"]["studyType"] == "OBSERVATIONAL"
    assert info["statusModule"]["startDateStruct"]["date"] == "2015-06-10"
    assert [(x["pmid"], x["type"]) for x in info["referencesModule"]["references"]] == [
        ("25686482", "BACKGROUND")
    ]
    for q in ["reg0", "reg1"]:
        assert [
            s["protocolSection"]["identificationModule"]["nctId"]
            for s in load(raw / q)["studies"]
        ] == ["NCT02561559"]
    assert "less than 4" in info["eligibilityModule"]["eligibilityCriteria"]
    assert (
        "patients free from progression"
        in info["outcomesModule"]["primaryOutcomes"][0]["description"]
    )
    with ZipFile(raw / "mmc5.docx") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
        cells = [
            [text(c) for c in row.findall("{*}tc")] for row in doc.findall(".//{*}tr")
        ][2:-1]
    assert cells[17][2:6] == ["61", "Chondrosarcoma", "29 / N/A", "32 / N/A"]
    assert cells[12][5] == "44 / 71" and "Chondrosarcoma" in cells[12][3]
    assert cells[34][11] == "14" and cells[34][13] == "96.2 (2 yr)"
    for id, tn, n, os in [
        ("10105948", "5", "22", "2-year 55.7%, 5-year 43.3%"),
        ("8702420", "3", "57", "56"),
        ("8508247", "1", "35", "96.2"),
    ]:
        art = ET.parse(raw / ("PMC" + id))
        assert any(
            "10.1016/j.ejca.2015.01.061" in text(r)
            and r.findtext("label").rstrip(".") == n
            for r in art.findall(".//ref")
        )
        assert any(
            "Navarria" in text(r)
            and "[" + n + "]" in text(r)
            and any(text(c) == os for c in r)
            for r in art.findall(f'.//table-wrap[label="Table {tn}"]//tr')
        )
    for k in ["lhupdate", "soci", "noci", "doci", "eoci2"]:
        assert load(raw / k)["message"]["total-results"] == 0
    print("Source hashes, PDF, XML, registry and review checked")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    pairs = table(root / "pairs.csv")
    assert len(pairs) == len({r[7] for r in pairs}) == 5
    assert all(
        int(r[3]) + 1 == int(r[5])
        and r[4] != r[6]
        and (r[0] == r[6] or (r[0], r[6]) == ("Gutik", "Gutkin"))
        for r in pairs
    )
    assert 44 + 17 == 61 == 29 + 32
    assert [round(100 * n / 61, 1) for n in (44, 17, 29, 32)] == [
        72.1,
        27.9,
        47.5,
        52.5,
    ]
    assert denominators(44, "66.7") & denominators(17, "25.8") == {66}
    assert denominators(29, "47.5") & denominators(32, "52.5") == {61}
    print(
        "5 of 5 external links displaced by one. Grade denominator 66, treatment denominator 61."
    )
    if len(sys.argv) > 1:
        validate(Path(sys.argv[1]))
