import hashlib
import json
import sys
from pathlib import Path

s = json.loads(Path(__file__).with_name("sources.json").read_text())
assert all(
    s[k]["status"] == 202 and s[k]["bytes"] < 1024
    for k in ["published", "documents", "sitc", "press", "patientpage"]
)
if len(sys.argv) > 1:
    d = Path(sys.argv[1])
    for k, a in s.items():
        if "sha256" in a:
            assert hashlib.sha256((d / k).read_bytes()).hexdigest() == a["sha256"]
    for k in ["published", "documents", "sitc", "press", "patientpage"]:
        assert "sgcaptcha" in (d / k).read_text()

    def read(k):
        return json.loads((d / k).read_text())

    assert read("cross")["message"]["DOI"] == read("annoa")["doi"].split("doi.org/")[1]
    assert not read("annoa")["abstract_inverted_index"]
    assert [read(k)["esearchresult"]["count"] for k in ("coauthors", "pemb")] == [
        "13",
        "1",
    ]
print("Checked metadata and access boundaries")
