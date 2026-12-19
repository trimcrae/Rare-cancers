"""Find public manuscript routes for existing priority records. No dispositions."""

import argparse
import json
import re
import time
import urllib.parse as url
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from retrieve import HERE, SYSTEMATIC, Cache, normalize, read, save, todo


def location_key(address):
    """Collapse alternate encodings for DOI lookups, not arbitrary file paths."""
    address = normalize(address)
    parsed = url.urlsplit(address)
    path = url.unquote(parsed.path)
    host = parsed.hostname
    if (
        host
        in {
            "api.openalex.org",
            "api.crossref.org",
            "doi.org",
            "api.biorxiv.org",
            "api.semanticscholar.org",
        }
        and "10." in path
    ):
        path = path.lower().rstrip("/")
        query = url.parse_qsl(parsed.query, keep_blank_values=True)
        if host == "api.semanticscholar.org":
            query = [
                (k, ",".join(sorted(v.split(","))) if k == "fields" else v)
                for k, v in query
            ]
        return url.urlunsplit(
            (parsed.scheme, parsed.netloc, path, url.urlencode(sorted(query)), "")
        )
    return address


def previous_urls():
    """Collect URL receipts only. A missing file is not a negative search."""

    def walk(data):
        if isinstance(data, dict):
            if isinstance(data.get("url"), str):
                yield location_key(data["url"])
            for value in data.values():
                yield from walk(value)
        elif isinstance(data, list):
            for value in data:
                yield from walk(value)

    for name in ("sources.json", "requests.json"):
        for p in (HERE.parent / "analyses").glob("20??-??-??-emc-*/**/" + name):
            yield from walk(json.loads(p.read_text()))


def requests_for(record, year, doi, pmid):
    """Look up known identifiers only, preserving the separate preprint version."""
    if doi:
        doi = url.quote(doi.lower(), safe="/")
        for server, start in [("biorxiv", 2013), ("medrxiv", 2019)]:
            if not year.isdecimal() or int(year) >= start:
                yield (
                    record,
                    server,
                    "https://api.biorxiv.org/pubs/" + server + "/" + doi,
                )
    paper = "DOI:" + doi if doi else "PMID:" + pmid if pmid else ""
    if paper:
        yield (
            record,
            "S2",
            "https://api.semanticscholar.org/graph/v1/paper/"
            + paper
            + "?fields=title,externalIds,openAccessPdf",
        )


def archive_request(address):
    return "https://archive.org/wayback/available?url=" + url.quote(address, safe=":/")


def leads(service, data):
    if service == "S2":
        pdf = (data.get("openAccessPdf") or {}).get("url")
        if pdf and pdf.startswith("https://"):
            yield "S2 public copy", pdf
        preprint = (data.get("externalIds") or {}).get("ArXiv")
        if preprint and re.fullmatch(r"[a-zA-Z0-9./-]+", preprint):
            yield "arXiv version lead", "https://arxiv.org/abs/" + preprint
    elif service == "archive":
        page = (data.get("archived_snapshots") or {}).get("closest") or {}
        path = normalize(page.get("url", ""))
        if (
            page.get("available")
            and str(page.get("status")) == "200"
            and re.match(r"^https://web[.]archive[.]org/web/[0-9]{14}/https://", path)
        ):
            yield (
                "archive version lead",
                re.sub(r"(/web/[0-9]{14})/", r"\1id_/", path, count=1),
            )
    else:
        for item in data.get("collection", []):
            preprint = item.get("preprint_doi", "")
            if preprint.startswith("10.1101/"):
                yield service + " version lead", "https://doi.org/" + preprint.lower()


