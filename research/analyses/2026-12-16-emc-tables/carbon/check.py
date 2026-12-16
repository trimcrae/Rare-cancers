"""Recheck Pestana et al. from transcribed values or verify the source archive."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOI = "10.1016/j.ijpt.2024.100636"
XML = "PMC11663967.1.xml"
PDF = "PMC11663967.1.pdf"
S2_HASH = "3e554c385118dd7f408ef297ce6bfe06812eeda2d2287e0fac2c1efcce448bdc"
S2_SCALE = D("60.00")  # Manually read at top right of original Figure S2.


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def text(el):
    return " ".join("".join(el.itertext()).split())


def verify_rows(rows):
    assert [r["patient"] for r in rows] == list("12345")
    assert [r["patient"] for r in rows if r["emc"] == "1"] == ["2"]
    assert [r["distribution"] for r in rows] == ["S1", "S2", "S3", "S4", "S5"]
    assert [r["dvh"] for r in rows] == ["S6", "", "S7", "S8", "S9"]
    assert [r["goal_table"] for r in rows] == ["S1", "", "S2", "S3", "S4"]
    ratios = {}
    for r in rows:
        product = D(r["per_fraction_gy"]) * int(r["fractions"])
        total = D(r["total_gy_rbe"])
        ratios[r["patient"]] = total / product
        print(
            f"Patient {r['patient']} ({r['ion']}), product {product}, stated {total}, difference {total - product}"
        )
        if r["emc"] == "1":
            assert product == S2_SCALE
            assert total - product == 6
            assert total / int(r["fractions"]) == D("3.3")
            assert total / D(r["per_fraction_gy"]) == 22
    assert list(ratios.values()) == [1, D("1.1"), 1, 1, 1]
    print(
        f"Patient 2 requires ratio {ratios['2']}. The manually read display reference is {S2_SCALE} Gy (RBE)."
    )
    print("Captioned goal tables and histograms cover 1, 3, 4 and 5.")


def verify_tables(q, archive, rows):
    assert q.findtext('.//article-id[@pub-id-type="doi"]') == DOI
    t1 = q.find('.//table-wrap[@id="tbl0005"]')
    table = t1.findall(".//tbody/tr")
    assert len(table) == len(rows)
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(archive / PDF), "-"]
    ).decode("utf-8")
    pairs = re.findall(
        r"(Carbon|Protons)\s+([\d.]+) Gy × (\d+) fractions[^\n]*\n\s*= ([\d.]+) Gy \(RBE\)",
        pdf.split("\f")[1],
    )
    assert len(pairs) == 5
    for x, r, vals in zip(table, rows, pairs):
        assert text(x[0]) == r["patient"] and text(x[1]) == r["ion"]
        assert vals == tuple(
            r[k] for k in ("ion", "per_fraction_gy", "fractions", "total_gy_rbe")
        )
        assert re.findall(r"[\d.]+", text(x[2])) == list(vals[1:])
        assert (text(x[-1]).lower() == "extraskeletal myxoid chondrosarcoma") == bool(
            int(r["emc"])
        )
    page = pdf.split("\f")[1]
    assert re.search(
        r"2\s+Carbon\s+3 Gy × 20 fractions[^\n]*Extraskeletal myxoid\s+= 66 Gy \(RBE\)[^\n]*chondrosarcoma",
        page,
    )
    assert "first patient" in text(q.find('.//table-wrap[@id="tbl0010"]/caption'))
    assert any(
        "other patients" in text(p) and "same patient" in text(p)
        for p in q.findall(".//body//p")
    )


def verify_suppl(q, archive, rows):
    xml = archive / "mmc1.docx"
    assert xml.read_bytes() == (archive / "publisher.docx").read_bytes()
    with zipfile.ZipFile(xml) as z:
        doc = ET.fromstring(z.read("word/document.xml"))[0]
        rels = {
            x.get("Id"): x.get("Target")
            for x in ET.fromstring(z.read("word/_rels/document.xml.rels"))
        }
        seen = {}
        for idx, p in enumerate(doc):
            m = re.match(r"(Table|Figure) S(\d+)\..*?the (\w+) patient", text(p))
            if not m:
                continue
            what, num, order = m.groups()
            field = (
                "goal_table"
                if what == "Table"
                else "distribution"
                if int(num) <= 5
                else "dvh"
            )
            i = ("first", "second", "third", "fourth", "fifth").index(order)
            assert (i, field) not in seen
            seen[i, field] = "S" + num
            if (what, num) == ("Figure", "2"):
                blip = doc[idx - 1].find(".//{*}blip")
                target = rels[
                    next(v for k, v in blip.attrib.items() if k.endswith("}embed"))
                ]
                assert target == "media/image2.png"
                assert digest(z.read("word/" + target)) == S2_HASH
        assert seen == {
            (i, key): r[key]
            for i, r in enumerate(rows)
            for key in ["distribution", "dvh", "goal_table"]
            if r[key]
        }
        first = doc.findall("{*}tbl")[0]
        data = [
            [text(cell).replace(" ", "") for cell in r.findall("{*}tc")]
            for r in first.findall("{*}tr")[1:]
        ]
        main = q.find('.//table-wrap[@id="tbl0010"]')
        assert len(data) == 4
        assert data == [
            [text(cell).replace(" ", "") for cell in row]
            for row in main.findall(".//tbody/tr")
        ]


def verify_archive(archive, sources, rows):
    for src in sources["routes"]:
        if "sha256" in src:
            assert digest((archive / src["file"]).read_bytes()) == src["sha256"], src[
                "file"
            ]
    q = ET.parse(archive / XML)
    verify_tables(q, archive, rows)
    verify_suppl(q, archive, rows)
    assert not ET.parse(archive / "pubmed.xml").findall(".//CommentsCorrections")
    assert (
        json.loads((archive / "cross_notice.json").read_bytes())["message"][
            "total-results"
        ]
        == 0
    )
    cited = set(
        json.loads((archive / "pmc_cite.json").read_bytes())["linksets"][0][
            "linksetdbs"
        ][0]["links"]
    )
    assert cited == {
        r["id"]
        for r in json.loads((archive / "epmc_retry.json").read_bytes())["citationList"][
            "citation"
        ]
    }
    assert cited == {
        r["ids"]["pmid"].split("/")[-1]
        for r in json.loads((archive / "oa_cited.json").read_bytes())["results"]
    }
    assert len(cited) == 5
    for ref in sources["records"]:
        if ref.get("pubmed", "").rstrip("/").split("/")[-1] in cited:
            cited_q = ET.parse(archive / ref["archive"])
            cited_doi = (
                DOI
                if ref["archive"] != "PMC12754733.xml"
                else "10.1016/j.ijpt.2024.100242"
            )
            assert any(cited_doi in text(x) for x in cited_q.findall(".//ref"))
    print(
        "Archive hashes, PDF, XML, DOCX captions, manually read image identity, Table 2, notice and citation links verified."
    )


if __name__ == "__main__":
    rows = read("plan_rows.csv")
    checks = read("checks.csv")
    assert all(None not in r and all(r.values()) and r["report"] == DOI for r in checks)
    assert len({r["id"] for r in checks}) == len(checks)
    sources = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))
    verify_rows(rows)
    if len(sys.argv) > 1:
        verify_archive(Path(sys.argv[1]), sources, rows)
