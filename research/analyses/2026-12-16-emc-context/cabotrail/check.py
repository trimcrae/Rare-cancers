"""Run with an optional directory of raw source inputs."""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
m = json.loads((HERE / "sources.json").read_text())
safety = m["primarycr"]["safety"]
assert "hypertension (7.4%) and neutropenia (16.7%)" in safety
assert len(m["pids"]["records"]) == 7
assert sum(v.get("n", 0) for k, v in m.items() if k.startswith("cr")) == 320
assert sum(v.get("n", 0) for k, v in m.items() if k.startswith("oa-author")) == 24
assert sum(v.get("n", 0) for k, v in m.items() if re.fullmatch(r"[oq]\d", k)) == 70
assert m["oa-cites"]["n"] == 31 and m["ref2020"]["n"] == 66
print("Search totals and Crossref abstract extract verified")
if len(sys.argv) > 1:
    from lxml import etree

    root = Path(sys.argv[1])

    def read(k):
        return json.loads((root / k).read_text())

    def pdf(k):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(root / k), "-"], text=True
        )

    for k, v in m.items():
        if "sha256" not in v:
            continue
        assert hashlib.sha256((root / k).read_bytes()).hexdigest() == v["sha256"], k
        if "n" in v:
            hits = (
                read(k)["message"]["items"]
                if k.startswith("cr")
                else read(k)["results"]
            )
            assert len(hits) == v["n"]
    pubs = etree.parse(str(root / "pids"))
    ids = set().union(
        *(read(k)["esearchresult"]["idlist"] for k in ["se1", "se2", "p2"])
    )
    assert (
        ids
        == set(m["pids"]["records"])
        == set(pubs.xpath("//MedlineCitation/PMID/text()"))
    )
    assert safety in read("primarycr")["message"]["abstract"]
    assert safety in pubs.xpath(
        'string(//MedlineCitation[PMID="34716194"]/Article/Abstract)'
    )
    thy = pdf("thyroid")
    assert "NCT01755195" in thy
    durations = re.findall(r"\bSarcoma\s+Normal\s+(\d+)\s", thy)
    assert sorted(map(int, durations)) == [4, 28, 49, 56, 56, 56, 84, 112, 116, 196]
    assert not re.search(r"chondrosarcoma|\bEMC\b", thy, re.IGNORECASE)
    paper = etree.parse(str(root / "paper"))
    body = paper.xpath("string(//body)")
    assert "January 2017 to June 2025" in body
    assert "34716194" in paper.xpath('string(//ref[@id="CR22"])')
    assert not re.search(r"extraskeletal myxoid|\bEMC\b|NR4A3", body, re.IGNORECASE)
    assert "chondrosarcoma" in body.lower()
    p = pdf("newpdf")
    assert re.search(r"24–25.+Chondrosarcoma\s+6\.1; 14\.5", p)
    assert "54 evaluable patients with advanced sarcoma" in p
    abstract = read("asconew")["message"]["abstract"]
    for phrase in [
        "105 eligible patients",
        "3.3 months",
        "7.6%",
        "40.0%",
        "chondrosarcoma",
    ]:
        assert phrase in abstract and phrase in (
            body + paper.xpath("string(//abstract)")
        ), phrase
    print("Raw receipts, two abstract copies, early trial and Stanford report verified")
