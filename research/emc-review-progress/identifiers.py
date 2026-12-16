"""Reconcile six earlier identifiers against PubMed, Crossref and the meeting XML."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent


def extract(archive):
    for name, meta in json.loads((HERE / "sources.json").read_text()).items():
        if hashlib.sha256((archive / name).read_bytes()).hexdigest() != meta["sha256"]:
            raise ValueError(f"Changed source {name}")
    for row in ET.parse(archive / "pm").getroot():
        pmid = row.findtext(".//PMID")
        yield [
            "PMID:" + pmid,
            pmid,
            row.findtext('.//ArticleId[@IdType="doi"]'),
            "".join(row.find(".//ArticleTitle").itertext()),
            row.findtext(".//JournalIssue/PubDate/Year")
            or row.findtext(".//ArticleDate/Year"),
            "https://pubmed.ncbi.nlm.nih.gov/" + pmid + "/",
        ]
    sp = json.loads((archive / "springer").read_text())["message"]
    doi = sp["DOI"].lower()
    yield [
        "DOI:" + doi,
        "",
        doi,
        sp["title"][0],
        str(sp["published"]["date-parts"][0][0]),
        "https://doi.org/" + doi,
    ]
    meeting = ET.parse(archive / "eors")
    doi = meeting.findtext('.//article-id[@pub-id-type="doi"]').lower()
    yield [
        "DOI:" + doi,
        "",
        doi,
        meeting.findtext(".//article-title"),
        meeting.findtext(".//pub-date/year"),
        "https://boneandjoint.org.uk/article/10.1302/1358-992X.2020.11.005/xml",
    ]


if __name__ == "__main__":
    with (HERE / "candidates.csv").open() as f:
        data = list(csv.reader(f))
    reconstructed = list(extract(Path(sys.argv[1])))
    assert len(reconstructed) == 6 and reconstructed == [v[:6] for v in data[1:7]]
    print("Verified six identifiers, dates and titles.")
