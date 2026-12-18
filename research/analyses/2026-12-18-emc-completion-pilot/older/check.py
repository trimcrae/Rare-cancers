import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
areas = list(csv.DictReader((base / "coverage.csv").open()))
sources = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"older35-{i:02}" for i in range(1, 28)]
assert [j for j, r in enumerate(checks, 1) if r["status"] == "conflict_as_printed"] == [
    6,
    8,
    14,
    23,
]
assert (
    {r["report"] for r in checks} == {r["record"] for r in areas} == {"PMID:16786132"}
)
assert len(areas) == 6 and {r["area"] for r in areas} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
assert round(100 * 14 / 603, 1) == 2.3
assert 11 + 1 + 3 == 15 and round(100 * 15 / 18) == 83
assert 36 / 12 == 3 and 40 / 83 > 0.48 and 35 / 76 > 0.46
for name, src in sources.items():
    assert src["url"].startswith("https://") and len(src["sha256"]) == 64
    if len(sys.argv) > 1 and src["bytes"]:
        data = (Path(sys.argv[1]) / name).read_bytes()
        assert (
            len(data) == src["bytes"]
            and hashlib.sha256(data).hexdigest() == src["sha256"]
        )
if len(sys.argv) > 1:
    import fitz

    raw = Path(sys.argv[1])
    pages = [
        " ".join(p.get_text().split())
        for p in fitz.open(str(raw / "70pdf"), filetype="pdf")
    ]
    assert len(pages) == 4
    for i, tokens in enumerate(
        [
            ["peritoneum", "36 months"],
            ["vimentin and S-100"],
            ["only the S-100"],
            ["201-208", "Hermann G"],
        ]
    ):
        for t in tokens:
            assert t in pages[i], t
    refs = {
        r["id"]: r
        for r in json.loads((raw / "refs").read_text())["resultList"]["result"]
    }
    assert (
        refs["7270148"]["pageInfo"] == "439-447"
        and "Shinohara" in refs["7270148"]["authorString"]
    )
    assert "Aman P" in refs["10537274"]["authorString"]
    assert json.loads((raw / "notice").read_text())["message"]["total-results"] == 0
print("Clavicle checks passed")