def query_batch(cache, batch, previous, online):
    result = []
    paused = False
    aliases = {location_key(address): address for address in cache.refs}
    for record, service, address in batch:
        address = aliases.get(location_key(address), address)
        if address in cache.refs:
            receipt = cache.refs[address]
        elif location_key(address) in previous:
            result.append((record, service, address, "prior receipt", "", ""))
            continue
        elif not online or paused:
            result.append((record, service, address, "deferred", "", ""))
            continue
        else:
            receipt = cache.get(address, True, api=True)
            aliases[location_key(address)] = address
            paused = receipt["status"] in {"429", "403"}
            time.sleep(0.7)
        content = cache.verify(receipt)
        status = receipt["status"]
        matches = []
        if content:
            try:
                data = json.loads(content)
                if (
                    not isinstance(data, dict)
                    or {"S2": "paperId", "archive": "archived_snapshots"}.get(
                        service, "collection"
                    )
                    not in data
                ):
                    status = "check response"
                else:
                    matches = list(leads(service, data))
            except (ValueError, TypeError, AttributeError):
                status = "check response"
        for label, link in matches or [("", "")]:
            result.append((record, service, address, status, label, link))
    return result


def archive_batch(cache, results):
    """Only seek archive metadata for explicitly open-licensed links."""
    for record, service, address, _, label, link in results:
        if (
            service != "S2"
            or label != "S2 public copy"
            or url.urlsplit(link).hostname in {"doi.org", "dx.doi.org"}
        ):
            continue
        data = json.loads(cache.verify(cache.refs[address]))
        license_id = (data["openAccessPdf"].get("license") or "").upper()
        if license_id.startswith(("CCBY", "CC0")):
            yield record, "archive", archive_request(link)


def new_links(rows, previous):
    """Test public proposals before requests. Preserve record-to-version associations."""
    seen = set()
    for row in rows:
        key = location_key(row["url"])
        pair = (row["record"], key)
        if not key.startswith("https://") or key in previous or pair in seen:
            continue
        seen.add(pair)
        yield row


def run(pool, online):
    cache = Cache(pool / "public-index")
    records = todo(read(HERE / "progress.csv", "text_on_hand"))
    inv = {r["record"]: r for r in read(SYSTEMATIC / "inventory.csv")}
    previous = set(previous_urls())
    previous.update(location_key(x) for x in Cache(pool).refs)
    groups = defaultdict(list)
    pending = []
    for k, r in sorted(records.items()):
        if r["text_on_hand"] == "Yes":
            continue
        m = inv.get(k, {})
        doi = m.get("doi") or k.removeprefix("DOI:")
        pmid = m.get("pmid") or k.removeprefix("PMID:")
        batch = list(
            requests_for(
                k,
                r["year"],
                doi if doi.startswith("10.") else "",
                pmid if pmid.isdecimal() else "",
            )
        )
        for task in batch:
            groups[url.urlsplit(task[2]).hostname].append(task)
        if not batch:
            pending.append((k, "", "", "title or local identifier needed", "", ""))
    # One serial queue per service. No concurrent writes to the article cache.
    with ThreadPoolExecutor(2) as pool_threads:
        for group in pool_threads.map(
            lambda tasks: query_batch(cache, tasks, previous, online), groups.values()
        ):
            pending.extend(group)
    pending.extend(
        query_batch(cache, list(archive_batch(cache, pending)), previous, online)
    )
    fields = ["record", "service", "query", "status", "route", "url"]
    rows = [dict(zip(fields, p, strict=True)) for p in pending]
    save(pool / "public_routes.csv", rows, fields)
    # Never send a preprint to the journal version as proof of access.
    previous.update(location_key(x) for x in cache.refs)
    proposals = pool / "proposals.csv"
    if proposals.exists():
        for p in read(proposals, "record", "url", "via"):
            key = p["record"]
            if key in records and records[key]["text_on_hand"] != "Yes":
                rows.append(
                    {
                        "record": key,
                        "service": "proposed",
                        "query": p["via"],
                        "status": "unverified",
                        "route": "manual lead",
                        "url": p["url"],
                    }
                )
    new = list(new_links(rows, previous))
    save(pool / "new_links.csv", new, fields)
    print(
        len({r["record"] for r in rows}),
        "unconfirmed records,",
        len(new),
        "new URL leads for review",
        dict(Counter(r["status"] for r in rows)),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--online", action="store_true")
    args = parser.parse_args()
    run(args.cache, args.online)
