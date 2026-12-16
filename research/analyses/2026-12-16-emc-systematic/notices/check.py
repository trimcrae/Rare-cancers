"""Audit recorded links offline, or also replay against the two sibling raw caches."""

import csv
import hashlib
import html
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(t):
    return " ".join(t.split())


def verify(archive, m):
    files = {}
    for k, row in m["files"].items():
        if "missing" in row:
            continue
        f = archive / k if "/" not in k else archive.parent.parent / k
        assert digest(f) == row["sha256"]
        files[k] = f
    parents = {}
    found = {}
    for k, p in files.items():
        if not k.startswith("search/raw/"):
            continue
        for article in ET.parse(p).getroot():
            pmid = article.findtext("./MedlineCitation/PMID")
            for c in article.findall(".//CommentsCorrections[@RefType='ErratumIn']"):
                found[pmid] = {
                    "citation": c.findtext("RefSource"),
                    "pmid": c.findtext("PMID"),
                    "note": c.findtext("Note"),
                    "source": p.name,
                }
                parents[pmid] = article
    assert found == m["ErratumIn"]
    assert "chondroid lipoma" in parents["10524534"].findtext(".//AbstractText").lower()
    assert "Meis-Kindblom JM" in found["11156374"]["note"]
    assert (
        parents["11156374"].findall(".//AuthorList/Author/LastName")[2].text
        == "Meis-Kindblom"
    )
    assert parents["29381948"].findtext(".//AuthorList/Author/LastName") == "Qin"
    assert ET.parse(files["s5708947.xml"]).findtext(".//contrib/name/surname") == "Qin"
    assert "Zhang should appear first" in plain(
        " ".join(ET.parse(files["n5815816.xml"]).getroot().itertext())
    )
    for k, phrases in [
        ("s10726336", ["written consent was obtained"]),
        (
            "n10801126",
            [
                "Patient consent No.",
                "Competing Interests: No.",
                "Data availability",
                "Open Access Fund",
            ],
        ),
    ]:
        xml = plain(" ".join(ET.parse(files[k + ".xml"]).getroot().itertext()))
        pdf = plain(
            subprocess.check_output(
                ["pdftotext", "-layout", str(files[k + ".pdf"]), "-"], text=True
            )
        )
        for t in phrases:
            assert t in xml and t in pdf, t
    notice = plain(
        html.unescape(re.sub("<[^>]+>", " ", files["n8451045.html"].read_text()))
    )
    assert (
        "PRJNA692081" in notice
        and "item/9167" in notice
        and "raw sequence reads" in notice
    )
    assert "item/9167" in files["s6766969.xml"].read_text()
    bp = ET.parse(files["bp.xml"])
    assert (
        bp.findtext(".//Project_Acc") == "PRJNA692081"
        and "Extraskeletal myxoid chondrosarcoma"
        in bp.findtext(".//Project_Description")
        and bp.findtext(".//Project_Data_Type") == "Raw sequence reads"
    )
    assert (
        "10.1016/s1470-2045(19)30319-5"
        == json.loads(files["ct.json"].read_text())["message"]["update-to"][0]["DOI"]
    )
    x = ET.parse(files["n31579002.xml"]).getroot()
    assert any(
        z.findtext("./MedlineCitation/PMID") == "31579002"
        and z.findtext(".//CommentsCorrections[@RefType='ErratumFor']/PMID")
        == "31331701"
        for z in x
    )
    aliases = m["other"]["23230139"]["aliases"]
    t = [json.loads(files[k].read_text())["message"] for k in ["old.json", "dmfr.json"]]
    assert [z["DOI"] for z in t] == aliases and t[0]["title"] == t[1]["title"]
    assert all(
        k in files["neck_oai.xml"].read_text()
        for k in ("23230139", "PMC5083120", "PMC3578238", *aliases)
    )
    assert all(k in files["dmfr_original.xml"].read_text() for k in aliases)
    assert "corrected-article" in files["dmfr_original.xml"].read_text()
    print("Verified public inputs and document checks")


def main():
    m = json.loads((ROOT / "sources.json").read_text())
    checks = ROOT / "checks.csv"
    rows = list(csv.DictReader(checks.read_text().splitlines()))
    assert digest(checks) == m["checks_sha256"]
    assert len(rows) == len({r["id"] for r in rows}) == 9
    assert len(m["ErratumIn"]) == 6 and {r["report"] for r in rows} == set(
        m["ErratumIn"]
    ) | set(m["other"])
    assert {r["status"] for r in rows} == {
        "compatible",
        "unresolved",
        "publicly_corrected",
    }
    assert all(
        x["url"].startswith("https://") and (x.get("missing") or len(x["sha256"]) == 64)
        for x in m["files"].values()
    )
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]).resolve(), m)
    print("Verified six linked records plus one additional case, nine tests")


if __name__ == "__main__":
    main()
