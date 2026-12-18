import csv
import hashlib
import json
import re
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
items = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"hist33-{i:02}" for i in range(1, 15)]
assert [r["root"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "hist33-archive"
]
assert 74 + 13 == 46 + 41 == 87 and 9 + 4 + 2 == 15 and 7 + 2 == 9
for pm in ("10537274", "15188455", "22034177", "27218413"):
    assert items["ef" + pm]["status"] == 200
    rows = [r for r in coverage if r["record"] == "PMID:" + pm]
    assert len({r["area"] for r in rows}) == 6
    assert any(r["outcome"] == "Unresolved" for r in rows)

if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for name, meta in items.items():
        if meta["bytes"]:
            data = (raw / name).read_bytes()
            assert len(data) == meta["bytes"]
            assert hashlib.sha256(data).hexdigest() == meta["sha256"], name

    def read(key):
        return (raw / key).read_text()

    def record(key):
        return "".join(re.findall("[acgt]", read(key).split("ORIGIN")[1]))

    def exons(key):
        return re.findall(r"^     exon +([0-9.]+)", read(key), re.MULTILINE)

    a, b, t, n, g = map(record, ["seq1b", "ay", "tafref", "nrref", "TFGref"])
    assert "10537274" in read("seq1b")
    assert re.findall(r'/chromosome="(\d+)"', read("seq1b")) == ["9", "17"]
    assert a == t[475:561] + n[697:855]
    assert a[:86] not in n and a[86:] not in t
    assert t[559:563] == n[695:699]
    assert exons("tafref")[5] == "368..561" and exons("nrref")[2] == "698..1650"
    assert b == g[943:1091] + n[697:723]
    assert exons("TFGref")[5:7] == ["852..992", "993..1091"]
    for key in ["NM_006070.1", "NM_006070.2", "NM_006070.3", "TFGref"]:
        start = int(re.search(r"     CDS +(\d+)", read(key))[1])
        assert record(key).index(b[:148]) - start + 1 == 672
    for key, uid, chrom, alias in [
        ("gene8148", "8148", "17", "TAF2N"),
        ("gene6872b", "6872", "X", "TAF2A"),
        ("gene8013b", "8013", "9", "NOR1"),
        ("oscp", "127700", "1", "NOR1"),
    ]:
        gene = json.loads(read(key))["result"][uid]
        assert gene["chromosome"] == chrom and alias in gene["otheraliases"].split(", ")
    assert "OSCP1 protein" in read("ef15188455")
    assert "wang2011.html" in read("wb1")
    assert "NR4A5" in read("5006943") and "EWS-CHN" in read("3235801")
print("Four partial reviews. One archive-only conflict.")
