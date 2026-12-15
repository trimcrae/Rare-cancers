"""Check transcribed counts and final equation. Optional local raw source verification."""

import csv
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

here = Path(__file__).resolve().parent
src = json.loads((here / "sources.json").read_text())
with (here / "measurements.csv").open() as data:
    rows = list(csv.DictReader(data))
    assert [int(row["value"]) for row in rows] == [
        85,
        5,
        39,
        104,
        81,
        26,
        122,
        20,
        31,
        33,
        87,
        40,
        12,
        19,
    ]
    assert all(row["source"] in src for row in rows)
assert "38596626" in src["q5"]["ids"]
assert "11002829" in src["q2"]["ids"]
for i, n in enumerate([36, 2, 96, 148]):
    q = src[f"q{i}"]
    assert q["n"] == len(set(q["ids"])) == n
assert len(set(src["q0"]["ids"] + src["q1"]["ids"])) == 38
assert all(r["status"] == 200 and len(r["sha256"]) == 64 for r in src.values())
assert 93 + 39 == 132 and 96 + 39 == 135 and 135 - 24 == 111
assert 322 + 81 == 403 and 356 + 104 == 460
assert 12 + 6 + 2 + 6 == 26 and 20 - (4 + 3 + 2 + 2 + 2) == 7
assert 14 + 19 == 33 and 1 + 11 == 12 and 12 + 13 + 15 == 40
assert 95 + 27 == 122
# Match the entire rate formula, then its inputs and model output in the final STS block.
formulas = [
    "KG=THETA(1)*EXP(ETA(1))",
    "IF(MIXNUM.EQ.2)THENKD=THETA(2)ELSEKD=THETA(3)*EXP(ETA(2))ENDIF",
    "LAMDA=THETA(6)*EXP(ETA(3))",
    "AUC=DOSE/CL",
    "A_0(3)=BASE",
    "DADT(3)=KG*A(3)-KD*EXP(-LAMDA*T)*A(3)$ERROR",
    "A3=A(3)IPRED=A3",
]
assert all(
    not re.search("DOSE|AUC|CONC|TROUGH", f)
    for f in formulas
    if not f.startswith("AUC=")
)
if len(sys.argv) > 1:
    from lxml import etree, html

    raw = Path(sys.argv[1])
    for k, r in src.items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k

    def tx(t):
        return " ".join(" ".join(t.itertext()).split())

    for k in src:
        if k.startswith("PMC") and k not in {"PMC6280406", "PMC11002829"}:
            s = tx(etree.parse(str(raw / k)).find(".//body"))
            assert not re.search(r"\bEMCs?\b|chondrosarcoma|NR4A3", s, re.IGNORECASE), k
    a = etree.parse(str(raw / "PMC12064635"))
    for word in [
        "322 81",
        "356 104",
        "93) or STS",
        "96 (71%) 39 (29%)",
        "more than 6 months",
        "neither exposure nor dose dependency",
    ]:
        assert word in tx(a.getroot()), word
    with zipfile.ZipFile(raw / "40262_2025_1504_MOESM1_ESM.docx") as z:
        doc = tx(etree.fromstring(z.read("word/document.xml")))
        s = (
            doc.split("dynamics model control stream for STS")[1]
            .replace(" ", "")
            .upper()
        )
        for f in formulas:
            assert f in s, f
        assert s.count("AUC") == 2 and s.count("DOSE") == 2
        assert not re.search(r"\bEMCs?\b|chondrosarcoma|NR4A3", doc, re.IGNORECASE)
    assert "Soft-tissue sarcoma 1 11 Renal cell 13 15" in tx(
        html.fromstring((raw / "tanaka").read_bytes())
    )
    print("Verified raw bytes, selected counts, report text and STS model expressions")
    case = etree.parse(str(raw / "PMC11002829"))
    assert "extra-skeletal myxoid chondrosarcoma" in tx(case.xpath("//body/sec")[0])
    assert "chondrosarcoma" not in tx(case.find(".//abstract"))
    for t in [
        "unclassified pleomorphic spindle-shaped sarcoma",
        "chest CT scan did not show any metastasis",
        "85% pathologic necrosis",
        "50 Gy",
        "resumed at 400 mg",
    ]:
        assert t in tx(case.xpath("//body/sec")[1])
    assert "NR4A3" not in tx(case.find(".//body"))
    version = tx(html.fromstring((raw / "spandidos").read_bytes())).lower()
    assert "extra-skeletal myxoid chondrosarcoma" in version
    assert "unclassified pleomorphic spindle-shaped sarcoma" in version
    for k in ("crossA", "crossT"):
        assert json.loads((raw / k).read_text())["message"]["relation"] == {}
    for k, frag in {
        "PMC11271328": "Other b 17 (18) 3 (11) 20 (16)",
        "PMC5686255": "undifferentiated spindle cell sarcoma (all n = 1)",
        "PMC12272318": "Soft tissue sarcoma 31 (21.6%)",
        "PMC10951019": "STS 24 (22.2) 9 (36.0) 33 (24.8)",
        "PMC13421152": "87/108 pazopanib patients",
        "PMC9902386": "RCC STS n = 14 n = 19",
        "PMC6280406": "about 5 months since this dose reduction",
    }.items():
        assert frag in tx(etree.parse(str(raw / k)).find(".//body")), k
    print("Confirmed location of the EMC label, biopsy wording and combined treatment")
print("Search and arithmetic checks passed. Human clinical review pending.")
