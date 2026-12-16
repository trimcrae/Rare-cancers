"""Verify the citation ledger. Optional argument is a folder of original source files."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = json.loads((HERE / "sources.json").read_text())
REF = "10.3390/jcm9041209"


def verify(folder, rows):
    for key, item in INDEX.items():
        data = (folder / key).read_bytes()
        assert hashlib.sha256(data).hexdigest() == item["sha256"], key

    def load(key):
        return json.loads((folder / key).read_text())

    pmids = {r["pmid"] for r in rows}
    dois = {r["doi"] for r in rows}
    assert load("pub")["linksets"][0]["linksetdbs"][0]["links"] == ["40145751"]
    ep = load("epcs")
    assert (
        ep["hitCount"] == 1 and ep["resultList"]["result"][0]["pmcid"] == "PMC12199588"
    )
    assert set(map(str, load("icite")["data"][0]["cited_by"])) == pmids
    assert {x["externalIds"]["DOI"] for x in load("s2")["citations"]} == dois
    assert {x["citing"].split("doi:")[1].split()[0] for x in load("oc")} == dois
    assert load("op")["cited_by_count"] == 4
    d = ET.parse(folder / "PMC12199588")
    (key,) = [i.get("id") for i in d.findall(".//ref") if REF in "".join(i.itertext())]
    assert key == "kjm270014-bib-0023"
    refs = [x for x in d.findall(".//body//xref") if key in x.get("rid", "").split()]
    (hit,) = refs
    (discussion,) = [
        s for s in d.findall(".//body//sec") if s.findtext("title") == "Discussion"
    ]
    p = discussion.findall("p")[3]
    assert hit in p.findall(".//xref")
    text = " ".join("".join(p.itertext()).split())
    assert text.startswith("The size of pulmonary nodules") and "22, 23, 24, 25" in text
    assert not any(
        word in text.lower() for word in ("52.4", "3.2", "shape", "roc", "margin")
    )
    print("Review the citation in context", text.split(". ")[0])
    c = load("cross")["message"]
    assert c["DOI"] == "10.1016/j.suronc.2021.101532"
    (r,) = [r for r in c["reference"] if r.get("DOI") == REF]
    assert r["key"].endswith("_bib31")
    assert ET.parse(folder / "pub2").findtext(".//PMID") == "33639455"


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    with (HERE / "passages.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert [r["pmid"] for r in rows] == ["40145751", "33639455"]
    for r, expected in zip(rows, ["no", "unknown"], strict=True):
        assert all(
            r[name] == expected for name in ("margin_52_4", "mean_3_2", "roc", "shape")
        )
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), rows)
    print("Two identified citations. One passage verified, one unavailable.")


if __name__ == "__main__":
    main()
