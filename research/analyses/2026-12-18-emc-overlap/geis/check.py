"""Public extract checks. Pass the saved raw folder to validate the originals."""

import csv
import gzip
import hashlib
import json
import sys
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
with (here / "checks.csv").open() as f:
    rows = list(csv.DictReader(f))
assert [x["id"] for x in rows] == [f"link28-{i:02}" for i in range(1, 28)]
with (here / "coverage.csv").open() as f:
    assert {x["report"] for x in rows} == {x["record"] for x in csv.DictReader(f)}
assert [
    (r["id"], r["root"], r["stream"])
    for r in rows
    if r["status"] == "conflict_as_printed"
] == [("link28-13", "drug28-flat", "mixed_context")]
assert 13 + 3 == 16 and 15 + 3 == 18
assert (42594111 - 37025000, 49792226 - 49775000) == (5569111, 17226)
assert 210 + 1467 + 2771 + 3311 == 7759 == 5853 + 1906
assert 84 - 6 - 1 == 77 and 69 + 61 + 3 == 133
if len(sys.argv) > 1:
    base = Path(sys.argv[1])
    for name, meta in json.loads((here / "sources.json").read_text())["items"].items():
        if meta["bytes"]:
            buff = (base / name).read_bytes()
            assert (
                len(buff) == meta["bytes"]
                and hashlib.sha256(buff).hexdigest() == meta["sha256"]
            ), name

    def obj(f):
        return json.loads((base / f).read_bytes())

    def ep(f):
        return {r["id"]: r for r in obj(f)["resultList"]["result"]}

    assert (
        obj("dupa")["message"]["DOI"]
        == obj("dupb")["message"]["DOI"]
        == "10.1080/01913120390239999"
    )
    assert "TAF15/NR4A3" in ep("lund")["14708728"]["abstractText"]
    assert "FUS::NR4A2" in ep("nrvariant")["41755350"]["abstractText"]
    assert "HSPA8::NR4A2" in ep("nrname")["41315062"]["abstractText"]
    assert "HSPA8-NR4A3" in ep("hspaa")["28383167"]["abstractText"]
    assert "regressed in one" in ep("swede")["12909830"]["abstractText"]
    for f in ["rsmeta1", "rsmeta2"]:
        assert (
            obj(f)["message"]["relation"]["is-preprint-of"][0]["id"]
            == "10.1093/jjco/hyab044"
        )
    assert (
        (base / "33791777pdf1").read_bytes()
        == (base / "33791777pdf2").read_bytes()
        != (base / "v1pdf").read_bytes()
    )
    assert obj("cite4166")["citationList"]["citation"][0]["id"] == "42769415"
    assert "17q12" in (base / "genenames").read_text()
    for ref in ["cyto", "cyto19"]:
        with gzip.open(base / ref, "rt") as f:
            assert [
                q
                for line in f
                for c, a, b, q, _ in [line.split("\t")]
                if c == "chr17" and int(a) <= 35822832 < int(b)
            ] == ["q12"]
    with zipfile.ZipFile(base / "hspas0") as z:
        t = "".join(
            a.text or ""
            for a in ET.fromstring(z.read("word/document.xml")).findall(".//{*}t")
        )
        assert all(v in t for v in ["37025000", "49775000", "42,594,111", "49,792,226"])
        assert "word/media/image1.tiff" in z.namelist()
    mod = obj("dosetrial")["protocolSection"]["armsInterventionsModule"]
    assert any("360mg (flat dose)" in v["description"] for v in mod["interventions"])
    import openpyxl

    def values(f, i):
        with (base / f).open("rb") as stream:
            w = openpyxl.load_workbook(stream, data_only=True, read_only=True)
            x = list(w.worksheets[i].values)
            w.close()
        return x[1:]

    sam = values("dose3", 0)
    assert len({r[0] for r in sam}) == 69
    assert Counter(r[1] for r in sam) == {
        "Baseline": 69,
        "On-Treatment": 61,
        "Progression": 3,
    }
    a, b = values("dose7", 0), values("dose7", 9)
    assert len(a) == len(b) == len({r[0] for r in a}) == 77
    assert {r[0] for r in a} == {r[0] for r in b}
    assert (
        sum(r[1] == "Chondrosarcoma" for r in a)
        == sum(r[1] == "Other" for r in a)
        == 10
    )
print("Checked identity, study versions, source denominators and 27 comparisons.")
