"""Cross-check the transcription and optionally the frozen public records."""

import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

base = Path(__file__).resolve().parent
sources = json.loads((base / "sources.json").read_text())
ups, ongoing, stopped = 16, 4, 12
lms_interim, lms_excluded, lms_evaluable = 20, 1, 23
assert ongoing + stopped == ups
lms = lms_evaluable + lms_excluded
assert ups + lms == 40 and ups + lms_interim == 36
for key, r in sources.items():
    assert r["url"].startswith("https://")
    if "error" in r:
        continue
    assert len(r["sha256"]) == 64
    if sys.argv[1:]:
        raw = Path(sys.argv[1])
        assert hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"], key
if sys.argv[1:]:

    def read(name):
        return json.loads((raw / name).read_bytes())

    trial = "NCT03277924"
    assert read("im")["protocolSection"]["statusModule"]["completionDateStruct"] == {
        "date": "2024-06-30",
        "type": "ACTUAL",
    }
    assert read("ct8")["totalCount"] == 1
    assert (
        read("ct8")["studies"][0]["protocolSection"]["identificationModule"]["nctId"]
        == trial
    )
    assert read("oa8")["meta"]["count"] == len(read("oa8")["results"]) == 7
    for name in ("up0", "up1"):
        assert read(name)["message"]["total-results"] == 0
    for name, s in (
        ("lms23", "Between January 2022 and February 2023, 20 pts"),
        (
            "lms",
            "From January 2002 to July 2023, 24 patients were enrolled and 23 were evaluable",
        ),
    ):
        m = read(name)["message"]
        assert (
            s in m["abstract"]
            and m["clinical-trial-number"][0]["clinical-trial-number"].upper() == trial
        )
    pub = ET.parse(raw / "pubs").find(".//MedlineCitation[PMID='39356980']")
    assert pub.findtext(".//DataBank/AccessionNumberList/AccessionNumber") == trial
    assert "January 2002" in "".join(pub.itertext())
    pdf = " ".join(
        subprocess.check_output(["pdftotext", raw / "zenpdf", "-"], text=True).split()
    )
    for phrase in (
        trial,
        "cohort 7A",
        "January 2022 to June 2024, 16 patients",
        "January 9, 2025",
        "4 (25%) patients were still receiving",
        "12 (75%) had discontinued",
    ):
        assert phrase in pdf, phrase
    print("Source digests, trial links, counts and dates checked.")
print(
    f"7A + 7B = {ups + lms} reported enrollments ({ups + lms_interim} with earlier LMS report). Cohort 8 unresolved."
)
