"""Check public proposal states and optional aggregate-only file reads."""

import csv
import hashlib
import io
import json
import sys
from pathlib import Path
from urllib.request import urlopen

r = json.loads(Path(__file__).with_name("sources.json").read_text())
assert not r["issue0"]["links"]
assert len(r["pr0"]["links"]) == 5
for n, f in r["proposed_files"].items():
    q = r["prmeta" + n]
    assert not q["merged"] and q["head_sha"] in f["url"]
    a = [x for x in f["aggregate"] if x["code"] == "EMCHS"]
    assert a == [{"code": "EMCHS", "detailed_name": "Ewing Sarcoma", "n": 10}]
    if "--download" in sys.argv:
        with urlopen(f["url"], timeout=60) as request:
            data = request.read()
        assert hashlib.sha256(data).hexdigest() == f["sha256"]
        reader = csv.DictReader(
            (
                line
                for line in io.StringIO(data.decode("utf-8-sig"))
                if not line.startswith("#")
            ),
            delimiter="\t",
        )
        tally = {}
        total = 0
        for row in reader:
            total += 1
            code = row["ONCOTREE_CODE"]
            if code in {"ES", "EMCHS", "SEF"}:
                key = (code, row["CANCER_TYPE_DETAILED"])
                tally[key] = tally.get(key, 0) + 1
        assert total == f["records"] and tally == {
            (x["code"], x["detailed_name"]): x["n"] for x in f["aggregate"]
        }
    print("Verified proposal state and aggregate summary", n)
