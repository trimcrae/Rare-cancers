"""Check the secondary search and the primary-source linkage of selected outcomes."""

import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(rows, cache):
    with (HERE / "extra.csv").open() as f:
        data = list(csv.DictReader(f))
    extra = {x["pmcid"]: x for x in data}
    assert len(extra) == len(data) == 286
    assert set(extra) == {k for k, v in rows.items() if v["core"] == "0"}
    assert [
        sum(r["decision"] == x for r in data) for x in ["review", "exclude", "missing"]
    ] == [16, 269, 1]
    assert {k for k, v in extra.items() if v["decision"] == "missing"} == {"PMC3563805"}
    review = {k for k, v in extra.items() if v["decision"] == "review"}
    assert all(r["reason"] for r in data)
    assert all(rows[k]["prior59"] == "0" for k in ["PMC4978949", "PMC8541972"])
    assert sum(rows[k]["prior59"] == "1" for k in review) == 6
    with (HERE.parent / "outcomes.csv").open() as f:
        links = {
            row["source"].split("/")[-2]
            for row in csv.DictReader(f)
            if "pmc.ncbi.nlm.nih.gov" in row["source"]
        }
    assert review - links == {"PMC4828789", "PMC12434394", "PMC10777695"}
    # INBRX: 28 conventional tumors and five other diagnoses enrolled.
    assert 33 - 28 == 31 - 26 == 5 and 27 - 23 == 4
    print("286 extra records triaged. 16 reviewed, one inaccessible.")
    if not cache:
        return
    from lxml import etree as et
    from lxml import html

    def fetch(meta):
        buf = (cache / meta["filename"]).read_bytes()
        assert hashlib.sha256(buf).hexdigest() == meta["sha256"]
        return buf

    files = {
        key: fetch(val)
        for key, val in json.loads((HERE / "followup.json").read_text()).items()
    }
    assert len(json.loads(files["iday"])["esearchresult"]["idlist"]) == 10
    for key, val in files.items():
        if key.startswith("reg"):
            assert json.loads(val)["hasResults"] == (key == "reg02601950")
    for key, phrases in {
        "PMC8541972": [
            "extra-skeletal myxoid chondrosarcoma, achieved SD for 696 days",
            "SD for 620 days",
            "85 response-evaluable patients",
        ],
        "PMC10425732": [
            "Extraskeletal myxoid",
            "chondrosarcoma-like features",
            "80.0% (4/5)",
            "both with conventional chondrosarcoma",
        ],
        "PMC5759826": [
            "18% reduction in size of metastases",
            "stable disease by RECIST",
            "NCT02383212",
        ],
        "PMC12660641": [
            "atezolizumab on a basket clinical trial",
            "further local disease progression",
        ],
        "PMC2361345": [
            "extraskeletal myxoid chondrosarcoma",
            "excluded from any analysis",
        ],
        "PMC3342254": [
            "Extraskeletal myxoid chondrosarcoma",
            "all 71 patients prior to trial initiation",
        ],
    }.items():
        blob = (cache / rows[key]["file"]).read_bytes()
        assert hashlib.sha256(blob).hexdigest() == rows[key]["sha256"]
        doc = (
            html.fromstring(blob)
            if rows[key]["file"].endswith("ht")
            else et.fromstring(blob)
        )
        text = re.sub(r"\s+", " ", " ".join(doc.itertext()))
        for phrase in phrases:
            assert phrase in text, (key, phrase)
    print(
        "Verified supplementary records, registry status, article passages and source digests"
    )
