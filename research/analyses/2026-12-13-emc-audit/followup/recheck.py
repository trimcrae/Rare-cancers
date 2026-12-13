"""Recheck index counts. Pass downloaded files named by source key, or query live."""

import hashlib
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

records = json.loads(Path(__file__).with_name("sources.json").read_text())
data = {}
for key, entry in records.items():
    if len(sys.argv) > 1:
        body = (Path(sys.argv[1]) / key).read_bytes()
        assert hashlib.sha256(body).hexdigest() == entry["sha256"], key
    elif key in {"access", "meeting"}:
        continue
    else:
        with urllib.request.urlopen(entry["url"], timeout=60) as r:
            body = r.read()
    if key == "meeting":
        continue
    if key in {"pm", "citepm"}:
        data[key] = ET.fromstring(body)
    elif key not in {"publisher", "alt12910854", "alt12772631", "access", "f25"}:
        data[key] = json.loads(body)
    else:
        data[key] = body.decode(errors="replace")

target = "10.1186/s13018-025-06245-6"
assert data["oa"]["doi"].endswith(target)
assert data["oacites"]["meta"]["count"] == data["s2"]["citationCount"] == 1
oa = data["oacites"]["results"][0]
ss = data["s2"]["citations"][0]["externalIds"]
assert oa["doi"].endswith(ss["DOI"].lower())
assert oa["ids"]["pmid"].endswith(str(ss["PubMed"]))
refs = data["citecr"]["message"]["reference"]
assert any(r.get("DOI") == target and r["key"].startswith("R156-") for r in refs)
assert data["citepm"].findtext(".//PMID") == str(ss["PubMed"])
abstract = " ".join(
    "".join(n.itertext()) for n in data["citepm"].findall(".//AbstractText")
)
assert len(abstract) > 100 and not re.search(r"\b(?:38|41)\b", abstract)
assert data["ep"]["hitCount"] == data["ep2"]["hitCount"] == 0
assert data["updates"]["message"]["total-results"] == 0
assert data["pms2"]["esearchresult"]["idlist"] == ["40885991"]
assert data["pm"].find(".//CommentsCorrections") is None
assert data["ep3"]["hitCount"] == 1
assert data["ep3"]["resultList"]["result"][0]["doi"] == target
assert all(t in data["publisher"] for t in ("38 months", "41 months"))
print("One confirmed citing paper.", oa["doi"])
print("No 38 or 41 in its abstract. Full paper unresolved.")
print("No linked PubMed correction or Crossref update returned.")
