"""Screen GEIS-32 reports for symptom language. The input texts overlap."""

import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sources = json.loads(Path(__file__).with_name("sources.json").read_text())
terms = re.compile(
    r"clinical benefit|CBR|symptom|quality of life|patient.reported", re.IGNORECASE
)
articles = {
    "41537707",
    "41055792",
    "36077723",
    "35965642",
    "35864381",
    "32066540",
    "31331701",
    "30578023",
}


def verify(root):
    for k, d in sources.items():
        if d["status"] == 200:
            assert hashlib.sha256((root / k).read_bytes()).hexdigest() == d["sha256"], k
    assert (
        set(json.loads((root / "g32pub").read_text())["esearchresult"]["idlist"])
        == articles
    )
    abstract = {
        a.findtext(".//PMID"): " ".join(
            "".join(e.itertext()) for e in a.iter("AbstractText")
        )
        for a in ET.parse(root / "g32abs").iter("PubmedArticle")
    }
    assert set(abstract) == articles
    for i in ("30578023", "32066540"):
        assert all(
            v in abstract[i]
            for v in [
                "Choi criteria",
                "NCT02066285",
                "at least 1 month of treatment",
                "at least one radiological assessment",
            ]
        )
    assert "RECIST" in abstract["31331701"]
    assert all(s and not terms.search(s) for s in abstract.values())
    for k in ["PMC9364178", "PMC9304060", "PMC9454647"]:
        body = " ".join("".join(ET.parse(root / k).find("body").itertext()).split())
        assert "NCT02066285" in body and not terms.search(body)
    records = json.loads((root / "sftcross").read_text())["message"]["items"]
    hits = {
        a["DOI"]: a["abstract"]
        for a in records
        if "NCT02066285" in a.get("abstract", "")
    }
    assert set(hits) == set(sources["sftcross"]["DOIs"]) and len(hits) == 6
    assert all(not terms.search(a) for a in hits.values())
    emc = json.loads((root / "sftemc").read_text())["message"]["abstract"]
    for t in ["20/24", "RECIST CR+PR+SD", "65% CBR"]:
        assert t in emc
    assert "symptom" not in emc.lower()
    assert "Restricted bitstream" in (root / "handle").read_text()
    assert json.loads((root / "data").read_text())["meta"]["total"] == 0
    print("Verified searches, abstracts, three article bodies and access records.")


if __name__ == "__main__":
    assert [
        (x, n)
        for n in range(1, 25)
        for x in range(n + 1)
        if 129 * n <= 200 * x < 131 * n
    ] == [(11, 17), (13, 20), (15, 23)]
    assert [13 - pr for pr in (0, 1)] == [13, 12]
    assert len(sources["g32abs"]["links"]) == 8
    assert len(sources["sftcross"]["DOIs"]) == 6
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print(
        "Only 13/20 gives 65% exactly among denominators 1–24. Two other fractions round to 65%."
    )
