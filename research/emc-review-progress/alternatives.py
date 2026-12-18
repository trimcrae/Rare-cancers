"""Search independent public indexes for missing priority texts without querying S2.

Keep requests in separate caches, match metadata by identifier and emit leads
for review. Do not download unknown links or change audit/access decisions.
"""

import argparse
import json
import re
import time
import unicodedata
import urllib.parse as url
from collections import defaultdict
from pathlib import Path

from public_copies import (
    archive_request,
    location_key,
    new_links,
    previous_urls,
    query_batch,
)
from retrieve import HERE, SYSTEMATIC, Cache, normalize, read, save, todo

OPENAIRE = "https://api.openaire.eu/search/publications?"
CROSSREF = "https://api.crossref.org/works?"
HAL = "https://api.archives-ouvertes.fr/search/?"
LIMITS = {"OpenAIRE": 10, "HAL": 16, "Crossref": 14, "title": 1}


def queries(service, values):
    """Use small identifier batches, never an unfiltered publication search."""
    if not values or not all(values):
        raise ValueError("Empty query")
    if service == "title":
        return OPENAIRE + url.urlencode(
            {"title": values[0], "format": "json", "size": 8}
        )
    if service == "HAL":
        return HAL + url.urlencode(
            {
                "q": " OR ".join('doiId_s:"' + x + '"' for x in values),
                "rows": 60,
                "fl": "docid,uri_s,fileMain_s,doiId_s,title_s",
                "wt": "json",
            }
        )
    encoded = [url.quote(x, safe="/") for x in values]
    if service == "OpenAIRE":
        return OPENAIRE + "doi=" + ",".join(encoded) + "&format=json&size=50"
    if service == "Crossref":
        return (
            CROSSREF
            + "filter="
            + ",".join("doi:" + x for x in encoded)
            + "&select=DOI,link,license,relation,resource&rows=30"
        )
    raise ValueError(service)


def unpack(address):
    """Reuse individual identifiers even as records leave the queue."""
    params = url.parse_qs(url.urlsplit(address).query)
    if address.startswith(OPENAIRE):
        if "title" in params:
            return "title", params["title"]
        if "doi" in params:
            raw = url.urlsplit(address).query.split("doi=", 1)[1].split("&", 1)[0]
            return "OpenAIRE", [url.unquote(part) for part in raw.split(",")]
    if address.startswith(HAL):
        return "HAL", re.findall(r'doiId_s:"([^"]+)"', params["q"][0])
    if address.startswith(CROSSREF):
        raw = url.urlsplit(address).query.split("filter=", 1)[1].split("&", 1)[0]
        return "Crossref", [
            url.unquote(part.removeprefix("doi:")) for part in raw.split(",")
        ]
    return "", []


def title_key(title, year):
    """A hint for manual review only when neither PMID nor DOI is available."""
    title = unicodedata.normalize("NFKC", title).casefold()
    title = "".join(c for c in title if c.isalnum())
    if len(title) < 10 or not re.fullmatch("[0-9]{4}", year):
        return ""
    return f"title/{year}/{title}"


def request_index(cache, wanted, online):
    seen = defaultdict(set)
    for address in cache.refs:
        service, values = unpack(address)
        seen[service].update(values)
    paused = set()
    if online:
        for service, size in LIMITS.items():
            remaining = sorted(wanted[service].keys() - seen[service])
            for start in range(0, len(remaining), size):
                address = queries(service, remaining[start : start + size])
                host = url.urlsplit(address).hostname
                if host in paused:
                    break
                result = cache.get(address, True, api=True)
                if result["status"] in {"401", "403", "429"}:
                    paused.add(host)
                else:
                    time.sleep(0.5)


def many(value):
    return value if isinstance(value, list) else [value] if value else []


def extract(service, data):
    """Require the PMID if available. Title and year alone only yield unverified leads."""
    if service == "HAL":
        for doc in data["response"]["docs"]:
            yield [str(doc.get("doiId_s", "")).lower()], [doc.get("fileMain_s")]
    elif service == "Crossref":
        for doc in data["message"]["items"]:
            yield (
                [doc["DOI"].lower()],
                [
                    x["URL"]
                    for x in doc.get("link", [])
                    if "/pdf" in x["URL"] or x["URL"].endswith(".pdf")
                ],
            )
    else:
        for hit in many((data["response"].get("results") or {}).get("result")):
            obj = hit["metadata"]["oaf:entity"]["oaf:result"]
            ids = [
                str(x["$"]).lower()
                for x in many(obj.get("pid"))
                if x.get("@classid") in {"pmid", "doi"}
            ]
            if service == "title":
                year = str((obj.get("dateofacceptance") or {}).get("$", ""))[:4]
                for title in many(obj.get("title")):
                    label = title_key(str(title.get("$", "")), year)
                    if label:
                        ids.append(label)
            copies = []
            for instance in many((obj.get("children") or {}).get("instance")):
                if (instance.get("accessright") or {}).get("@classid") == "OPEN":
                    copies.extend(x.get("$") for x in many(instance.get("url")))
            yield ids, copies


