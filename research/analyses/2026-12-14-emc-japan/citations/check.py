"""Check internal consistency, and optionally text and digests of the three key reports."""

import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

s = json.loads(Path(__file__).with_name("sources.json").read_text())
p = argparse.ArgumentParser()
g = p.add_mutually_exclusive_group()
g.add_argument("--cache", type=Path)
g.add_argument("--fetch", action="store_true")
args = p.parse_args()
y = s["yoshino"]["doi"]
h = s["child"]["doi"]
r = s["review"]["doi"]
assert s["j1"]["article_dois"] == [y, h]
assert s["j10"]["article_dois"] == [y]
assert s["j25"]["article_dois"] == [h]
assert s["altj1"]["article_dois"] == [h]
assert s["j0"]["status_jstage"] == s["altj0"]["status_jstage"] == "ERR_001"
assert s["altc0"]["records"] == []
(target,) = s["yamTitle"]["records"]
assert target in s["yamjkey"]["records"]
assert (target["volume"], target["start"], target["year"]) == ("31", "182", "1987")
assert (
    target["title"].replace("転移", "転移巣").replace("粘液性", "")
    == "化学療法が肺転移巣に著効を示した骨外性軟骨肉腫の1例"
)
# Heisei 13 and Heisei 12 date the visit and earlier detection.
# Three and thirteen are approximate years from the narrative, not dated scans.
visit_year, lung_report_year = 1988 + 13, 1988 + 12
noticed_year = visit_year - 13
first_excision_year = noticed_year + 3
assert lung_report_year < visit_year
assert visit_year - first_excision_year == 10
assert first_excision_year + 13 > visit_year
print(
    "Two distinct citations to one likely report. Symptom to current visit ~13 years. First excision ~3 years after onset."
)
if args.cache or args.fetch:

    def read(key):
        d = s[key]
        raw = (
            (args.cache / key).read_bytes()
            if args.cache
            else urlopen(d["url"], timeout=40).read()
        )
        assert hashlib.sha256(raw).hexdigest() == d["sha256"], key
        return raw

    def pages(k):
        txt = subprocess.run(
            ["pdftotext", "-raw", "-", "-"],
            input=read(k),
            capture_output=True,
            check=True,
        ).stdout.decode()
        return ["".join(v.split()) for v in txt.split("\f")]

    a = pages("yoshino")
    b = pages("child")
    xml = ET.fromstring(read("review"))
    assert "Oneyearlater,thesubcutaneoustumorhaddisappeared." in a[0]
    assert all(
        phrase in a[0]
        for phrase in [
            "初診:平成13年3月16日",
            "初診の13年前に",
            "その3年後",
            "平成12年某大学病院で,再発および肺転移",
        ]
    )
    assert "腫瘤の発生から13年" in a[2]
    assert (
        "5×2×5cm" in a[2]
        and "4×2×3cmの皮下腫瘤" in a[2]
        and "肺転移に対する化学療法" in a[2]
    )
    assert "CDDPとADM" in a[3] and "CDDPとADM" in b[2]
    assert (
        target["title"] in a[3]
        and "化学療法が肺転移巣に著効を示した骨外性軟骨肉腫の1例" in b[4]
    )
    assert "31巻:182,1987" in a[3] and "31：182，1987" in b[4]
    ref = xml.find(".//ref[@id='CR139']")
    assert ref.findtext(".//pub-id") == y
    citing = [
        el for el in xml.iter("p") if el.find(".//xref[@rid='CR139']") is not None
    ]
    assert len(citing) == 1
    assert "13 years after initial diagnosis" in " ".join(
        "".join(citing[0].itertext()).split()
    )
    print(
        "Verified PDF text for both Japanese reports, XML citation and timing statement."
    )
    if args.cache:
        for k, d in s.items():
            if "sha256" in d:
                read(k)
        assert json.loads(read("yss"))["citations"][0]["externalIds"]["DOI"] == r
        assert json.loads(read("reviewerr"))["message"]["total-results"] == 0
        assert not ET.fromstring(read("reviewrec")).findall(".//CommentsCorrections")
        assert len(json.loads(read("reviewss"))["citations"]) == 6
        assert json.loads(read("reviewoa"))["cited_by_count"] == 9
        assert json.loads(read("reviewcr"))["message"]["is-referenced-by-count"] == 9
        assert json.loads(read("coa"))["cited_by_count"] == 0
        assert json.loads(read("css"))["citations"] == []
        assert "398" in pages("other2")[3] and "403" in pages("other2")[3]
        print("Cached source hashes, citations and correction-link checks passed.")
