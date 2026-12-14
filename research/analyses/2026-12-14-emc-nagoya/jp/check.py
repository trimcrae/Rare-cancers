"""Check manually transcribed event times. Optionally compare with local source bytes."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).parent
sources = json.loads((HERE / "sources.json").read_text())
with (HERE / "events.csv").open() as f:
    rows = {int(r["s1_row"]): r for r in csv.DictReader(f)}


def text(node):
    return " ".join("".join(node.itertext()).split())


def check_table(file, version):
    with ZipFile(file) as doc:
        tree = ET.fromstring(doc.read("word/document.xml"))
    records = tree.findall(".//{*}tr")
    assert len(records) == 21
    assert "exCS, extraskeletal chondrosarcoma" in text(tree)
    seen = set()
    cavities = set()
    for index, record in enumerate(records[1:], 1):
        cells = record.findall("{*}tc")
        if text(cells[-6]).startswith("+,"):
            cavities.add(index)
        if index == 5:
            assert text(cells[-6]) == "+, 1m" and not text(cells[-4])
        if re.search(r"(Central|Subpleural) type", text(cells[-5])) is None:
            continue
        seen.add(index)
        row = rows[index]
        assert text(cells[-6]) == "+, " + row[version + "_cavity"]
        locs = [text(p).split()[0].lower() for p in cells[-5].findall("{*}p")]
        events = [text(p).split()[0] for p in cells[-4].findall("{*}p")]
        assert events == row[version + "_ptx"].split()
        assert locs == [row["site"]] * len(events)
        if index == 8:
            assert [text(cells[k]) for k in [-12, -8, -7, -1]] == [
                "exCS",
                "23 (18/5)",
                "SD",
                "9",
            ]
            assert not any(
                record.findall(".//{*}" + name)
                for name in ("del", "vanish", "webHidden")
            )
            if version == "s1":
                assert text(cells[0]) == "8*3"
                assert "Six months after treatment" in text(tree)
    assert seen == rows.keys()
    assert cavities == seen | {5}
    assert (
        len(cavities & seen),
        len(cavities),
        len(seen - cavities),
        20 - len(cavities),
    ) == (5, 6, 0, 14)


def check_cache(cache):
    for k, entry in sources.items():
        if "sha256" in entry:
            b = (cache / k).read_bytes()
            assert (
                len(b) == entry["bytes"]
                and hashlib.sha256(b).hexdigest() == entry["sha256"]
            ), k
        if "hits" in entry:
            if k.startswith("nii"):
                assert len(json.loads(b).get("items", [])) == entry["hits"]
            elif k.startswith("js"):
                assert len(ET.fromstring(b).findall("{*}entry")) == entry["hits"]
            else:
                assert json.loads(b)["hits"]["total"] == entry["hits"]
    check_table(cache / "add0", "preprint")
    check_table(cache / "s1", "s1")
    pre = " ".join(
        subprocess.check_output(
            ["pdftotext", "-layout", cache / "prepdf", "-"], text=True
        ).split()
    )
    pub = text(ET.parse(cache / "pub").getroot())
    for report in (pre, pub):
        assert "2 weeks, 3 weeks, and 8 months" in report
        assert "3 months and 20 months" in report
        assert "Nagoya City University Hospital" in report
    assert "From 2014 to 2018, 32 patients" in pre and "a total of 19 patients" in pre
    assert "From 2014 to 2019, 32 patients" in pub and "a total of 20 patients" in pub
    assert "1 week (No. 8)" in pub
    assert (
        "preceded pneumothorax in 80%" in pre and "preceded pneumothorax in 83%" in pub
    )
    assert "first pneumothorax in all patients (5/5)" in pre
    assert "(1/15) of the patients without pneumothorax" in pre
    assert "none of the patients without pneumothorax also developed cavitation" in pub
    assert "The correct description is 5/6, 0/14" in pub
    assert "Cavitation of the metastatic lesionYes5/6<0.001No0/14" in pub
    assert "After excluding 4 patients" in pre and "After excluding 12 patients" in pub
    assert "2012–2019" in pre and "between 2012 and 2019" in pub
    assert "左大腿粘液線維肉腫" in (cache / "pneumonitis").read_text()
    print("Cached sources, time cells and report checks passed.")


assert len({sources["add" + str(i)]["sha256"] for i in range(3)}) == 1
assert sources["nii12"]["hits"] == 2 and sources["nii15"]["hits"] == 1
assert set(rows) == {1, 2, 3, 4, 8}
assert all(r["preprint_ptx"] == r["s1_ptx"] for r in rows.values())
assert sum(len(r["s1_ptx"].split()) for r in rows.values()) == 15
changed = {
    k: (r["preprint_cavity"], r["s1_cavity"])
    for k, r in rows.items()
    if r["preprint_cavity"] != r["s1_cavity"]
}
assert changed == {2: ("2w", "preexist"), 8: ("6m", "8m")}
firsts = {r["s1_ptx"].split()[0] for r in rows.values() if r["site"] == "subpleural"}
assert firsts == {"2w", "3w", "9m"}
print("Five rows, 15 unchanged event times. Cavity changes", changed)
if len(sys.argv) > 1:
    check_cache(Path(sys.argv[1]))
