import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
items = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"jp34-{i:02}" for i in range(1, 14)]
assert len(coverage) == 30
records = {r["record"] for r in coverage}
assert records - {r["report"] for r in checks} == {"CiNii:1573105975743576576"}
for record in records:
    rows = [r for r in coverage if r["record"] == record]
    assert {r["area"] for r in rows} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert any(r["outcome"] == "Unresolved" for r in rows)
assert {r["root"] for r in checks if r["status"] == "conflict_as_printed"} == {
    "or31-mats",
    "all33-pd",
}
counts = [32, 14, 6, 4, 3, 3, 2, 2] + [1] * 16
assert sum(counts) == 43 + 42 - 3 == 82
weeks = [12.6, 13.7, 5, 0.1, 61.3, 14, 55.7, 6, 40, 8]
dual = sorted(weeks[4:])
assert dual == [6, 8, 14, 40, 55.7, 61.3]
assert [round(w * 84 / 365.25, 1) for w in (6, 27, 61.3, 12.6, 13.7)] == [
    1.4,
    6.2,
    14.1,
    2.9,
    3.2,
]
assert (1 - 1 / 4) * (1 - 1 / 3) == 0.5
assert 75 / 60 == 1.25 and 75 / 100 == 0.75 and 75 - 60 >= 5
for name, r in items.items():
    assert r["url"].startswith("https://") and r["checked"] and len(r["sha256"]) == 64
    if len(sys.argv) > 1 and r["bytes"]:
        data = (Path(sys.argv[1]) / name).read_bytes()
        assert (
            len(data) == r["bytes"] and hashlib.sha256(data).hexdigest() == r["sha256"]
        ), name
if len(sys.argv) > 1:
    import fitz

    raw = Path(sys.argv[1])
    m = json.loads((raw / "b").read_text())["items"][0]
    assert (m["prism:startingPage"], m["prism:endingPage"]) == ("292", "296")
    assert "Page292-296" in (raw / "jamas").read_text()
    assert "甲状腺髄様癌" in (raw / "mat").read_text()
    for key in ("j", "ym"):
        assert json.loads((raw / key).read_text())["items"][0]["@id"].endswith(
            "1573105975743576576"
        )
    with fitz.open(raw / "els", filetype="pdf") as doc:
        assert len(doc) == 10 and items["els"]["doi"] in doc[0].get_text()
        assert doc[6].get_text().count("Yes,") == 8
        assert [
            float(w[4]) for w in doc[6].get_text("words") if 339 < w[0] < 344
        ] == weeks
        assert [
            int(w[4]) for w in doc[9].get_text("words") if w[0] > 510 and w[4].isdigit()
        ] == counts
        assert all("20% increase" in doc[i].get_text() for i in (7, 8))
    measures = json.loads((raw / "02500797").read_text())["resultsSection"][
        "outcomeMeasuresModule"
    ]["outcomeMeasures"]
    assert all("50%" in row["description"] for row in measures[2:7])
    d = measures[2]["classes"][0]["categories"][0]["measurements"]
    assert [x["value"] for x in d[:2]] == ["7.4", "6.2"]
print("Verified 13 comparisons and one access gap")
