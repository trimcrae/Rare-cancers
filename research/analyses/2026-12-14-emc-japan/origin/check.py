"""Recheck the bounded author and volume audit, optionally from raw files."""

import argparse
import csv
import json
import subprocess
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

root = Path(__file__).parent
p = argparse.ArgumentParser()
mode = p.add_mutually_exclusive_group()
mode.add_argument("--cache", type=Path)
mode.add_argument("--fetch", action="store_true")
a = p.parse_args()
sources = json.loads((root / "sources.json").read_text())
saved = {
    row["crid_url"]: row["source_pages"].split()
    for row in csv.DictReader((root / "ids.csv").open())
}
assert len(saved) == 384
assert [
    sum(k in keys for keys in saved.values()) for k in ["v3a", "i3", "i4", "i4b"]
] == [32, 41, 200, 125]
target = "https://cir.nii.ac.jp/crid/1573105975743576576"
assert saved[target] == ["v3a"]
print("384 distinct IDs in 398 records. Target indexed only in Yamamoto group.")


def raw(k):
    s = sources[k]
    b = (a.cache / k).read_bytes() if a.cache else urlopen(s["url"], timeout=100).read()
    if a.cache or k == "q1992":
        assert sha256(b).hexdigest() == s["sha256"], k
    return b


def items(k):
    return json.loads(raw(k)).get("items", [])


if a.cache or a.fetch:
    ids = {}
    rows = {}
    for k in ["v3a", "i3", "i4", "i4b"]:
        for t in items(k):
            uid = t["@id"]
            ids.setdefault(uid, []).append(k)
            rows[uid] = t
    assert ids == saved
    assert sum("title" in t for t in rows.values()) == 382
    assert {uid for uid, t in rows.items() if "軟骨肉腫" in t.get("title", "")} == {
        target,
        "https://cir.nii.ac.jp/crid/1390846634828449152",
    }
    assert len(items("h19")) == 8
    v = items("p5")
    assert len(v) == 11
    (r,) = [t for t in v if t["@id"] == target]
    assert r["prism:startingPage"] == "182" and r["prism:publicationDate"] == "1987"
    assert r["dc:creator"] == ["山本正洋"]
    assert all(z not in r for z in ["prism:endingPage", "prism:number", "description"])
    assert {t["prism:publicationDate"] for t in v} == {"1987", "1988"}
    assert not items("v0")
    pdf = subprocess.run(
        ["pdftotext", "-raw", "-f", "164", "-l", "164", "-", "-"],
        input=raw("q1992"),
        capture_output=True,
        check=True,
    )
    right = "".join(pdf.stdout.decode().split()).split("276.骨外性粘液性軟骨肉腫の1例")[
        1
    ]
    assert all(
        s in right
        for s in [
            "秋田県厚生連山本組合総合病院",
            "昭和57年",
            "平成3年3月再発",
            "左足首の切断術",
        ]
    )
    assert "肺" not in right and "化学療法" not in right
    print("Author results, dates, title filter and separate abstract checked.")
