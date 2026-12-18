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
B = J / "protocols/raw"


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


pubmed = []


def med(file, via):
    group, artifact = file.split("/")
    sha = hashlib.sha256((J / group / "raw" / artifact).read_bytes()).hexdigest()
    for z in ET.parse(J / file.split("/")[0] / "raw" / file.split("/")[1]).findall(
        "PubmedArticle"
    ):
        pm = z.findtext(".//PMID")
        if pm not in via and "*" not in via:
            continue
        name = norm(z.find(".//ArticleTitle"))
        year = (
            z.findtext(".//JournalIssue/PubDate/Year")
            or z.findtext(".//JournalIssue/PubDate/MedlineDate", "")[:4]
        )
        pubmed.append(
            {
                "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pm}/",
                "file": file,
                "sha256": sha,
                "title": name,
                "year": year,
                "doi": z.findtext('.//ArticleId[@IdType="doi"]', ""),
                "publication_types": [
                    norm(v) for v in z.findall(".//PublicationTypeList/PublicationType")
                ],
                "relations": [
                    [v.get("RefType"), v.findtext("PMID", "")]
                    for v in z.findall(".//CommentsCorrections")
                ],
            }
        )
        add(
            file,
            via.get(pm, via.get("*")),
            name,
            year,
            " ".join(norm(a) for a in z.findall(".//Abstract/AbstractText")),
            pm,
            z.findtext('.//ArticleId[@IdType="pmc"]', ""),
            z.findtext('.//ArticleId[@IdType="doi"]', ""),
            lang=z.findtext(".//Language", "und"),
        )


med(
    "protocols/trialpapers",
    {
        "*": "GEIS-32 or GEIS-52 trial references",
        "41325133": "NCT04438824 linkage",
        "42082272": "NCT04438824 linkage",
    },
)
med("protocols/comment", {"*": "GEIS-32 linked comment or correction"})
med(
    "protocols/further",
    {
        "34965948": "NCT03069378 later course search",
        "32005672": "Comment on 31971541",
        "22956238": "41074947 nodal comparison",
    },
)
med("criteria/gog", {"29413479": "SARC021 correction", "25713428": "GOG comparison"})
med("markers/refs", {"241481": "12598313 reference 3"})


def inv(obj):
    idx = obj.get("abstract_inverted_index") or {}
    return " ".join(w for n, w in sorted((n, w) for w, arr in idx.items() for n in arr))


for key, loc, via, oa in [
    ("pool", q, "42324568 S1 study citation", "")
    for q in ["11549", "TPS11590", "11518"]
] + [
    ("criteria", "gedcross", "28332083 ref 28", "gedoa"),
    ("criteria", "tscross", "28332083 ref 14", "tsoa"),
    ("criteria", "gedcrossdata", "GeDDiS registration", ""),
    ("protocols", "tntjco", "TNT registry title search", "tntlink"),
]:
    path = J / key / "raw"
    x = json.loads((path / loc).read_bytes())["message"]
    abstract = html.unescape(
        " ".join(re.sub("<[^>]*>", " ", x.get("abstract", "")).split())
    )
    if oa:
        alt = json.loads((path / oa).read_bytes())
        alt = alt["results"][0] if "results" in alt else alt
        assert alt["doi"].lower().endswith(x["DOI"].lower())
        abstract = inv(alt) or abstract
    kw = (
        {"rec": "ISRCTN07742377", "source": "https://www.isrctn.com/ISRCTN07742377"}
        if loc == "gedcrossdata"
        else {}
    )
    add(
        key + "/" + loc + ("+" + oa if oa else ""),
        via,
        x["title"][0],
        str(x["published"]["date-parts"][0][0]),
        abstract,
        doi=x["DOI"],
        **kw,
    )
z = json.loads((B / "NCT03886311").read_bytes())["protocolSection"]["referencesModule"][
    "references"
][1]
add(
    "protocols/NCT03886311",
    "References result citation. Keep separate from meeting abstract pending linkage.",
    z["citation"].split(". ", 1)[1].split(". J Sarcoma")[0] + ".",
    "2018",
    "",
    rec="JSR:2018:2:1009",
    source="https://clinicaltrials.gov/study/NCT03886311",
)

assert disc == read("additions/discovery.csv")
assert r == read("additions/records.csv")
assert [{k: str(v) for k, v in z.items()} for z in roster] == read("screen/roster.csv")
metadata = D / "additions/pubmed.json"
if "--write-metadata" in sys.argv:
    metadata.write_text(json.dumps(pubmed, ensure_ascii=False, indent=2) + "\n")
assert pubmed == json.loads(metadata.read_bytes())
if len(sys.argv) > 2 and sys.argv[2] != "--write-metadata":
    with Path(sys.argv[2]).open("x") as f:
        for row in inp:
            print(json.dumps(row, ensure_ascii=False), file=f)
print("Public metadata and all ranked title and abstract hashes verified.")
