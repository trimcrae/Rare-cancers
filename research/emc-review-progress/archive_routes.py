"""Check Wayback metadata for public records missed by the normal retrieval pass.

Run after retrieve.py and alternatives.py. Only the archive availability API
is contacted. Check identity, public access and completeness before use.
"""

import argparse
import json
import re
import time
import urllib.parse as url
from collections import Counter, defaultdict
from pathlib import Path

from alternatives import CROSSREF, OPENAIRE, extract
from public_copies import archive_request, location_key, previous_urls
from retrieve import HERE, PRIORITY, Cache, normalize, read, save

AVAILABILITY = "https://archive.org/wayback/available?"
CAPTURE = re.compile(
    r"https?://web[.]archive[.]org/web/(\d{14})(?:id_)?/(https?://[^?#\s]+)"
)
# Stable public file and item shapes observed in the priority metadata. No
# signed queries, arbitrary hostname substitutions or generic DOI probing.
PUBLIC = re.compile(
    r"https://(?:"
    r"teikyo-u[.]repo[.]nii[.]ac[.]jp/records/\d+|"
    r"academic[.]oup[.]com/(?:carcin|ajcp)/article-pdf/[\w./-]+[.]pdf|"
    r"cebp[.]aacrjournals[.]org/content/cebp/\d+/\d+/\d+[.]full[.]pdf|"
    r"onlinelibrary[.]wiley[.]com/doi/pdfdirect/10[.]1002/[\w%().;-]+AID-CNCR[\w%().;-]+)"
)
PUBLISHER = re.compile(
    r"https://(?:"
    r"www[.]cjcrcn[.]org/pdf/[\w.-]+[.]pdf|"
    r"meridian[.]allenpress[.]com/aplm/article-pdf/[\w./()-]+[.]pdf|"
    r"aplm[.]kglmeridian[.]com/downloadpdf/journals/arpa/[\w./-]+[.]xml|"
    r"otp-journal[.]com[.]ua/article/download/\d+/\d+)"
)


def legacy(source):
    """Use the issue tuple or Cancer DOI printed in an OPEN file location."""
    if "/content/cebp/" in source:
        yield source.replace("/content/cebp/", "/content/")
    match = re.fullmatch(
        r"https://academic[.]oup[.]com/(carcin|ajcp)/article-pdf/(\d+/\d+/\d+)/\d+/[^/]+[.]pdf",
        source,
    )
    if match:
        yield f"https://{match[1]}.oxfordjournals.org/content/{match[2]}.full.pdf"
    if "/doi/pdfdirect/" in source and "AID-CNCR" in source:
        yield source.replace("https://", "https://acsjournals.").replace(
            "/pdfdirect/", "/pdf/"
        )


def candidates(pool):
    queue = {
        r["record"]
        for r in read(
            pool.path / "queue.csv", "record", "tier", "prior", "text_on_hand"
        )
        if r["tier"] in PRIORITY
        and r["prior"] in {"Pending", "Partial", "Inaccessible"}
        and r["text_on_hand"] == "Unconfirmed"
    }
    wanted = defaultdict(set)
    for r in read(pool.path / "routes.csv", "record", "url"):
        record = r["record"]
        if record in queue and r["url"].startswith("https://doi.org/10."):
            doi = url.unquote(url.urlsplit(r["url"]).path[1:]).lower()
            key = record.removeprefix("DOI:").lower()
            if not key.startswith("10.") or key == doi:
                wanted[doi].add(record)

    cache = Cache(pool.path / "alternatives")
    opened = defaultdict(dict)
    papers = []
    for address, receipt in cache.refs.items():
        if not address.startswith((OPENAIRE, CROSSREF)) or not receipt.get("object"):
            continue
        data = json.loads(cache.verify(receipt))
        sha = receipt["object"]
        if address.startswith(CROSSREF):
            papers.extend((doc, sha) for doc in data["message"]["items"])
            continue
        for ids, links in extract("OpenAIRE", data):
            for doi in wanted.keys() & set(ids):
                for record in wanted[doi]:
                    pmids = {x for x in ids if x.isdecimal()}
                    if pmids and record.startswith("PMID:") and {record[5:]} != pmids:
                        continue
                    for link in links:
                        if link:
                            opened[record, doi][normalize(link)] = sha

    # A previously preserved HTML response to an open PDF URL justifies
    # one earlier date, as in the 2019 IJMBS recovery. Never run date sweeps.
    years = {r["record"]: r["year"] for r in read(HERE / "progress.csv")}
    html = {
        file_key(m[2]): m[1][:8]
        for address, receipt in pool.refs.items()
        if receipt.get("format") == "HTML" and (m := CAPTURE.fullmatch(address))
    }
    for (record, doi), links in opened.items():
        for source, sha in links.items():
            if not PUBLIC.fullmatch(source):
                continue
            yield record, "OpenAIRE OPEN", source, sha, "", ""
            for target in legacy(source):
                yield record, "legacy issue", target, sha, "", ""
            year = years.get(record, "")
            if source.endswith(".pdf") and re.fullmatch(r"[0-9]{4}", year):
                date = year + "1231"
                if html.get(file_key(source), "") > date:
                    yield record, "earlier open PDF", source, sha, "", date

    for doc, sha in papers:
        doi = doc["DOI"].lower()
        for record in wanted.get(doi, ()):
            links = opened.get((record, doi), {})
            for item in doc.get("link", []):
                if item.get("content-version") != "vor":
                    continue
                source = normalize(item["URL"])
                # Crossref's TDM/syndication label alone grants no access.
                # Require the publisher DOI marked OPEN or an alternative file
                # number for the very same OPEN issue and article filename.
                for opened_url, proof in links.items():
                    if (
                        PUBLISHER.fullmatch(source)
                        and location_key(opened_url) == "https://doi.org/" + doi
                    ) or (
                        PUBLIC.fullmatch(source)
                        and "/article-pdf/" in source
                        and re.sub(r"/\d+/([^/]+[.]pdf)$", r"/\1", source)
                        == re.sub(r"/\d+/([^/]+[.]pdf)$", r"/\1", opened_url)
                    ):
                        yield record, "OpenAIRE and Crossref", source, proof, sha, ""


