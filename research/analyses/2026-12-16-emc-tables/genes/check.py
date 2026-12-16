"""Run offline or pass the retained raw directory to replay source checks."""

import csv
import gzip
import hashlib
import io
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
RAW = Path(sys.argv[1]) if len(sys.argv) > 1 else None
sources = json.loads((HERE / "sources.json").read_text())
checks = list(csv.DictReader((HERE / "checks.csv").open()))
assert checks and len(checks) == len({r["id"] for r in checks})
for r in checks:
    assert all(r.values()) and r["id"].startswith("genes-")
    assert r["status"] in {
        "compatible",
        "conditional",
        "unresolved",
        "conflict_as_printed",
    }
    assert r["stream"] in {"primary", "secondary", "downstream", "mixed_context"}
    assert r["report"] in json.dumps(sources)
for key, meta in sources.items():
    assert meta["url"].startswith("https://") and meta["checked"]
    if "sha256" in meta:
        assert re.fullmatch(r"[a-f0-9]{64}", meta["sha256"])
        if RAW:
            assert (
                hashlib.sha256((RAW / key).read_bytes()).hexdigest() == meta["sha256"]
            ), key
    else:
        assert meta["missing"]

# HGNC symbol, location, alias field and ambiguous value.
names = [
    ("CHN1", "2q31.1", "prev_symbol", "CHN"),
    ("NR4A3", "9q31.1", "alias_symbol", "CHN"),
    ("TAF15", "17q12", "prev_symbol", "TAF2N"),
    ("TAF15", "17q12", "alias_symbol", "RBP56"),
    ("TFG", "3q12.2", None, None),
    ("TCF12", "15q21.3", None, None),
]
assert len({loc for g, loc, _, v in names if v == "CHN"}) == 2
assert len({g for g, _, _, v in names if v in ("TAF2N", "RBP56")}) == 1
# Numeric extracts from S2 and Table 1. Gene maximum, not mean over probes.
top = list(csv.DictReader((HERE / "peaks.csv").open()))
assert len(top) == len({r["gene"] for r in top}) == 10
for r in top:
    assert round(float(r["s2"]), 5) == float(r["table1"])
assert top == sorted(top, key=lambda r: -abs(float(r["s2"])))
assert next(r["gene"] for r in top if r["module"] == "5") == "CHN1"
assert top[0]["gene"] == "PTPRC" and top[8]["gene"] == "CHN1"
print(len(checks), "checks. CHN1 ranks ninth by peak absolute r and leads module 5.")
if not RAW:
    sys.exit(0)


def worksheet(data):
    """The two supplementary files each contain one sheet using shared strings."""
    with ZipFile(io.BytesIO(data)) as z:
        strings = [
            "".join(e.itertext()) for e in ET.fromstring(z.read("xl/sharedStrings.xml"))
        ]
        tab = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
        cells = {}
        for cell in tab.findall(".//{*}c"):
            col, row = re.fullmatch("([A-Z]+)([0-9]+)", cell.get("r")).groups()
            index = 0
            for letter in col:
                index = index * 26 + ord(letter) - 64
            v = cell.findtext("{*}v")
            if v:
                cells[int(row), index] = strings[int(v)] if cell.get("t") == "s" else v
        return cells


with ZipFile(RAW / "s1.zip") as z:
    s1, s2 = [
        worksheet(z.read(next(n for n in z.namelist() if part in n)))
        for part in ("Gene_List", "COSMIC-lncRNA")
    ]
core = {v for (i, j), v in s1.items() if i >= 4 and j == 1}
modules = {v: s1.get((i, 4)) for (i, j), v in s1.items() if i >= 4 and j == 3}
peaks = {}
probes = set()
for j in range(1, max(k[1] for k in s2) + 1, 5):
    gene, probe = s2[2, j + 1], s2[2, j + 3]
    probes.add(probe)
    for i in range(4, 14):
        val = abs(float(s2[i, j + 2]))
        assert val == float(s2[i, j + 3])
        if gene not in peaks or val > peaks[gene][0]:
            peaks[gene] = (val, probe, s2[i, j])
assert core - peaks.keys() == {"SEPT5", "SEPT6", "SEPT9"}
assert peaks.keys() - core == {"IGHA1", "KMT2B", "SEC31A", "TOPORS"}
assert "NR4A3" not in core | peaks.keys()
assert len(peaks) == 475 and len(core) == 474
assert len(probes) == 1480 and max(k[1] for k in s2) == 7444
best = sorted(peaks, key=lambda g: -peaks[g][0])
assert next(g for g in best if modules.get(g) == "5") == "CHN1"
assert [g for g in best if g in core][:10] == best[:10]
for g, row in zip(best, top):
    assert g == row["gene"] and modules[g] == row["module"]
    assert peaks[g] == (float(row["s2"]), row["probe"], row["lnc_probe"])
