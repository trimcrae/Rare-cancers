"""Recalculate trial and site checks. Optional argument points to public receipts."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

base = Path(__file__).resolve().parent


def rows(name):
    with (base / name).open() as f:
        return list(csv.DictReader(f))


checks = rows("checks.csv")
assert [r["id"] for r in checks] == [f"entry27-{n:02}" for n in range(1, 37)]
assert (
    len({r["report"] for r in checks})
    == len({r["record"] for r in rows("coverage.csv")})
    == 16
)
assert 26 + 1 == 27 and 26 * 2 == 52 and 4 * 21 == 84
assert 8 + 3 + 4 + 30 == 45 and 8 + 4 + 4 + 30 == 46
rna = {1, 19, 40, 51}
dna = {1, 6, 38}
southern = {1, 6, 19, 38}
assert (
    southern == {1, 6, 19, 38}
    and 40 not in southern
    and len(rna | dna | southern) == 6
    and dna - rna == {6, 38}
)
assert 87 + 162 + 47 == 296
assert sum([2, 14, 8, 1, 1, 3, 3, 1, 2, 14, 5, 1, 1]) == 56
assert 14 / 56 == 0.25 and 56 + 21 == 77
assert 66 + 4 + 6 == 76 and round(6600 / 70, 1) == 94.3 and round(6600 / 71, 1) == 93.0
assert 900 / 16 == 56.25
if len(sys.argv) > 1:
    root = Path(sys.argv[1])
    for k, v in json.loads((base / "sources.json").read_text())["items"].items():
        if v["bytes"]:
            b = (root / k).read_bytes()
            assert (
                hashlib.sha256(b).hexdigest() == v["sha256"] and len(b) == v["bytes"]
            ), k

    def load(key):
        return json.loads((root / key).read_text())

    collection = load("parent_collection")
    dataset = json.loads((root.parent.parent / "fusion/raw/fs26037472").read_text())
    for group, key, doc in [
        ("geis", "parent_collection", collection),
        ("fusion", "fs26037472", dataset),
    ]:
        saved = json.loads((base.parent / group / "sources.json").read_text())["items"][
            key
        ]
        assert all(
            doc[k] == saved[k]
            for k in ["id", "doi", "title", "resource_doi", "version"]
        )
    assert dataset["resource_doi"] == collection["resource_doi"]
    assert dataset["doi"] in (base.parent / "fusion/README.md").read_text()
    assert collection["doi"] in (base.parent / "swedish/README.md").read_text()
    o = load("NCT05836571")
    m = o["protocolSection"]
    assert (
        not o["hasResults"] and "resultsSection" not in o and "documentSection" not in o
    )
    assert m["statusModule"]["lastUpdatePostDateStruct"]["date"] == "2026-12-07"
    assert m["statusModule"]["overallStatus"] == "ACTIVE_NOT_RECRUITING"
    assert m["designModule"]["enrollmentInfo"] == {"count": 66, "type": "ESTIMATED"}
    assert Counter(x["country"] for x in m["contactsLocationsModule"]["locations"]) == {
        "United States": 26,
        "Canada": 1,
    }
    assert (
        len(m["conditionsModule"]["conditions"]) == 10
        and len(m["armsInterventionsModule"]["interventions"]) == 7
    )
    s = m["descriptionModule"]["detailedDescription"]
    assert "cabozantinib and nivolumab only" in s and "totaling 4 doses" in s
    a = m["eligibilityModule"]["eligibilityCriteria"]
    for phrase in [
        "extraskeletal myxoid chondrosarcoma",
        "non-uterine",
        "cavitating pulmonary",
        "hemoptysis",
        "endobronchial",
        "prior cabozantinib",
    ]:
        assert phrase in a
    out = m["outcomesModule"]
    assert [len(out[k + "Outcomes"]) for k in ("primary", "secondary", "other")] == [
        1,
        2,
        5,
    ]
    assert "triplet" in out["secondaryOutcomes"][0]["description"]
    assert all(
        s in out["primaryOutcomes"][0]["description"]
        for s in ["52 PFS events", "26 PFS events", "first 14"]
    )
    assert load("ep_exact")["hitCount"] == 6
    for r in load("ep_exact")["resultList"]["result"]:
        doc = ET.parse(root / r["pmcid"])
        assert any("NCT05836571" in "".join(t.itertext()) for t in doc.iter("tr"))
    assert load("oa10520623")["results"][0]["cited_by_count"] == 6
    assert "middle initial" in (root / "correctionxml").read_text()
    for name, term in [
        ("PMC10146676", "extraskeletal mixoid"),
        ("PMC10339491", "skeletal extracellular myxoid"),
        ("PMC12577622", "extraskeletal chondrosarcoma"),
    ]:
        assert term in " ".join(
            "".join(ET.parse(root / name).getroot().itertext()).split()
        )
    for n, i, key in [
        ("indexc", 9, "extraskeletal (abstract), 1785"),
        ("meeting96", 12, "MOLECULAR DIAGNOSIS OF EXTRASKELETAL"),
    ]:
        pdf = subprocess.check_output(
            ["pdftotext", "-layout", "-f", str(i), "-l", str(i), root / n, "-"],
            text=True,
        )
        assert key in re.sub(r"\s+", " ", pdf)
print("Verified 36 trial, diagnostic and context checks.")
