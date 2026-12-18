"""Verify the article identity against the frozen earlier receipt."""

import hashlib
import json
import sys
from pathlib import Path

p = Path(__file__).resolve().parent
d = json.loads((p / "sources.json").read_text())["items"]
prior = json.loads(
    (p.parents[1] / "2026-12-17-emc-treatment/matrix/sources.json").read_text()
)["items"]["fonp"]
assert d["paper"]["sha256"] == prior["sha256"]
assert d["early"]["doi"] != d["issue"]["doi"]
if len(sys.argv) > 1:
    base = Path(sys.argv[1])
    for k, x in d.items():
        assert hashlib.sha256((base / k).read_bytes()).hexdigest() == x["sha256"]
    a, b = [json.loads((base / k).read_bytes())["message"] for k in ("early", "issue")]
    assert a["title"] == b["title"]
    for x in [a, b]:
        assert [t["family"] for t in x["author"]] == [
            "Aigner",
            "Oliveira",
            "Nascimento",
        ]
    assert a["alternative-id"] == ["3800036"] and a["published-online"][
        "date-parts"
    ] == [[2003, 12, 5]]
    assert b["page"] == "214-221" and b["volume"] == "17"
    html = (base / "publisher").read_text()
    assert all(k in html for k in ["2003/12/05", b["DOI"], d["paper"]["url"]])
print("Article and version receipts verified")