def file_key(source):
    """Normalize hosts and encoded DOI paths without folding filenames."""
    parts = url.urlsplit(source)
    path = url.unquote(parts.path)
    if "/10." in path:
        prefix, doi = path.split("/10.", 1)
        path = prefix + "/10." + doi.lower()
    return parts.netloc.lower().removeprefix("www."), path, parts.query


def request_key(address):
    fields = url.parse_qs(url.urlsplit(address).query)
    target = fields.get("url", [""])[0]
    if "://" not in target:
        target = "https://" + target
    return file_key(target), fields.get("timestamp", [""])[0]


def snapshot(content, source):
    """Never accept mismatched replay targets or a non-public capture."""
    try:
        page = json.loads(content)["archived_snapshots"].get("closest")
        if not page:
            return "no capture", ""
        if page.get("available") is not True or str(page.get("status")) != "200":
            return "unavailable", ""
        m = CAPTURE.fullmatch(page["url"])
        if m and m[2].startswith("https://") and file_key(m[2]) == file_key(source):
            return "capture", f"https://web.archive.org/web/{m[1]}id_/{m[2]}"
    except (TypeError, AttributeError, KeyError, ValueError):
        pass
    return "check response", ""


def run(pool, online):
    archive = Cache(pool.path / "alt-archives")
    previous = (
        set(previous_urls())
        | pool.refs.keys()
        | Cache(pool.path / "public-index").refs.keys()
    )
    for name in ("curated.csv", "alternative_links.csv", "new_links.csv"):
        if (pool.path / name).exists():
            previous.update(r["url"] for r in read(pool.path / name))
    prior = {request_key(a) for a in previous if a.startswith(AVAILABILITY)}
    known = {(m[1], file_key(m[2])) for a in previous if (m := CAPTURE.fullmatch(a))}
    saved = {request_key(a): a for a in archive.refs if a.startswith(AVAILABILITY)}
    seen, emitted = set(), set()
    checks, links = [], []
    paused = False
    for record, route, source, proof, crossref, date in sorted(candidates(pool)):
        query = archive_request(source) + ("&timestamp=" + date if date else "")
        key = request_key(query)
        if (record, key) in seen:
            continue
        seen.add((record, key))
        query = saved.get(key, query)
        result = archive.refs.get(query)
        status = "prior receipt" if key in prior else "deferred"
        if not result and online and key not in prior and not paused:
            result = archive.get(query, True, api=True)
            saved[key] = query
            paused = result["status"] in {"401", "403", "429", "503", "storage limit"}
            time.sleep(1)
        link = ""
        if result:
            status = result["status"]
            if status == "200":
                status, link = snapshot(archive.verify(result), source)
        if link:
            m = CAPTURE.fullmatch(link)
            capture = m[1], file_key(m[2])
            if capture in known or (record, capture) in emitted:
                status, link = "known capture", ""
            emitted.add((record, capture))
        row = {
            "record": record,
            "route": route,
            "source": source,
            "via": query,
            "openaire": proof,
            "crossref": crossref,
            "status": status,
            "checked": (result or {}).get("checked", ""),
            "object": (result or {}).get("object", ""),
        }
        checks.append(row)
        if link:
            links.append(dict(row, url=link))
    fields = ["record", "route", "source", "via", "openaire", "crossref", "status"]
    save(pool.path / "archive_checks.csv", checks, [*fields, "checked", "object"])
    save(pool.path / "archive_links.csv", links, ["record", "url", *fields[1:]])
    print(
        len({r["record"] for r in checks}),
        "records,",
        len(links),
        "unverified Wayback leads.",
        dict(Counter(r["status"] for r in checks)),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--online", action="store_true")
    args = parser.parse_args()
    run(Cache(args.cache), args.online)
