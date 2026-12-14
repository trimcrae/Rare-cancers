"""Check counts, source associations and the scope of a linked citation."""

import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

src = json.loads(Path(__file__).with_name("sources.json").read_text())
p = argparse.ArgumentParser()
opts = p.add_mutually_exclusive_group()
opts.add_argument("--cache", type=Path)
opts.add_argument("--fetch", action="store_true")
args = p.parse_args()
assert [len(src[k]["records"]) for k in ("xteam", "xtur", "xcit")] == [13, 12, 6]
assert "PMID 40831041" in [t["identifier"] for t in src["xcit"]["records"]]
assert "PMID 30982757" in [t["identifier"] for t in src["xteam"]["records"]]
print("Team, country and forward-search records verified against receipts.")
if not (args.cache or args.fetch):
    raise SystemExit(0)


def xml(k):
    r = src[k]
    raw = (
        (args.cache / k).read_bytes()
        if args.cache
        else urlopen(r["url"], timeout=28).read()
    )
    assert hashlib.sha256(raw).hexdigest() == r["sha256"]
    return ET.fromstring(raw)


def text(node):
    return " ".join(" ".join(node.itertext()).split())


ank = xml("PMC10387953")
a = text(ank.find("body")).lower()
caption = text(ank.find(".//fig/caption")).lower()
assert (
    "hyaline cartilage and small cells" in caption
    and "s100 positivity in cartilaginous areas" in caption
)
assert "confirmed histopathologically" in a and "antiangiogenic agents" in a
assert not any(v in a for v in ("sunitinib", "pazopanib", "anthracycline", "regimen"))
assert len(ank.findall(".//table-wrap")[0].findall(".//tbody/tr")) == 13
lai = xml("PMC12376927")
s = text(lai.find("body"))
assert "sunitinib malate and pazopanib" in s and "anthracycline drugs [ 20 ]" in s
assert any(
    "36326382" in text(r) and r.get("id", "").startswith("b20-")
    for r in lai.findall(".//ref")
)
rows = [[text(x) for x in row] for row in xml("PMC6599414").findall(".//tr")]
assert ["Extraskeletal chondrosarcoma", "7", "2.1"] in rows
assert "Well-formed hyaline cartilage is virtually never seen" in text(
    xml("PMC7563993").find("body")
)
assert "does not typically exhibit a cartilage matrix" in text(
    xml("PMC5105269").find("body")
)
print("Ankara figure wording, seven broad diagnoses and Lai reference 20 verified.")
