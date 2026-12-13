"""Recheck aggregate counts or the publisher workbook, article and linked registry."""

import hashlib
import io
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
HIST = {
    "DDLPS": 25,
    "LMS": 9,
    "UPS": 5,
    "AS": 4,
    "MFS": 2,
    "PLS": 2,
    "MS": 1,
    "PRMS": 1,
    "MGCT": 1,
}
BOR = {"CR": 1, "PR": 12, "SD": 29, "PD": 5, "NE": 3}
BINS = {"76-99%": 0, "50-75%": 0, "25-49%": 1, "<25%": 2}
sources = json.loads((HERE / "sources.json").read_text())


def verify(cache):
    import fitz
    import openpyxl

    def load(name):
        b = (cache / name).read_bytes()
        assert hashlib.sha256(b).hexdigest() == sources[name]["sha256"], name
        return b

    doc = fitz.open(stream=load("alterpdf"), filetype="pdf")
    methods = " ".join(doc[8].get_text().split())
    assert (
        "extraskeletal myxoid chondrosarcoma" in methods
        and "excluded from this study" in methods
    )
    assert "79.1% [35/46]" in " ".join(doc[1].get_text().split())
    for k in ("moe1", "moe2", "moe3"):
        load(k)
    wb = openpyxl.load_workbook(
        io.BytesIO(load("moe4")), read_only=True, data_only=True
    )
    rows = list(wb.worksheets[0].values)
    assert rows[0][17:19] == ("Histology", "Best confirmed efficacy")
    base = {r[0]: r[17:19] for r in rows[1:]}
    assert len(base) == len(rows) - 1 == 50
    assert Counter(h for h, _ in base.values()) == HIST
    assert Counter(br for _, br in base.values()) == BOR
    trajectories = list(wb.worksheets[1].values)
    assert trajectories[0][1:3] == ("Histology", "Best confirmed efficacy")
    assert all(base[r[0]] == r[1:3] for r in trajectories[1:])
    assert {r[0] for r in trajectories[1:]} == {
        k for k, (_, br) in base.items() if br != "NE"
    }
    reg = json.loads(load("nrgctl"))
    assert reg["protocolSection"]["identificationModule"]["nctId"] == "NCT03217266"
    results = reg["resultsSection"]
    bs = results["baselineCharacteristicsModule"]
    title = "Cohort A: Dose Level 1 (3x/Week)"
    assert bs["groups"][0]["title"] == "Group I: " + title

    def count(records, group):
        return next(int(row["value"]) for row in records if row["groupId"] == group)

    assert count(bs["denoms"][0]["counts"], "BG000") == 3
    hist = next(
        m for m in bs["measures"] if m["title"] == "Histology from Central Review"
    )
    case = next(
        c
        for cat in hist["classes"]
        for c in cat["categories"]
        if c.get("title") == "Extraskeletal myxoid chondrosarcoma"
    )
    assert count(case["measurements"], "BG000") == 1
    outcomes = {
        m["title"]: m for m in results["outcomeMeasuresModule"]["outcomeMeasures"]
    }
    assert outcomes["Tumor Volume Changes"]["reportingStatus"] == "NOT_POSTED"
    for label, expected in [
        ("Percent of Necrosis in Final Surgical Resection Specimen", BINS),
        (
            "Number of Participants With Pathologic Complete Response (PCR) in Final Surgical Resection Specimen",
            {None: 0},
        ),
        ("Number of Participants With Local Failure", {None: 1}),
        ("Number of Participants With Disease or Death From Any Cause", {None: 1}),
        ("Number of Participants Who Died", {None: 0}),
    ]:
        o = outcomes[label]
        assert (
            o["groups"][0]["title"] == title
            and count(o["denoms"][0]["counts"], "OG000") == 3
        )
        assert {
            c.get("title"): count(c["measurements"], "OG000")
            for cls in o["classes"]
            for c in cls["categories"]
        } == expected
    assert json.loads(load("lexb"))["id"] == "https://openalex.org/W4417530841"
    for i in [0, 1, 3, 7, 8, 9, 10, 11, 12]:
        matches = json.loads(load("idx" + str(i)))["results"]
        assert matches == (
            [] if i in (7, 8, 9, 10) else [{"id": "https://openalex.org/W4417530841"}]
        )


if __name__ == "__main__":
    assert sum(HIST.values()) == sum(BOR.values()) == 50
    assert sum(BOR.values()) - BOR["NE"] == 47
    assert sum(BINS.values()) == BINS["25-49%"] + BINS["<25%"] == 3
    assert round(100 * 35 / 46, 1) == 76.1
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print(
        "Checked 50 ALTER-S007 efficacy records in aggregate, 47 with trajectories, and the NRG-DT001 pathology constraint."
    )
