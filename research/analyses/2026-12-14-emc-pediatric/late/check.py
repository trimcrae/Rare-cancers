"""Verify citation overlap offline. Pass a directory of original responses to check texts."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

r = json.loads(Path(__file__).with_name("sources.json").read_text())
ss = r["sss"]["citing"]
pm = {m["PubMed"] for m in ss if "PubMed" in m}
doi = {m["DOI"].lower() for m in ss if "DOI" in m}
assert len(ss) == 9 and len(doi) == len(pm) == 8
assert pm == {m["id"].split()[1] for m in r["abs"]["records"]}
assert set(r["pub"]["citing"]) == {m["PubMed"] for m in ss if "PubMedCentral" in m}


def matching(s):
    return next(
        m["PubMed"]
        for m in ss
        if "PubMed" in m
        and ("pmid:" + m["PubMed"] in s or "doi:" + m["DOI"].lower() in s.lower())
    )


oc = [matching(k) for k in r["cite"]["citing"]]
assert len(oc) == 7 and len(set(oc)) == 6 and oc.count("36326382") == 2
a, b = (r[k]["identity"] for k in ["cr0", "cr1"])
assert a["title"] == b["title"] and a["DOI"] != b["DOI"]
assert (a["volume"], a["page"], b["volume"], b["page"]) == ("110", "e24", "111", "e50")
print(
    "9 candidate reports, 4 PubMed links, 7 OpenCitations links to 6 reports. Two distinct same-title records."
)
if len(sys.argv) == 1:
    raise SystemExit
d = Path(sys.argv[1])


def read(k):
    raw = (d / k).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == r[k]["hash"], k
    return raw


def xml(k):
    return ET.fromstring(read(k))


def norm(s):
    return " ".join(s.split())


def pdf(k):
    return norm(
        subprocess.check_output(["pdftotext", "-", "-"], input=read(k)).decode()
    )


for k in r:
    if "hash" in r[k]:
        read(k)
for m in ss:
    if "PubMed" not in m:
        continue
    if "PubMedCentral" in m:
        assert "10.1177/230949901402200331" in read("PMC" + m["PubMedCentral"]).decode()
    else:
        assert "10.1177/230949901402200331" in [
            t.get("DOI")
            for t in json.loads(read("cr" + m["PubMed"]))["message"]["reference"]
        ]
for k in ["ncbix", "PMC6485760"]:
    ref = xml(k).find('.//ref[@id="R17"]/mixed-citation')
    assert ref.findtext("elocation-id") == "e50" and ref.findtext("volume") == "111"
    assert ref.find("elocation-id").tail == ".21310350" and ref.find("pub-id") is None
dental = next(
    m
    for m in xml("rompub").findall(".//PubmedArticle")
    if m.findtext(".//PMID") == "21310350"
)
assert (
    dental.findtext(".//Volume") == "111"
    and dental.findtext(".//Issue") == "3"
    and b["issue"] == "1"
    and dental.findtext(".//MedlinePgn") == "e50-5"
    and "apical leakage" in dental.findtext(".//ArticleTitle")
)
alk = pdf("alkpdf")
assert "2011;111:e50." in alk and "21310350" not in alk
assert "lung metastasis occurred 5 months postexcision" in alk
assert "lobectomy" not in alk and "carboplatin" not in alk
case = pdf("capture")
assert (
    "right middle lobectomy" in case and "she was in remission radiologically" in case
)
rom = pdf("rompdf")
assert "locoregional tumor dissemination to the skull base" in rom
assert "Current case (2017)" in rom
kim = norm("".join(xml("kim").itertext()))
assert "remaining tumor showed a decreased size and enhancement" in kim
for name, index in [("cross", 9), ("cralk", 16)]:
    assert json.loads(read(name))["message"]["reference"][index]["DOI"] == b["DOI"]
assert xml("pmalk").findall(".//Reference")[16].find("ArticleIdList") is None
assert (
    "30985717"
    not in json.loads(read("dental"))["linksets"][0]["linksetdbs"][0]["links"]
)
assert {x["citing"].split("pmid:")[1].split()[0] for x in json.loads(read("oc1"))} == {
    "30985717",
    "25550031",
}
assert json.loads(read("oc0")) == []
assert (
    json.loads(read("pub"))["linksets"][0]["linksetdbs"][0]["links"]
    == r["pub"]["citing"]
)
assert [n["externalIds"] for n in json.loads(read("sss"))["citations"]] == ss
assert [n["citing"] for n in json.loads(read("cite"))] == r["cite"]["citing"]
print("Public archives, references and treatment context verified.")
