import csv
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as et


def norm(e):
    return " ".join("".join(e.itertext()).split())


pat = r"(?i)(?:drilon|better local control|local control.{0,70}trend|trend.{0,65}local control|eighty[- ]seven|\b87 (?:cases|pts|EMC|patients))"
ls = list(
    csv.DictReader(
        (
            Path(__file__).resolve().parents[2]
            / "2026-12-16-emc-systematic/bodies/sources.csv"
        ).open()
    )
)
for r in ls:
    if r["status"] != "200":
        continue
    p = Path(sys.argv[1]) / r["key"]
    if not re.search(
        rb"(?i)drilon|better local control|87 patients|87 cases|local control",
        p.read_bytes(),
    ):
        continue
    root = et.parse(str(p))
    for z in root.findall(".//body//p"):
        s = norm(z)
        if re.search(pat, s) and re.search(
            "(?i)(?:radiation|[rR][tT]\\b|radiother|local (?:control|recurr))", s
        ):
            print(r["key"], z.get("id", ""), flush=True)
