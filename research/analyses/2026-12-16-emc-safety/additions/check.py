"""Reconcile report identifiers and linked notices without inferring independence."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[1]
sources = here / "sources.json"
meta = json.loads(sources.read_text())
create = "--create" in sys.argv


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def check(name, records):
    path = here / name
    if create:
        with path.open("w") as f:
            wr = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
            wr.writeheader()
            wr.writerows(records)
    assert read(path) == records, name


def parent(s):
    return root / ("2026-12-16-emc-" + s)


aliases = {}
for r in read(parent("systematic") / "inventory.csv"):
    for ref in (
        (r["doi"] + "|" + r["other_doi"] + "|pmid:" + r["pmid"] + "|" + r["pmcid"])
        .lower()
        .split("|")
    ):
        if ref and ref != "pmid:":
            aliases[ref] = r["record"]
for part in ["recurrence", "survival", "diagnosis"]:
    for r in read(parent(part) / "additions/records.csv"):
        aliases[r["key"].lower()] = r["record"]
keys = {r["report"].lower() for f in here.parent.glob("*/checks.csv") for r in read(f)}


def identifier(r):
    out = {}
    if r["doi"]:
        out.update(doi=r["doi"], url="https://doi.org/" + r["doi"])
    if r["pubmed_url"]:
        out.update(pubmed_url=r["pubmed_url"])
    return out


def row(k, doi, pmid, pmcid, lang, year, title, flags):
    key = doi or "pmid:" + pmid
    record = "PMID:" + pmid if pmid else aliases.get(key, "DOI:" + doi)
    prior = (
        aliases.get(key) or aliases.get("pmid:" + pmid) or aliases.get(pmcid.lower())
    )
    assert prior in (None, record), (key, prior, record)
    return {
        "key": key,
        "record": record,
        "pubmed_url": "https://pubmed.ncbi.nlm.nih.gov/" + pmid + "/" if pmid else "",
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "title": title,
        "language": lang,
        "year": year,
        "stratum": "prior" if prior else "candidate",
        "file": k,
        "linked": flags,
    }


def articles(raw, k):
    for e in ET.parse(raw / k).getroot():

        def field(name, elem=e):
            return elem.findtext(
                './PubmedData/ArticleIdList/ArticleId[@IdType="' + name + '"]', ""
            )

        pmid = e.findtext(".//PMID")
        title = " ".join("".join(e.find(".//Article/ArticleTitle").itertext()).split())
        flags = "|".join(
            v.get("RefType") + ":" + v.findtext("PMID", "")
            for v in e.findall(
                "./MedlineCitation/CommentsCorrectionsList/CommentsCorrections"
            )
        )
        yield row(
            k,
            field("doi").lower()
            or ("10.3928/01477447-20090301-20" if pmid == "19309044" else ""),
            pmid,
            field("pmc"),
            e.findtext(".//Language", ""),
            e.findtext(".//Year", ""),
            title,
            flags,
        )


def reconstruct(raw):
    for k, item in meta["items"].items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == item["sha256"]
    rows = (
        list(articles(raw, "meta1"))
        + list(articles(raw, "meta2"))
        + list(articles(raw, "meta3"))
    )
    for key, item in meta["items"].items():
        if not key.startswith("context-"):
            continue
        if key == "context-linked":
            linked = ET.parse(raw / key).getroot()
            assert [
                {
                    "pubmed_url": "https://pubmed.ncbi.nlm.nih.gov/"
                    + r.findtext(".//PMID")
                    + "/",
                    "doi": r.findtext('.//ArticleId[@IdType="doi"]'),
                }
                for r in linked
            ] == item["records"]
            acse = next(r for r in linked if r.findtext(".//PMID") == "37797643")
            assert (
                acse.findtext('.//CommentsCorrections[@RefType="ErratumFor"]/PMID')
                == "37429302"
            )
        elif key.startswith("context-f"):
            supp = json.loads((raw / key).read_text())
            assert (supp["doi"], supp["files"][0]["id"], supp["resource_doi"]) == (
                item["doi"],
                item["file_id"],
                item["resource_doi"],
            )
            assert item["resource_doi"].lower() == (
                "10.1158/1535-7163.mct-21-0089"
                if key.startswith("context-f225")
                else "10.1158/1078-0432.ccr-23-0876"
            )
        else:
            assert (
                json.loads((raw / key).read_text())["message"]["DOI"].lower()
                == item["doi"].lower()
            )
    cr = json.loads((raw / "special10").read_text())["message"]
    perineum = next(r for r in rows if r["pmid"] == "19309044")
    assert cr["DOI"].lower() == perineum["doi"]
    assert cr["title"][0].lower() == perineum["title"].lower().rstrip(".")
    cr = json.loads((raw / "special11").read_text())["message"]
    rows.append(
        row(
            "special11",
            cr["DOI"].lower(),
            "",
            "",
            "und",
            str(cr["published"]["date-parts"][0][0]),
            cr["title"][0],
            "",
        )
    )
    updates = []
    for i in ("1", "2", "3"):
        msg = json.loads((raw / ("notices" + i)).read_text())["message"]
        assert msg["total-results"] == len(msg["items"])
        updates.extend(
            (t["DOI"], target["DOI"], target["type"])
            for t in msg["items"]
            for target in t.get("update-to", [])
        )
    assert updates == [
        ("10.3390/molecules30112472", "10.3390/molecules29020331", "correction")
    ]
    return sorted(rows, key=lambda r: r["key"])


if __name__ == "__main__":
    args = [s for s in sys.argv[1:] if s != "--create"]
    if create:
        assert args
    rows = reconstruct(Path(args[0])) if args else read(here / "crosswalk.csv")
    assert {r["key"] for r in rows} == keys and len(keys) == len(rows) == len(
        {r["record"] for r in rows}
    ) == 63
    check("crosswalk.csv", rows)
    new = [r for r in rows if r["stratum"] == "candidate"]
    check("records.csv", new)
    ids = {r["record"]: identifier(r) for r in rows}
    if create:
        meta["identifiers"] = ids
        sources.write_text(json.dumps(meta, indent=2, sort_keys=True) + "\n")
    assert meta["identifiers"] == ids
    queried = {
        k.lower()
        for key, v in meta["items"].items()
        if key.startswith("notices")
        for k in v["url"].split("updates:")[1:]
    }
    assert {k.rstrip(",") for k in queried} == {k for k in keys if k.startswith("10.")}
    assert {r["pmid"]: r["linked"] for r in rows if "Erratum" in r["linked"]} == {
        "40509364": "ErratumFor:38257245",
        "38257245": "ErratumIn:40509364",
    }
    paired = {r["record"] for r in read(here.parent / "screen/roster.csv")}
    print(
        "Linked",
        len(keys),
        "report keys,",
        len(new),
        "additional records,",
        sum(r["record"] in paired for r in new),
        "already paired in this batch",
    )
