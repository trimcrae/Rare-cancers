"""Check selected published observations. Readers must assess the chronology."""

import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
j = json.loads((here / "sources.json").read_text())
anchors = {
    "ed": [
        "diagnosis of EMC metastasis",
        "multiple pulmonary metastases",
        "died eight months later due to disease progression",
        "49 cycles of trabectedin",
        "after the discovery of the lung metastases, the patient was treated with pazopanib and sirolimus",
        "radiologic features of the pulmonary lesions",
    ],
    "8339337": [
        "did not have any shortness of breath, cough, or chest pain",
        "remained asymptomatic while on treatment",
        "stable lung nodules",
    ],
    "9263521": [
        "fatigue, high blood pressure, endocrine failure, and diarrhea",
        "stable lung lesions",
        "Pazopanib was halted for 2 months",
    ],
    "9831112": [
        "July 2020, pazopanib",
        "in October 2021, dyspnea and cough appeared",
        "eribulin mesylate, the pleural effusion improved",
    ],
    "9830299": [
        "pazopanib in 2016",
        "continued pazopanib until 2020",
        "eight cycles of trabectedin",
        "progressive breathlessness since starting treatment",
    ],
    "5574947": [
        "6 F 42 ESMC",
        "7 M 72 EMC",
        "7 Pazopanib Fatigue Stable disease 8",
        "(Patient 8)",
        "2.5 years with stable disease and an excellent quality of life",
    ],
    "5687737": [
        "myxoid chondrosarcoma Sunitinib, radiation, nivolumab 19 SD",
        "myxoid chondrosarcoma PD 2",
        "Adverse events by grade",
    ],
}
assert all(j[k]["status"] == 200 and len(j[k]["sha256"]) == 64 for k in anchors)
assert j["ed"]["doi"] == "10.1016/j.patol.2023.12.002"


def rawcheck(raw):
    import fitz
    from lxml import etree, html

    for k, v in j.items():
        if v["status"] == 200:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    for k, phrases in anchors.items():
        s = (
            html.parse(str(raw / k)).getroot().text_content()
            if k == "ed"
            else " ".join(etree.parse(str(raw / k)).find("body").itertext())
        )
        for t in phrases:
            assert t in " ".join(s.split()), (k, t)
    searches = [json.loads((raw / f"oa{i}").read_text())["results"] for i in range(4)]
    assert list(map(len, searches)) == [24, 0, 0, 2]
    assert searches[3][0]["doi"].endswith(j["ed"]["doi"])
    assert (
        "extraskeletal myxoid chondrosarcoma subtypes"
        in json.loads((raw / "cr2").read_text())["message"]["abstract"]
    )
    doc = fitz.open(raw / "do3", filetype="pdf")
    assert [
        i + 1 for i, p in enumerate(doc) if "pazopanib" in p.get_text().lower()
    ] == [5, 7]
    print("Search, full texts and chronology anchors verified.")


if __name__ == "__main__":
    print("Checked manifest for", len(anchors), "clinical articles.")
    if len(sys.argv) > 1:
        rawcheck(Path(sys.argv[1]))
