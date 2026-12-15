"""Check the search frame, stratum counts and optional trial source passages."""

import csv
import hashlib
import json
import sys
import unicodedata
from pathlib import Path

screen = list(csv.DictReader(Path("screen.csv").read_text().splitlines()))
assert len({a["pmcid"] for a in screen}) == len(screen) == 28
assert (
    sum(
        a["screen"]
        in ["XML unavailable", "Meeting collection not individually screened"]
        for a in screen
    )
    == 8
)
recruited = (39, 36, 36, 34)
abstract = (38, 37, 36, 34)
assert sum(recruited) == sum(abstract) == 145 and abstract != recruited


def diff(x, y):
    return tuple(a - b for a, b in zip(x, y, strict=True))


started = (38, 35, 34, 31)
eligible = (36, 35, 34, 31)
assert diff(recruited, started) == (1, 1, 2, 3)
assert diff(started, eligible) == (2, 0, 0, 0)
assert sum(started) == 138 and sum(eligible) == 136
evaluable = diff(eligible, (5, 2, 4, 4))
assert evaluable == (31, 33, 30, 27) and sum(evaluable) == 121
assert (4 + 2 + 5, 7 + 9 + 17) == (11, 33) != (13, 31)

if len(sys.argv) > 1:
    import pymupdf
    from lxml import etree, html

    folder = Path(sys.argv[1])

    def data(k):
        return json.loads((folder / k).read_text())

    for k, r in json.loads(Path("sources.json").read_text()).items():
        if "sha256" in r:
            assert (
                hashlib.sha256((folder / k).read_bytes()).hexdigest() == r["sha256"]
            ), k
    assert {
        i["pmcid"] for k in ("ep0", "ep1") for i in data(k)["resultList"]["result"]
    } == {a["pmcid"] for a in screen}

    def normalize(s):
        return " ".join(unicodedata.normalize("NFKC", s).split())

    def pdf(k, n):
        with pymupdf.open(folder / k) as doc:
            return normalize(doc[n - 1].get_text())

    def article(k):
        return normalize(" ".join(etree.parse(str(folder / k)).getroot().itertext()))

    assert "38 angiosarcoma, 37 leiomyosarcoma" in pdf("axpdf", 1)
    p = pdf("axpdf", 3)
    for s in [
        "39 angiosarcoma, 36 leiomyosarcoma",
        "138 patients",
        "extraskeletal myxoid chondrosarcoma",
        "36 eligible started",
        "121 patients",
    ]:
        assert s in p, s
    assert "Number of patients starting trial treatment 38 35 34 31" in pdf("axi", 48)
    p = pdf("axpdf", 5)
    for s in [
        "13/31 15/33 17/30 9/27 54/121",
        "4/7",
        "2/9",
        "5/17",
        "All 136 patients who started axitinib",
    ]:
        assert s in p, s
    cap = "partial response (20%) and progression (−30%)"
    assert cap in pdf("axpdf", 6) and cap in article("PMC10628187")
    for k in ["axnat", "axfig"]:
        assert cap in normalize(
            html.fromstring((folder / k).read_text()).text_content()
        )
    p = pdf("axi", 43)
    for s in ["30% decrease", "20% increase", "absolute increase of at least 5mm"]:
        assert s in p
    assert not data("axcr")["message"].get("update-to")
    assert data("axcor")["esearchresult"]["idlist"] == ["37684354"]
    assert not etree.parse(str(folder / "axpub")).xpath("//CommentsCorrections")
    assert "Malignant solitary fibrous tumour" in pdf(
        "ged", 4
    ) and "Extra-skeletal myxoid chondrosarcoma" in pdf("ged", 4)
    assert (
        "extra-skeletal myxoid chondrosarcoma in the gemcitabine and docetaxel group"
        in article("PMC5622179")
    )
    assert "will all be published separately" in article("PMC5622179")
    reg = data("reg")
    assert not reg["hasResults"]
    proto = reg["protocolSection"]
    assert proto["designModule"]["enrollmentInfo"] == {"count": 72, "type": "ACTUAL"}
    assert (
        proto["armsInterventionsModule"]["armGroups"][2]["label"]
        == "Group C: extra-skeletal myxoid"
    )
    assert (
        "progression of disease by Choi criteria"
        in proto["eligibilityModule"]["eligibilityCriteria"]
    )
    assert "SARC007" in (folder / "sarcres1").read_text()
    assert "IRB documentation" in pdf("form", 1)
    eu = normalize(
        " ".join(html.parse(str(folder / "axeures")).find(".//body").itertext())
    )
    for phrase in [
        "Started Cycle 1 Treatment 38 35 34 31 Completed 33 33 30 27",
        "31 33 30 27 Units: patients Alive and Progression Free 13 15 17 9",
        "31 33 30 26 Units: percent",
        "17 / 36 (47.22%)",
        "using Choi criteria",
    ]:
        assert phrase in eu, phrase
    assert "myxoid" not in eu.lower()
    assert "limited subset of patients" in article("PMC10628187")
    assert data("axep")["hitCount"] == 1
    print("Source checks passed")
print("Verified trial counts and 28 records")
