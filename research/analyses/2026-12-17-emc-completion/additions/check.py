import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def pmdata(f):
    for a in E.parse(f).findall("PubmedArticle"):
        z = {
            r.get("IdType"): norm(r)
            for r in a.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert z["pubmed"] == a.findtext("./MedlineCitation/PMID")
        yield {
            "pmid": z["pubmed"],
            "pmcid": z.get("pmc", ""),
            "doi": z.get("doi", "").lower(),
            "title": norm(a.find(".//ArticleTitle")),
            "year": norm(a.find(".//PubDate/Year"))
            or norm(a.find(".//PubDate/MedlineDate"))[:4],
        }


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


from collections import Counter

rows = read("records.csv")
links = read("discovery.csv")
assert len(rows) == 49 and len({r["record"] for r in rows}) == 49
assert Counter(r["action"] for r in links) == {"new": 42, "alias": 7, "linked": 5}
assert {r["record"] for r in rows} == {
    r["record"] for r in links if r["action"] != "linked"
}
assert all(r["title"] and r["source"].startswith("https://") for r in rows)
assert any(
    t["record"] == "10.30574/gscarr.2025.24.1.0194"
    and t["doi"] == "10.5281/zenodo.17205217"
    and t["action"] == "alias"
    for t in links
)
if len(sys.argv) > 1:
    archive = Path(sys.argv[1]).resolve().parents[1]
    cited = E.parse(archive / "lungcase/raw/cited").findall("PubmedArticle")
    assert [
        norm(a.find(".//ArticleDate"))
        for a in cited
        if a.findtext(".//PMID") == "42020284"
    ] == ["20260317"]
    dates = {
        r.get("doi"): r.get("publication_date")
        for r in json.loads((archive / "scans/raw/citingoa").read_text())["results"]
    }
    assert dates["https://doi.org/10.64898/2026.05.15.26353333"] == "2026-05-20"
    assert dates["https://doi.org/10.19139/soic-2310-5070-3332"] == "2026-07-19"
    for r in links:
        lane, key = r["file"].split("/", 1)
        file = archive / lane / "raw" / key
        assert file.is_file(), r
        if key in ("trialpm", "pmchugh", "pilot"):
            assert any(
                r["record"] == "PMID:" + a["pmid"] and a["title"] == r["title"]
                for a in pmdata(file)
            )
        if key in ("registered", "expansion"):
            assert (
                json.loads(file.read_text())["protocolSection"]["identificationModule"][
                    "nctId"
                ]
                == r["record"].split(":")[1]
            )
print("Discovery and alias records verified")
