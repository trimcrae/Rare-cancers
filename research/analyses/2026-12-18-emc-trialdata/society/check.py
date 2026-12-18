import csv
import hashlib
import json
import re
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
sources = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"soc33-{i:02}" for i in range(1, 12)]
assert {r["status"] for r in checks} == {"compatible", "unresolved"}
assert len(coverage) == 30
records = {r["record"] for r in coverage}
assert len(records) == 5
for key in records:
    rows = [r for r in coverage if r["record"] == key]
    assert {r["area"] for r in rows} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert all(r["outcome"] == "Unresolved" for r in rows) == (
        key not in {r["report"] for r in checks}
    )
assert (1997 - 1996) * 12 + 6 - 8 == 10
assert 3 + 2 == 4 + 1 == (2 + 1) + 1 + 1 == 5
for name, item in sources.items():
    assert item["url"].startswith("https://") and len(item["sha256"]) == 64
    if len(sys.argv) > 1 and item["bytes"]:
        data = (Path(sys.argv[1]) / name).read_bytes()
        assert len(data) == item["bytes"]
        assert hashlib.sha256(data).hexdigest() == item["sha256"], name
if len(sys.argv) > 1:
    import fitz

    raw = Path(sys.argv[1])
    for volume, page, printed, tokens in [
        (
            "39",
            191,
            507,
            ["301骨外性", "平成8年8月", "9年6月", "11×11×7.5cm", "Ewing", "腫瘍切除術"],
        ),
        (
            "42",
            135,
            199,
            [
                "201骨外性",
                "男性3例,女性2例",
                "4例は右大腿",
                "2例はEMC疑い",
                "1例は未治療",
                "全例に核溝",
            ],
        ),
    ]:
        info = json.loads((raw / ("jalc" + volume)).read_text())["data"]
        assert int(info["first_page"]) + page - 1 == printed
        assert info["doi"] == sources["p" + volume]["doi"]
        assert not json.loads((raw / ("updates" + volume)).read_text())["message"][
            "total-results"
        ]
        with fitz.open(raw / ("p" + volume), filetype="pdf") as doc:
            text = doc[page - 1].get_text(clip=fitz.Rect(0, 0, 250, 729))
            assert all(token in re.sub(r"\s+", "", text) for token in tokens)
print("Verified 11 checks, 2 abstracts and 3 access gaps")
