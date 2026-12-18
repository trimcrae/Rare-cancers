"""Rebuild the bounded discovery log and verify the ranked inputs from the captured versions."""

import csv
import hashlib
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

D = Path(__file__).resolve().parent
J = Path(sys.argv[1])
B = J / "geis/raw"


def inv(obj):
    return " ".join(
        w
        for n, w in sorted(
            (n, w)
            for w, arr in (obj.get("abstract_inverted_index") or {}).items()
            for n in arr
        )
    )


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (D / name).open() as f:
        return list(csv.DictReader(f))


known = {
    x["identifier"]: x["record"]
    for x in read("additions/discovery.csv")
    if x["action"] == "linked"
}
r = []
inp = []
disc = []
roster = []
pub = []


def add(
    file,
    route,
    title,
    year,
    abstract,
    pmid="",
    pmc="",
    doi="",
    rec="",
    source="",
    lang="eng",
):
    doi = doi.lower().removeprefix("https://doi.org/")
    key = rec or ("PMID:" + pmid if pmid else "DOI:" + doi)
    v = {
        "pmid": pmid,
        "pmcid": pmc,
        "doi": doi,
        "title": title,
        "year": year,
        "record": key,
        "source": source
        or (
            "https://pubmed.ncbi.nlm.nih.gov/" + pmid + "/"
            if pmid
            else "https://doi.org/" + doi
        ),
    }
    k = known.get(key, key)
    act = "linked" if key in known else "new"
    disc.append(
        {
            "file": file,
            "route": route,
            "record": k,
            "identifier": key,
            "source": v["source"],
            "action": act,
        }
    )
    if act != "new":
        return
    r.append(v)
    i = len(r)
    inp.append({"rank": i, "title": title, "abstract": abstract})
    roster.append(
        {
            "rank": i,
            "record": key,
            "stratum": "discovery",
            "language": lang,
            "abstract": "yes" if abstract else "no",
            "file": file,
            "title": title,
            "origin": file.split("/")[0],
            "digest": hashlib.sha256(
                f"{i}. {title}\n{abstract}\n".encode()
            ).hexdigest(),
        }
    )


for f in ["xmlnew", "ax"]:
    for z in ET.parse(B / f).findall("PubmedArticle"):
        pm = z.findtext(".//PMID")
        name = norm(z.find(".//ArticleTitle"))
        doi = z.findtext('.//ArticleId[@IdType="doi"]', "")
        year = (
            z.findtext(".//JournalIssue/PubDate/Year")
            or z.findtext(".//JournalIssue/PubDate/MedlineDate", "")[:4]
        )
        dt = z.find(".//ArticleDate/Year")
        if dt is not None:
            year = min(year, dt.text) if year else dt.text
        pub.append(
            {
                "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pm}/",
                "file": f,
                "sha256": hashlib.sha256((B / f).read_bytes()).hexdigest(),
                "title": name,
                "doi": doi,
                "year": year,
                "publication_types": [
                    norm(x) for x in z.findall(".//PublicationTypeList/PublicationType")
                ],
            }
        )
        add(
            "geis/" + f,
            "Europe PMC ImmunoSarc update"
            if f == "xmlnew"
            else "ASCO 11062 citing record"
            if pm == "30528807"
            else "Earlier correction and histology leads",
            name,
            year,
            " ".join(norm(a) for a in z.findall(".//Abstract/AbstractText")),
            pm,
            z.findtext('.//ArticleId[@IdType="pmc"]', ""),
            doi,
            lang=z.findtext(".//Language", "und"),
        )
for k, route in [
    ("lba", "OCP review ref 75"),
    ("ups", "German ASCO review ref 4"),
    ("PAZ17", "ASCO 2017"),
    ("11513", "ASCO 2025"),
    ("11561", "ASCO molecular meeting lead"),
    ("11515", "Master trial phase I"),
]:
    x = json.loads((B / k).read_bytes())["message"]
    add(
        "geis/" + k,
        route,
        x["title"][0],
        str(x["published"]["date-parts"][0][0]),
        html.unescape(" ".join(re.sub("<[^>]*>", " ", x.get("abstract", "")).split())),
        doi=x["DOI"],
    )