with gzip.open(RAW / "platform.gz", "rt") as f:
    labels = {}
    for line in f:
        cols = line.split("\t")
        if len(cols) > 3:
            labels[cols[0]] = tuple(cols[2:4])
assert labels["212624_s_at"] == ("CHN1", "1123")
assert labels["235077_at"] == ("MEG3", "55384")
nr = {p for p, v in labels.items() if v == ("NR4A3", "8013")}
assert nr == {"207978_s_at", "209959_at", "216979_at"} and not probes & nr
for g, loc, field, alias in names:
    ext = ".xml" if g == "TAF15" else ".json"
    doc = ET.parse(RAW / (g.lower() + ext)).find(".//doc")
    assert doc.findtext("str[@name='symbol']") == g
    assert doc.findtext("str[@name='location']") == loc
    if field:
        assert alias in [e.text for e in doc.findall(f"arr[@name='{field}']/str")]


def table(pmc, ident):
    tree = ET.parse(RAW / ("PMC" + str(pmc)))
    rows = tree.find(f".//table-wrap[@id='{ident}']").iter("tr")
    return {
        i: " ".join(" ".join(tr.itertext()).split()) for i, tr in enumerate(rows, 1)
    }


for pmc, ident, first, tokens in [
    (2778709, "Tab3", 23, ["EWS/NR4A3", "RBP56", "TCF12/NR4A3", "TFG/NR4A3"]),
    (3893930, "T1", 13, ["EWSR1-CHN1", "", "", "", "EWSR1-NR4A3"]),
    (3005944, "tab4", 18, ["EWS-CHN1 t(9;22)", "EWS-NR4A3"]),
    (4283808, "T1", 23, ["TCFI2-NR4A3", "t(9;22)(q22;q15) TFG-NR4A3"]),
    (4627416, "t2-aci-suppl.1-2015-001", 9, ["TKF12-NR4A3 TGF-NR4A3"]),
    (5328291, "t1-ott-10-1155", 13, ["EWS-CHN", "TFC12-CHN", "TAF2N-CHN"]),
    (7271186, "t0240", 92, ["TCF12-NR4A3", "", "TGF-NR4A3"]),
    (8009691, "T2", 35, ["TAF2N-NR4A3", "TCF12-NR4A3", "TFG-NR4A3", "RBP56-NR4A3"]),
    (8997439, "cells-11-01238-t005", 18, ["TAF15 (TAF2N)-NR4A3"]),
]:
    rows = table(pmc, ident)
    for j, token in enumerate(tokens, first):
        assert token in rows[j], (pmc, j)
assert "RBP56 - NR4A3" in rows[18] and "TFG - NR4A3" in rows[18]
rows = table(4218681, "t1-cin-suppl.5-2014-049")
for r in top:
    tr = rows[int(r["row"])]
    assert tr.startswith(r["gene"] + " ") and tr.endswith(r["table1"])
# Link the actual row to its cited abstract, rather than just comparing names.
neilsen = ET.parse(RAW / "PMC3005944")
row = list(neilsen.find(".//table-wrap[@id='tab4']").iter("tr"))[17]
assert row.find(".//xref[@rid='B91']") is not None
assert neilsen.findtext(".//ref[@id='B91']//pub-id[@pub-id-type='pmid']") == "8570200"
abstracts = {}
for filename in ("pms.xml", "lit.xml", "trail.xml"):
    for art in ET.parse(RAW / filename).iter("PubmedArticle"):
        pmid = art.findtext("MedlineCitation/PMID")
        abstracts[pmid] = " ".join(e.text or "" for e in art.iter("AbstractText"))
        for link in art.iter("CommentsCorrections"):
            assert art.findtext("MedlineCitation/PMID") == "11156374"
            assert "Meis-Kindblom" in link.findtext("Note")
assert all(w in abstracts["8570200"] for w in ("CHN", "9q22-31", "skeletal", "NOR1"))
assert "t(2;11)" in abstracts["1782363"] and "t(9;22)" in abstracts["1782363"]
assert "TFG/NOR1" in abstracts["15188455"]
assert "TCF12" in abstracts["11156374"]
assert "TGF" in abstracts["35932215"]
for path in RAW.glob("*.crossref"):
    if path.name in sources and "sha256" in sources[path.name]:
        record = json.loads(path.read_text())["message"]
        assert not any(
            record.get(key) for key in ("relation", "update-to", "updated-by")
        )
print(
    "Archive hashes, article rows, S1, S2, GPL570, HGNC and linked PubMed notices verified."
)
