import csv
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
checks = list(csv.DictReader((here / "checks.csv").open()))
receipts = json.loads((here / "sources.json").read_text())["items"]
for k, v in receipts.items():
    assert v["url"].startswith("https://") or v["url"].startswith("http://")
    if len(sys.argv) > 1 and v["bytes"]:
        raw = Path(sys.argv[1]) / k
        assert (
            raw.stat().st_size == v["bytes"]
            and hashlib.sha256(raw.read_bytes()).hexdigest() == v["sha256"]
        ), k
import re
import subprocess

assert [r["id"] for r in checks] == [f"mee32-{i:02}" for i in range(1, 12)]
assert 1988 + 11 == 1999 and 2012 - 1999 == 13 and 548 - 331 + 1 == 218
assert [v / 10 for v in [156, 136, 38, 35]] == [15.6, 13.6, 3.8, 3.5]
assert (
    checks[4]["root"] == "anemia-first" and checks[4]["status"] == "conflict_as_printed"
)
if len(sys.argv) > 1:
    b = Path(sys.argv[1])

    def extract(path, *args):
        return subprocess.check_output(
            ["pdftotext", "-layout", *args, str(b / path), "-"], text=True
        )

    item = json.loads((b / "ci").read_text())["items"][0]
    assert (
        item["prism:publicationDate"] == "1999-09"
        and str(item["prism:startingPage"]) == "548"
    )
    assert "336" in item["title"] and "肺原発" in item["title"]
    assert "548" in extract("jfull", "-f", "218", "-l", "218")
    assert (
        "no case of primary EMC arising from lung has been previously reported"
        in (b / "PMC3487864").read_text()
    )
    t = extract("epdf", "-f", "335", "-l", "336")
    for s in (
        "E-PS-22-002",
        "PRRC1",
        "M. Say",
        "156x136mm",
        "38x35mm",
        "5 cycles",
        "pelvectomy",
    ):
        assert s in t, s
    notices = json.loads((b / "ecpn").read_text())["resultList"]["result"][0][
        "commentCorrectionList"
    ]["commentCorrection"]
    assert len(notices) == 4
    text = " ".join(extract("pdferr" + x["id"]) for x in notices)
    assert "E-PS-22-008" in text and not re.search(
        "E-PS-22-002|PRRC1", text, re.IGNORECASE
    )
    assert (
        json.loads((b / "epg").read_text())["resultList"]["result"][0]["issue"]
        == "9 suppl 1"
    )
print("Checked the two supplement items and scope of the priority comparison.")
