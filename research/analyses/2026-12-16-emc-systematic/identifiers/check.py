"""Verify DOI aliases, title metadata and PubMed links for the selected case reports."""

import hashlib
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import unquote
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
target = here / "sources.json"
dois = [
    "10.1002/jor.24463",
    "10.1016/s1084-8592%2896%2970025-5",
    "10.14694/EDBK_175378",
    "10.25259/Cytojournal_61_2020",
    "10.5035/nishiseisai.69.26",
]
pmids = ["10524534", "14708728", "39303998", "40204245", "9060608", "9445142"]
urls = {
    "pubmed": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id="
    + ",".join(pmids)
}
for i, d in enumerate(dois):
    urls[f"cr{i}"] = "https://api.crossref.org/works/" + d
if "--fetch" in sys.argv:
    raw = Path(sys.argv[1])
    results = {}
    for k, url in urls.items():
        for wait in (0.7, 3, 10):
            time.sleep(wait)
            try:
                with urlopen(
                    Request(url, headers={"User-Agent": "EMC-citation-checks/1.0"}),
                    timeout=24,
                ) as res:
                    b = res.read()
                break
            except OSError:
                if wait == 10:
                    raise
        p = raw / k
        p.write_bytes(b)
        results[k] = {
            "url": url,
            "sha256": hashlib.sha256(b).hexdigest(),
            "retrieved": datetime.now(UTC).isoformat(),
        }
        if k == "pubmed":
            results[k]["articles"] = [
                {
                    "pubmed_url": "https://pubmed.ncbi.nlm.nih.gov/"
                    + x.findtext(".//PMID")
                    + "/",
                    "title": "".join(x.find(".//ArticleTitle").itertext()),
                    "relations": [
                        c.attrib["RefType"] for c in x.findall(".//CommentsCorrections")
                    ],
                }
                for x in ET.fromstring(b)
            ]
        else:
            d = json.loads(b)["message"]
            results[k].update(
                doi=d["DOI"], title=d["title"][0], update=d.get("update-to", [])
            )
        print(k, results[k].get("title"), flush=True)
    target.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")
meta = json.loads(target.read_text())
assert [x["pubmed_url"].split("/")[-2] for x in meta["pubmed"]["articles"]] == pmids
assert all(
    "Retract" not in q for t in meta["pubmed"]["articles"] for q in t["relations"]
)
for k, url in urls.items():
    assert meta[k]["url"] == url
    if k != "pubmed":
        actual = meta[k]["doi"].lower()
        expected = unquote(url.split("/works/")[1]).lower()
        if expected == "10.14694/edbk_175378":
            expected = "10.1200/edbk_175378"
        assert actual == expected, (actual, expected)
    if len(sys.argv) > 1:
        assert (
            hashlib.sha256((Path(sys.argv[1]) / k).read_bytes()).hexdigest()
            == meta[k]["sha256"]
        )
print("Verified six PubMed and five Crossref metadata responses")
notice = json.loads((here / "notice.json").read_bytes())
if len(sys.argv) > 1 and "--fetch" not in sys.argv:
    folder = Path(sys.argv[1])
    for k, v in notice.items():
        if v.get("sha256"):
            assert hashlib.sha256((folder / k).read_bytes()).hexdigest() == v["sha256"]
    linked = json.loads(
        (folder.parent.parent / "antecedents/raw/20.json").read_bytes()
    )["resultList"]["result"][0]
    assert linked["pmid"] == "18378543"
    assert any(
        c["type"] == "Erratum in" and c["reference"] == "Oncologist. 2008 May;13(5):618"
        for c in linked["commentCorrectionList"]["commentCorrection"]
    )
    corr = json.loads((folder / "correction_metadata").read_bytes())["message"]
    assert corr["DOI"] == linked["doi"] + "erratum" and corr["page"] == "618-618"
    assert corr["title"][0].lower() == linked["title"].lower().rstrip(".")
    assert json.loads((folder / "ep_notice").read_bytes())["hitCount"] == 0