for f in ["pa_cite", "im_cite"]:
    for x in json.loads((B / f).read_bytes())["results"]:
        add(
            "geis/" + f,
            "OpenAlex cited-by",
            x["title"],
            str(x["publication_year"]),
            inv(x),
            doi=x["doi"],
        )
x = json.loads((J / "anatomy/raw/rg").read_bytes())["data"]["attributes"]
add(
    "anatomy/rg",
    "Jugular version candidate",
    x["titles"][0]["title"],
    str(x["publicationYear"]),
    "",
    doi=x["doi"],
)
n = json.loads((J / "chondral/raw/NCT04551430").read_bytes())["protocolSection"]
add(
    "chondral/NCT04551430",
    "OCP trial attribution",
    n["identificationModule"]["officialTitle"],
    n["statusModule"]["studyFirstPostDateStruct"]["date"][:4],
    n["descriptionModule"]["briefSummary"],
    rec="CTG:NCT04551430",
    source="https://clinicaltrials.gov/study/NCT04551430",
)
t = (B / "hraproto").read_text()
t = " ".join(
    html.unescape(
        re.sub(
            "<[^>]+>", " ", re.sub(r"<(script|style).*?</\1>", " ", t, flags=re.DOTALL)
        )
    ).split()
)
add(
    "geis/hraproto",
    "UK research register",
    t.split("Full title ")[1].split(" IRAS ID")[0],
    "",
    t.split("Research summary ")[1].split(" REC name")[0],
    rec="HRA:276789",
    source="https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/immunosarc-2-protocol-version-7/",
)
for f in ["reversepub", "extraIDs"]:
    for z in ET.parse(B / f).findall("PubmedArticle"):
        pm = z.findtext(".//PMID")
        name = norm(z.find(".//ArticleTitle"))
        doi = z.findtext('.//ArticleId[@IdType="doi"]', "")
        year = (
            z.findtext(".//JournalIssue/PubDate/Year")
            or z.findtext(".//JournalIssue/PubDate/MedlineDate", "")[:4]
        )
        dt = z.find(".//ArticleDate/Year")
        if dt is not None:
            year = min(year, dt.text) if year else dt.text
        pub.append(
            {
                "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pm}/",
                "file": f,
                "sha256": hashlib.sha256((B / f).read_bytes()).hexdigest(),
                "title": name,
                "doi": doi,
                "year": year,
                "publication_types": [
                    norm(x) for x in z.findall(".//PublicationTypeList/PublicationType")
                ],
            }
        )
        add(
            "geis/" + f,
            "inverted disease name"
            if f == "reversepub"
            else "pediatric series linkage",
            name,
            year,
            " ".join(norm(a) for a in z.findall(".//Abstract/AbstractText")),
            pm,
            z.findtext('.//ArticleId[@IdType="pmc"]', ""),
            doi,
            lang=z.findtext(".//Language", "und"),
        )
add(
    "geis/indext",
    "inverted disease name via pattern1",
    re.search('<meta name="og:title" content="([^"]+)"', (B / "indext").read_text())[1],
    "1996",
    "",
    pmc="PMC1865363",
    rec="PMC1865363",
    source="https://pmc.ncbi.nlm.nih.gov/articles/PMC1865363/",
)

assert disc == read("additions/discovery.csv")
assert r == read("additions/records.csv")
assert [{k: str(v) for k, v in z.items()} for z in roster] == read("screen/roster.csv")
if len(sys.argv) > 2:
    with Path(sys.argv[2]).open("x") as f:
        for row in inp:
            print(json.dumps(row, ensure_ascii=False), file=f)
print("Public metadata and all ranked title and abstract hashes verified.")
