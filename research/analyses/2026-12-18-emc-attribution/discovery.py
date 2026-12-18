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


known = {}
for x in read("additions/discovery.csv"):
    known.setdefault(x["identifier"], x["record"] if x["action"] == "linked" else None)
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
    k = known[key] or key
    act = "linked" if known[key] else "new"
    known[key] = k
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


def clean(x):
    return " ".join(html.unescape(re.sub("<[^>]*>", " ", x)).split())


for f in ["pmleads", "pmrefs", "pmrev"]:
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
            "Cross-linked PMID retrieval " + f,
            name,
            year,
            " ".join(norm(a) for a in z.findall(".//Abstract/AbstractText")),
            pm,
            z.findtext('.//ArticleId[@IdType="pmc"]', ""),
            doi,
            lang=z.findtext(".//Language", "und"),
        )
for f in [
    "epRev",
    "epLR",
    "epStel",
    "epKim",
    "pm2",
    "rt3",
    "brodskymeta",
    "case17",
    "sft4",
    "ef3",
    "epRef1",
    "bkepi",
]:
    obj = json.loads((B / f).read_bytes())
    results = obj.get("resultList", {}).get("result", [])
    assert len(results) == obj["hitCount"]
    for x in results:
        pm = x.get("pmid", "") or (x["id"] if x["source"] == "MED" else "")
        pmc = x.get("pmcid", "")
        doi = x.get("doi", "")
        key = (
            "PMID:" + pm
            if pm
            else pmc
            if pmc
            else ("DOI:" + doi.lower() if doi else x["id"])
        )
        source = (
            f"https://pubmed.ncbi.nlm.nih.gov/{pm}/"
            if pm
            else f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/"
            if pmc
            else "https://europepmc.org/article/" + x["source"] + "/" + x["id"]
        )
        name = clean(x.get("title", ""))
        year = str(x.get("firstPublicationDate") or x.get("pubYear", ""))[:4]
        if not any(z["identifier"] == key for z in disc):
            pub.append(
                {
                    "source": source,
                    "file": f,
                    "sha256": hashlib.sha256((B / f).read_bytes()).hexdigest(),
                    "title": name,
                    "doi": doi,
                    "year": year,
                    "publication_types": x.get("pubTypeList", {}).get("pubType", []),
                }
            )
        add(
            "geis/" + f,
            "Europe PMC " + f,
            name,
            year,
            clean(x.get("abstractText", "")),
            pm,
            pmc,
            doi,
            key,
            source,
            x.get("language", "und"),
        )
for f in ["rt1", "rt2", "oaRT", "omori", "brOA", "cfPre", "fwdReview", "cit0", "cit2"]:
    obj = json.loads((B / f).read_bytes())
    assert obj["meta"]["count"] == len(obj["results"])
    for x in obj["results"]:
        d = (x.get("doi") or "").removeprefix("https://doi.org/")
        pid = (x["ids"].get("pmid") or "").split("/")[-1]
        key = "PMID:" + pid if pid else "DOI:" + d if d else x["id"].split("/")[-1]
        add(
            "geis/" + f,
            "OpenAlex " + f,
            x["title"],
            x["publication_date"][:4],
            inv(x),
            pid,
            "",
            d,
            key,
            x["id"],
            x.get("language") or "und",
        )
for f in ["sft3", "ncite", "nomogram"]:
    x = json.loads((B / f).read_bytes())["message"]
    add(
        "geis/" + f,
        "Crossref " + f,
        x["title"][0],
        str(x["published"]["date-parts"][0][0]),
        clean(x.get("abstract", "")),
        doi=x["DOI"],
        lang=x.get("language", "und"),
    )
meta = json.loads((B / "book").read_bytes())["metadata"]
assert "urn:asin:1881041603" in meta["external-identifier"]
add(
    "geis/book",
    "Murota ref 9 pp400–405",
    meta["title"],
    meta["date"],
    "",
    rec="ISBN:1881041603",
    source="https://archive.org/details/tumorsofsofttiss00rich",
)
meta = json.loads((B / "safety").read_bytes())["protocolSection"]
add(
    "geis/safety",
    "Linked trial",
    meta["identificationModule"]["officialTitle"],
    meta["statusModule"]["studyFirstPostDateStruct"]["date"][:4],
    meta["descriptionModule"]["briefSummary"],
    rec="CTG:" + meta["identificationModule"]["nctId"],
    source="https://clinicaltrials.gov/study/NCT02383212",
)
for i, x in enumerate(json.loads((B / "ci1989").read_bytes())["items"]):
    key = "CiNii:" + x["@id"].split("/")[-1] if not i else "DOI:10.11477/mf.1413205026"
    add(
        "geis/ci1989",
        "CiNii 1989",
        x["title"],
        x["prism:publicationDate"][:4],
        "",
        rec=key,
        source=x["@id"],
        lang="jpn",
    )

assert disc == read("additions/discovery.csv")
assert r == read("additions/records.csv")
assert pub == json.loads((D / "additions/pubmed.json").read_text())
assert [{k: str(v) for k, v in z.items()} for z in roster] == read("screen/roster.csv")
if len(sys.argv) > 2:
    with Path(sys.argv[2]).open("x") as f:
        for row in inp:
            print(json.dumps(row, ensure_ascii=False), file=f)
print("Public metadata and all ranked title and abstract hashes verified.")
