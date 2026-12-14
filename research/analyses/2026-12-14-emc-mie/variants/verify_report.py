"""Compare what is said in the CiNii description with the two cases in the PDF."""

import argparse
import json
import subprocess
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

specs = json.loads(Path(__file__).with_name("sources.json").read_text())
parser = argparse.ArgumentParser()
parser.add_argument("--cache", type=Path)
args = parser.parse_args()


def read(key):
    source = specs[key]
    raw = (
        (args.cache / key).read_bytes()
        if args.cache
        else urlopen(source["url"], timeout=40).read()
    )
    if key != "gata" or args.cache:
        assert sha256(raw).hexdigest() == source["sha256"]
    return raw


target = "https://cir.nii.ac.jp/crid/1390589441457878912"
(record,) = [
    item for item in json.loads(read("gata"))["items"] if item["@id"] == target
]
emc = "骨外性粘液型軟骨肉腫"
assert emc not in record["title"] and emc in record["description"]
assert all(word not in record["description"] for word in ("肺転移", "285", "1702"))
raw = subprocess.run(
    ["pdftotext", "-raw", "-f", "2", "-l", "3", "-", "-"],
    input=read("n26pdf"),
    capture_output=True,
    check=True,
).stdout.decode()
text = "".join(raw.split())
case1, case2 = text.split("症例1，", 1)[1].split("症例2，", 1)
case2 = case2.split("考察", 1)[0]
assert emc in case1 and emc not in case2
assert "未分化多形肉腫" in case2
for anchor in [
    "術後285日，肺転移を発症",
    "その後多発肺転移",
    "術後1448日のCT",
    "膝関節周囲",
    "術後1303日時点",
    "局所再発病変部の痛みと腫脹",
    "術後1702日の時点で有病生存",
]:
    assert anchor in case1, anchor
assert "ゲムシタビン・ドセタキセル" in case2 and "ゲムシタビン" not in case1
print(
    "Description and PDF verified. Days alive after reported lung spread >=", 1702 - 285
)
