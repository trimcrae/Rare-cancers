"""Check cohort identities and counts. Pass the raw directory to check each source snapshot."""

import hashlib
import json
import sys
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

sources = json.loads(Path(__file__).with_name("sources.json").read_bytes())
for k, r in sources.items():
    assert r.get("error") or (r["bytes"] > 0 and len(r["sha256"]) == 64), k
assert sources["im"]["url"].endswith("/NCT03277924")
records = sources["oa2"]["records"]
for doi, token in [
    (sources["ddcs"]["doi"], "DDCS"),
    (sources["ccs"]["doi"], "Clear Cell Sarcoma"),
    ("10.1016/j.annonc.2025.08.3296", "2685O"),
    ("10.1016/j.annonc.2023.09.1151", "1922P"),
    ("10.1016/j.annonc.2024.08.1817", "1725MO"),
]:
    assert token in records["https://doi.org/" + doi]
assert 24 == 21 + 1 + 2 and 19 == 5 + 10 + 4
assert 31 - 5 == 26 == 3 + 3 + 20
assert 26 - 3 == 23 == 2 + 21 and 21 == 3 + 14 + 4
assert 24 + 26 == 50 and 23 + 23 == 46 and 19 + 21 == 40
assert 50 + 17 == 67
print("Checked report identities and arithmetic for two diagnoses.")
if len(sys.argv) == 1:
    sys.exit()
raw = Path(sys.argv[1])
for k, r in sources.items():
    if "sha256" in r:
        b = (raw / k).read_bytes()
        assert len(b) == r["bytes"] and hashlib.sha256(b).hexdigest() == r["sha256"], k


def data(k):
    return json.loads((raw / k).read_bytes())


def check(s, *terms):
    for term in terms:
        assert term in s, term


def article(k):
    return " ".join(" ".join(ET.parse(raw / k).getroot().itertext()).split())


assert {r["doi"]: r["title"] for r in data("oa2")["results"]} == records
assert (
    len(set().union(*(data(f"pb{i}")["esearchresult"]["idlist"] for i in range(3))))
    == 9
)
p = data("im")["protocolSection"]
assert p["identificationModule"]["orgStudyIdInfo"]["id"] == "GEIS-52"
check(
    p["outcomesModule"]["primaryOutcomes"][2]["description"],
    "until month 6 after enrollment",
    "until month 12 after enrollment",
)
check(
    data("ddcs")["message"]["abstract"],
    "NCT03277924",
    "December 2019 and October 2023, 24 pts",
    "23 pts were evaluable",
    "10 of 23 pts (46%)",
    "19 pts with RECIST",
    "at least 14 of 23",
    "two pts (8.4%) ongoing",
)
check(
    article("ccs"),
    "NCT03277924",
    "December 2019 to June 2024, 31 patients",
    "26 patients received",
    "23 patients were evaluable",
    "2025 March 3",
    "3 (11.5%) of the 26 patients were still on treatment",
    "21 had at least 1 radiological",
    "50.1% (11 patients progression-free at 6 months)",
    "date of therapy onset",
    "Kaplan–Meier",
    "at least 10 patients",
    "3 patients (14.3%)",
    "10 of 21 (47.6%)",
)
with ZipFile(raw / "sup") as outer:
    name = next(n for n in outer.namelist() if "Supplementary Materials" in n)
    with ZipFile(BytesIO(outer.read(name))) as doc:
        text = " ".join(
            " ".join(
                t.text or ""
                for t in ET.fromstring(doc.read("word/document.xml")).iter(
                    "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"
                )
            ).split()
        )
        check(
            text,
            "extraskeletal myxoid chondrosarcoma",
            "progression in the last 6 months according to RECIST 1.1",
            "recent diagnosis of metastatic disease",
            "SFT, ASPS, CCS, EMC or DDCS",
            "eligible even if not previously treated",
            "Previous anti-programmed death-1",
        )
        assert "word/media/image1.tif" in doc.namelist()
check(article("PMC13367083"), "53% (9/17)", "2685O")
check(article("PMC12468834"), "1725MO", "20 patients with EWSR1 rearrangements")
check(article("PMC12133756"), "1922p", "PR rate of 33%")
check(article("PMC8230482"), "IMMUNOSARC-1", "Seven SFT patients")
print(
    "Verified snapshot digests, retrieved report text and shared supplement criteria. Figures require visual review."
)