def existing_free_links(cache, works, pmids):
    """Reuse location data already collected by retrieve.py."""
    for address, receipt in cache.refs.items():
        if not receipt.get("api") or not receipt.get("object"):
            continue
        if address.startswith("https://api.openalex.org/works?"):
            for doc in json.loads(cache.verify(receipt))["results"]:
                for key in works.get(doc["id"].split("/")[-1], []):
                    if doc.get("open_access", {}).get("is_oa"):
                        for loc in doc["locations"]:
                            if loc.get("is_oa"):
                                yield key, "OpenAlex", loc.get("pdf_url"), address
        elif address.startswith(
            "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
        ):
            for doc in json.loads(cache.verify(receipt))["resultList"]["result"]:
                key = pmids.get(doc["id"])
                if not key or doc["source"] != "MED":
                    continue
                for item in doc.get("fullTextUrlList", {}).get("fullTextUrl", []):
                    if item.get("availabilityCode") not in {"F", "OA"}:
                        continue
                    source = normalize(item.get("url", ""))
                    yield key, "Europe PMC", source, address
                    match = re.fullmatch(
                        r"https://cancerres[.]aacrjournals[.]org/cgi/content/abstract/([0-9]+/[0-9]+/[0-9]+)",
                        source,
                    )
                    if match:
                        for prefix in ("content/canres/", "content/"):
                            yield (
                                key,
                                "Cancer Research archive",
                                "https://cancerres.aacrjournals.org/"
                                + prefix
                                + match[1]
                                + ".full.pdf",
                                address,
                            )


def run(pool, online):
    main = Cache(pool)
    archive = Cache(pool / "alt-archives")
    metadata = Cache(pool / "alternatives")
    prior = set(previous_urls())
    prior.update(
        location_key(x)
        for cache in [main, Cache(pool / "public-index")]
        for x in cache.refs
    )
    records = todo(read(HERE / "progress.csv", "text_on_hand"))
    inv = {r["record"]: r for r in read(SYSTEMATIC / "inventory.csv")}
    wanted = {s: defaultdict(dict) for s in LIMITS}
    works = defaultdict(list)
    pmids = {}
    for key, r in records.items():
        if r["text_on_hand"] == "Yes":
            continue
        src = inv.get(key, {})
        works[src.get("openalex", "").split("/")[-1]].append(key)
        doi = src.get("doi") or key.removeprefix("DOI:")
        pmid = src.get("pmid") or key.removeprefix("PMID:")
        if pmid.isdecimal():
            pmids[pmid] = key
        if doi.startswith("10."):
            for name in ("HAL", "OpenAIRE", "Crossref"):
                wanted[name][doi.lower()][key] = doi.lower()
        else:
            title = r["title"].split(" | 文献情報")[0].strip(".[] ")
            identifier = pmid if pmid.isdecimal() else title_key(title, r["year"])
            if title and identifier:
                wanted["title"][title][key] = identifier

    request_index(metadata, wanted, online)
    sources = list(existing_free_links(main, works, pmids))
    public = {k for k, _, link, _ in sources if link}
    coverage = []
    requested = defaultdict(set)
    for address, receipt in metadata.refs.items():
        service, values = unpack(address)
        if not service:
            continue
        requested[service].update(values)
        status = receipt["status"]
        matches = defaultdict(list)
        raw = metadata.verify(receipt)
        if raw:
            try:
                for ids, links in extract(service, json.loads(raw)):
                    for i in ids:
                        matches[i].extend(links)
            except (KeyError, TypeError, AttributeError, ValueError):
                status = "check response"
                matches.clear()
        for value in values:
            for key, identifier in wanted[service].get(value, {}).items():
                basis = (
                    "title and year lead"
                    if identifier.startswith("title/")
                    else service
                )
                coverage.append(
                    {
                        "record": key,
                        "service": basis,
                        "status": status,
                        "matched": identifier in matches,
                        "query": address,
                    }
                )
                if service != "Crossref" or key in public:
                    sources.extend(
                        (key, basis, s, address) for s in matches.get(identifier, [])
                    )

    # A paused host or offline run must not look like a negative result.
    for service, group in wanted.items():
        for value in sorted(group.keys() - requested[service]):
            for key in group[value]:
                coverage.append(
                    {
                        "record": key,
                        "service": service,
                        "status": "deferred",
                        "matched": False,
                        "query": "",
                    }
                )
    rows = []
    requests = []
    seen = set()
    for key, service, source, via in sources:
        if not source or not isinstance(source, str):
            continue
        source = normalize(source)
        host = url.urlsplit(source).hostname
        if (
            not source.startswith("https://")
            or host
            in {
                "doi.org",
                "dx.doi.org",
                "api.elsevier.com",
                "pmc.ncbi.nlm.nih.gov",
                "europepmc.org",
                "pubmed.ncbi.nlm.nih.gov",
                "www.ncbi.nlm.nih.gov",
            }
            or (key, source) in seen
            or "/journal/10." in source
        ):
            continue
        seen.add((key, source))
        rows.append({"record": key, "url": source, "via": via, "route": service})
        if (
            source.endswith(("/document", ".pdf", "/pdf"))
            or "/pdf/" in source
            or "/pdfdirect/" in source
        ):
            requests.append((key, "archive", archive_request(source)))
    for key, _, address, status, route, link in query_batch(
        archive, requests, prior, online
    ):
        coverage.append(
            {
                "record": key,
                "service": "archive",
                "status": status,
                "matched": bool(link),
                "query": address,
            }
        )
        if link:
            rows.append({"record": key, "url": link, "via": address, "route": route})
    save(
        pool / "alternative_checks.csv",
        coverage,
        ["record", "service", "status", "matched", "query"],
    )
    fresh = list(new_links(rows, prior))
    save(pool / "alternative_links.csv", fresh, ["record", "url", "via", "route"])
    print(
        len({r["record"] for r in coverage}),
        "records with alternate requests,",
        len(fresh),
        "unverified new links. No access decisions made.",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--online", action="store_true")
    args = parser.parse_args()
    run(args.cache, args.online)
