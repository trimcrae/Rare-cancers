"""Replay discovery, source hashes, masked text digests and reference edges."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

D = Path(__file__).resolve().parent
ORIGINALS = {
    "25412843": "10.1038/modpathol.2014.155",
    "34069269": "10.3390/cancers13102390",
    "35110418": "10.1158/1078-0432.ccr-21-3874",
}


def read(file):
    with (D / file).open() as src:
        return list(csv.DictReader(src))


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def raw_check(base):
    def raw(part, key):
        return base / part / "raw" / key

    def registry(key):
        return json.loads(raw("courses18", key).read_bytes())["protocolSection"]

    def root(section, name):
        return ET.parse(raw(section, name)).getroot()

    receipts = 0
    for section in ("additions", "passages", "courses18", "registry18", "geddis"):
        rows = json.loads((D / section / "sources.json").read_bytes())["items"]
        for k, r in rows.items():
            if not r.get("sha256"):
                continue
            data = raw(section, k).read_bytes()
            assert r["url"].startswith("https://") and r["checked"]
            assert hashlib.sha256(data).hexdigest() == r["sha256"], (section, k)
            receipts += 1

    for seed in ORIGINALS:
        name = "c" + seed
        doc = json.loads(raw("additions", name).read_bytes())
        ids = [x["id"] for x in doc["citationList"]["citation"]]
        assert len(ids) == doc["hitCount"]
        assert ids == [r["identifier"] for r in discovery if r["file"] == name]
    search = json.loads(raw("courses18", "review").read_bytes())
    assert search["hitCount"] == len(search["resultList"]["result"]) == 90
    assert [i["id"] for i in search["resultList"]["result"]] == [
        i["identifier"] for i in discovery if i["file"] == "review"
    ]
    for r in roster:
        origin, key = r["file"].split("/")
        assert origin == r["origin"]
        p = raw(origin, key)
        title = r["title"]
        if key.startswith(("med", "extra")) or key == "also":
            a = next(
                x
                for x in ET.parse(p).findall("PubmedArticle")
                if norm(x.find(".//PMID")) == r["record"][5:]
            )
            assert norm(a.find(".//ArticleTitle")) == title
            ab = norm(a.find(".//Abstract"))
        elif key.startswith("PPR"):
            m = json.loads(p.read_bytes())["resultList"]["result"][0]
            assert m["title"] == title and m["doi"] == r["record"]
            ab = m.get("abstractText", "")
        elif key.startswith("PMC"):
            assert key[:-1] == r["record"]
            assert (
                next(
                    i for i in search["resultList"]["result"] if i["id"] == r["record"]
                )["title"]
                == title
            )
            xml = raw(origin, key[:-1] + "x")
            ab = norm(ET.parse(xml).find(".//abstract")) if xml.is_file() else ""
        elif key == "axpdf":
            assert (
                p.read_bytes().startswith(b"%PDF") and r["record"] == "ISRCTN60791336"
            )
            ab = ""
        else:
            m = json.loads(p.read_bytes())["protocolSection"]
            assert m["identificationModule"]["briefTitle"] == title
            assert "CTG:" + m["identificationModule"]["nctId"] == r["record"]
            ab = m["descriptionModule"]["briefSummary"]
            terms = m.get("eligibilityModule", {}).get("eligibilityCriteria", "")
            if re.search("chondrosarcoma|extra.?skeletal", terms, re.IGNORECASE):
                ab += " " + terms
        assert ("yes" if ab else "no") == r["abstract"]
        assert (
            hashlib.sha256(f"{r['rank']}. {title}\n{ab}\n".encode()).hexdigest()
            == r["digest"]
        ), r["rank"]

    for r in edges:
        if not r["xml"]:
            assert not (r["reference"] or r["links"])
            continue
        x = root("passages", r["xml"])
        assert x.findtext('.//article-id[@pub-id-type="pmid"]') == r["citing"]
        seed = r["cited"]
        ids = [
            ref.get("id")
            for ref in x.findall(".//ref")
            if seed in norm(ref) or ORIGINALS[seed] in norm(ref).lower()
        ]
        assert ids and "|".join(ids) == r["reference"]
        assert sum(
            k in a.get("rid", "").split() for k in ids for a in x.findall(".//xref")
        ) == int(r["links"])

    def article(section, key):
        return norm(root(section, key))

    assert "extraskeletal myxoid CHS" in article("passages", "PMC8155983")
    sarcoma = article("registry18", "PMC9187109")
    review = article("passages", "PMC10247984")
    assert "NCT01154452" in sarcoma and "NCT00833417" not in sarcoma
    assert re.search(r"advanced stage sarcoma.{0,65}NCT00833417", review)
    assert (
        "Basal Cell Carcinoma"
        in json.loads(raw("registry18", "NCT00833417").read_bytes())["protocolSection"][
            "identificationModule"
        ]["briefTitle"]
    )
    assert (
        "Adult Extraskeletal Myxoid Chondrosarcoma"
        in registry("NCT01154452")["conditionsModule"]["conditions"]
    )
    assert "03886311" in norm(root("courses18", "PMC10206273").find(".//article-title"))
    assert "Doxorubicin" in [
        g["label"]
        for g in registry("NCT01440088")["armsInterventionsModule"]["armGroups"]
    ]
    s = article("courses18", "PMC5362672")
    assert (
        re.search(r"SARC021.{0,210}plus placebo", s) and "either doxorubicin alone" in s
    )
    assert "doxorubicin alone" in article("geddis", "PMC7771354")
    assert "extra-skeletal myxoid chondrosarcoma in the gemcitabine" in article(
        "geddis", "PMC5622179"
    )
    print(
        receipts, "source files verified in discovery, clinical and citation archives"
    )


roster = read("screen/roster.csv")
discovery = read("additions/discovery.csv")
edges = read("passages/edges.csv")
assert len(roster) == 265 and len(edges) == 198
assert Counter(r["action"] for r in discovery) == {"new": 265, "alias": 5, "linked": 54}
assert {r["record"] for r in discovery if r["action"] == "new"} == {
    r["record"] for r in roster
}
assert len({(i["citing"], i["cited"]) for i in edges}) == len(edges)
assert {(r["cited"], r["citing"], r["record"]) for r in edges} == {
    (r["file"][1:], r["identifier"], r["record"])
    for r in discovery
    if r["file"][1:] in ORIGINALS
}
assert sum(bool(x["xml"]) for x in edges) == 131
assert sum(bool(int(x["links"] or 0)) for x in edges) == 127
assert all(x["reading"] and x["locator"] for x in edges)
if len(sys.argv) > 1:
    raw_check(Path(sys.argv[1]))
print("Discovery, roster and reference checks passed")
