import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).parent
sources = json.loads((base / "sources.json").read_text())["items"]
checks = list(csv.DictReader((base / "checks.csv").open()))
assert len(checks) == len({r["id"] for r in checks}) == 8
assert all(None not in r and r["report"] == "W2488358189" for r in checks)
assert len(list(csv.DictReader((base / "coverage.csv").open()))) == 6
assert sources["p29"]["sha256"] == sources["29-doi"]["sha256"]
assert 29 + 34 == 63
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, row in sources.items():
        assert hashlib.sha256((raw / key).read_bytes()).hexdigest() == row["sha256"], (
            key
        )
    a = json.loads((raw / "ref2").read_text())["resultList"]["result"][0][
        "abstractText"
    ]
    assert all(t in a for t in ["mesenchymal chondrosarcoma", "29 cases", "34 cases"])
    assert (
        json.loads((raw / "stream0").read_text())["_embedded"]["bitstreams"][0][
            "sizeBytes"
        ]
        == sources["32-6"]["size"]
    )
    assert not json.loads((raw / "158cite").read_text())["results"]
