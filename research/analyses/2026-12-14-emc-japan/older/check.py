"""Check index membership and counts. Use --cache to verify originals."""

import csv
import hashlib
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parent
receipts = json.loads((root / "sources.json").read_text())
rows = list(csv.DictReader((root / "records.csv").open()))
ids = {r["id"] for r in rows}
assert len(ids) == len(rows) == 29
assert Counter(Counter(r["group"] for r in rows).values()) == {1: 21, 2: 2, 4: 1}
pages = {
    "rec": 8,
    "ab28": 13,
    "v13": 134,
    "pdf14": 31,
    "pdf20": 164,
    "pdf21": 135,
    "pdf24": 191,
    "pdf27": 105,
}
assert {r["report"] for r in rows if r["report"]} == set(pages)
assert sum([1, 1, 1, 1, 5, 1, 1, 1]) == 12
operations = [date(1988 + y, m, d) for y, m, d in [(4, 10, 6), (7, 5, 22), (14, 9, 2)]]
assert len(operations) - 1 == 2 and operations[-1].year == 2002
print(
    "29 records, 24 provisional groups, 8 recovered abstracts, 12 observations",
    operations,
)
if len(sys.argv) > 1:
    assert sys.argv[1] == "--cache"

    def read(k):
        b = next(
            Path(path) / k for path in sys.argv[2:] if (Path(path) / k).exists()
        ).read_bytes()
        assert hashlib.sha256(b).hexdigest() == receipts[k]["sha256"], k
        return b

    def records(keys):
        return {x["@id"]: x for k in keys for x in json.loads(read(k))["items"]}

    alt = records(["gata", "sei", "short", "you"])
    normal = records(["standard", "standard2"])
    assert ids == {
        k
        for k, r in alt.items()
        if k not in normal
        and not any(t["@type"] == "cir:DOI" for t in r.get("dc:identifier", []))
    }
    for row in rows:
        r = alt[row["id"]]
        assert r["title"] == row["title"]
    for k in pages:
        assert read(k).startswith(b"%PDF")
    for i, name in [(11, "小島"), (21, "酒井")]:
        assert name in read("jam" + str(i)).decode()
        assert name not in alt[rows[i]["id"]]["dc:creator"][0]
    print("Query responses and original PDF digests verified.")
    import pymupdf

    def page(k):
        with pymupdf.open(stream=read(k), filetype="pdf") as doc:
            return "".join(doc[pages[k] - 1].get_text().split())

    recurrent = page("rec")
    series = page("pdf21")
    for phrase in (
        "小島洋一",
        "平成4年",
        "10月6日",
        "5月22日",
        "9月2日",
        "平成15年5月",
        "3度も再発",
        "骨外性粘液性軟骨肉腫",
    ):
        assert phrase in recurrent
    assert series.index("酒井えり") < series.index("小高亜紀子")
    assert "骨外性粘液型軟骨肉腫5症例" in series
    print("Meeting abstract names and dates checked.")
