"""Bring earlier study leads forward once. Rebuild with the full repository checkout."""

import csv
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
research = here.parents[1]
census = research / "literature/emc-census-2026-09-12"
analyses = research / "analyses"


def extract():
    rows = []

    def add(route, key, pmid="", pmcid="", doi="", year="", title=""):
        rows.append(
            {
                "route": route,
                "key": key,
                "pmid": pmid or "",
                "pmcid": pmcid or "",
                "doi": (doi or "").lower(),
                "year": str(year or ""),
                "title": " ".join((title or "").split()),
            }
        )

    pages = json.loads((census / "manifest.json").read_bytes())["queries"]["expanded"][
        "pages"
    ]
    for info in pages + [{"file": "spelling-variants.json.gz"}]:
        raw = gzip.decompress(
            (census / "sources" / Path(info["file"]).name).read_bytes()
        )
        if "sha256" in info:
            assert hashlib.sha256(raw).hexdigest() == info["sha256"]
        for r in json.loads(raw)["resultList"]["result"]:
            add(
                "Sept-alias" if "sha256" in info else "Sept-spelling",
                r["source"] + ":" + r["id"],
                r.get("pmid"),
                r.get("pmcid"),
                r.get("doi"),
                r.get("pubYear"),
                r.get("title"),
            )
    for r in json.loads((census / "crossref-title.json").read_bytes()):
        add(
            "Sept-title",
            r["DOI"],
            doi=r["DOI"],
            year=r.get("published", {}).get("date-parts", [[""]])[0][0],
            title=r.get("title", [""])[0],
        )
    for r in json.loads((census / "manual-records.json").read_bytes())["records"]:
        add(
            "Sept-additions",
            r["id"],
            r["pmid"],
            r["pmcid"],
            r["doi"],
            r["year"],
            r["title"],
        )
    for r in csv.DictReader(
        (analyses / "2026-12-13-emc-trials/survey/frame.csv").open()
    ):
        add("Dec-frame", r["pmcid"], r["pmid"], r["pmcid"], title=r["title"])
    for r in csv.DictReader(
        (analyses / "2026-12-13-emc-validation/outcomes.csv").open()
    ):
        url = r["source"]
        pmid = re.search("pubmed.ncbi.nlm.nih.gov/([0-9]+)", url)
        pmc = re.search("PMC[0-9]+", url)
        doi = re.search("doi.org/(10..*)", url)
        nct = re.search("NCT[0-9]+", url)
        add(
            "Dec-validation",
            r["id"],
            pmid[1] if pmid else "",
            pmc[0] if pmc else "",
            doi[1] if doi else "",
            title=r["trial"],
        )
        if nct:
            rows[-1]["key"] = "CTG:" + nct[0] + ":results"
    assert len(rows) == 1471 + 318 + 300 + 19 + 945 + 34
    return rows


if __name__ == "__main__":
    dest = here / "historical.csv"
    if "--create" in sys.argv:
        rows = extract()
        with dest.open("w") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    if (census / "manifest.json").exists():
        assert extract() == list(csv.DictReader(dest.open()))
