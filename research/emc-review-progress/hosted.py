"""OpenAlex-hosted reports. Only stage files, never decide what they establish."""

import datetime as dt
import json
import re
import shutil
import time
import urllib.error
import urllib.parse as url
import urllib.request as web
from collections import defaultdict

from retrieve import HERE, LIMIT, SYSTEMATIC, Cache, kind, read

WORKS = "https://api.openalex.org/works?"
LIMITS = "https://api.openalex.org/rate-limit"
FILE = "https://content.openalex.org/works/"
WORK = re.compile(r"W[0-9]+")
PDF = re.compile(re.escape(FILE) + r"W[0-9]+\.pdf")
FIELDS = "id,ids,doi,title,has_content,content_urls,locations"
STOPS = {"401", "402", "403", "429"}


def identifiers(record, meta):
    """Strong work ID first, then alternate exact keys. Never match on title."""
    work = (meta.get("openalex") or record).removeprefix("https://openalex.org/")
    if WORK.fullmatch(work):
        yield "openalex", work
    doi = (meta.get("doi") or record.removeprefix("DOI:")).lower()
    doi = doi.removeprefix("https://doi.org/")
    if re.fullmatch(r"10\.[0-9]+/[^|\s]+", doi):
        yield "doi", doi
    pmid = (meta.get("pmid") or record.removeprefix("PMID:")).rstrip("/")
    pmid = pmid.removeprefix("https://pubmed.ncbi.nlm.nih.gov/")
    pmid = pmid.removeprefix("https://www.ncbi.nlm.nih.gov/pubmed/")
    if pmid.isdecimal():
        yield "pmid", pmid


def inventory():
    data = {r["record"]: r for r in read(SYSTEMATIC / "inventory.csv")}
    for r in read(HERE / "candidates.csv"):
        data.setdefault(r["record"], r)
    for r in read(HERE / "citation_counts.csv"):
        if r["work"]:
            data.setdefault(r["record"], {})["openalex"] = r["work"]
    for r in read(HERE / "openalex_held.csv"):
        m = data.setdefault(r["record"], {})
        if r["reject_doi"]:
            m["reject_doi"] = r["reject_doi"]
            if m.get("doi", "").lower() == r["reject_doi"]:
                del m["doi"]
        else:
            m["openalex"] = r["work"]
    return data


def query(field, keys):
    return WORKS + url.urlencode(
        {"filter": field + ":" + "|".join(keys), "per_page": 100, "select": FIELDS}
    )


def unpack(address):
    if not address.startswith(WORKS):
        return []
    p = url.parse_qs(url.urlsplit(address).query)
    if "content_urls" not in p.get("select", [""])[0].split(","):
        return []
    field, _, values = p.get("filter", [""])[0].partition(":")
    if field not in ("openalex", "doi", "pmid"):
        return []
    return [(field, value) for value in values.split("|") if value]


def load_batch(cache, address, index):
    """Index attempts by identifier, so a shorter queue doesn't repeat the calls."""
    keys = unpack(address)
    if not keys:
        return
    r = cache.refs[address]
    data = cache.verify(r)
    status = r["status"]
    if not data and r.get("prior_object"):
        data = cache.verify({"object": r["prior_object"]})
    results = defaultdict(list)
    if data:
        try:
            payload = json.loads(data)
            docs = payload["results"]
            if not isinstance(docs, list):
                raise TypeError()
            status = "prior listing only" if r.get("prior_object") else "no match"
            if payload.get("meta", {}).get("count", 0) > len(docs):
                status = "incomplete page"
            for item in docs:
                work = item["id"].split("/")[-1]
                if (
                    not WORK.fullmatch(work)
                    or item["id"] != "https://openalex.org/" + work
                    or "content_urls" not in item
                ):
                    raise ValueError()
                for key in identifiers(work, item.get("ids") or {}):
                    if key in keys:
                        results[key].append(item)
        except (ValueError, AttributeError, TypeError, KeyError):
            status = "check response"
            results.clear()
    for key in keys:
        checked = r.get("checked", "")
        if key in index and checked < index[key][0]:
            continue
        if not results[key] and key in index and index[key][2]:
            # A failed later check cannot erase an earlier positive candidate.
            index[key] = (checked, "prior listing only", index[key][2], address)
        else:
            index[key] = (checked, status, results[key], address)


def lookup(pool, wanted, online, refresh=()):
    """Use prior batches, including the original pilot, without copying any secrets."""
    index = {}
    prior = pool.path.parent / "emc-bulk-check-1218/api"
    meta = Cache(pool.path / "hosted-index")
    caches = ([Cache(prior)] if (prior / "receipts.jsonl").exists() else []) + [meta]
    for cache in caches:
        for address in cache.refs:
            load_batch(cache, address, index)

    found = defaultdict(list)
    checks = defaultdict(list)
    paused = False
    for field in ("openalex", "doi", "pmid"):
        targets = defaultdict(list)
        for target, keys in wanted.items():
            if any(pdf_url(d) for d in found[target]):
                continue
            for key in keys:
                if key[0] == field:
                    targets[key].append(target)
        missing = sorted(
            key[1]
            for key, names in targets.items()
            if key not in index or any(name in refresh for name in names)
        )
        if online:
            for start in range(0, len(missing), 30):
                if paused:
                    break
                batch = missing[start : start + 30]
                address = query(field, batch)
                # A deliberate recheck preserves both objects and receipt lines.
                r = meta.get(address, True, api=True, refresh=True)
                paused = r["status"] in STOPS or "checked" not in r
                if r.get("checked"):
                    load_batch(meta, address, index)
        for key, names in targets.items():
            _, status, docs, address = index.get(key, ("", "deferred", [], ""))
            for target in names:
                checks[target].append((key, status, address))
                for doc in docs:
                    existing = {r["id"]: r for r in found[target]}
                    if doc["id"] not in existing:
                        found[target].append(doc)
                    elif pdf_url(doc) and not pdf_url(existing[doc["id"]]):
                        existing[doc["id"]].update(doc)
    return found, checks, paused


def pdf_url(doc):
    """Only accept the exact canonical file belonging to this OpenAlex record."""
    work = doc["id"].split("/")[-1]
    link = (doc.get("content_urls") or {}).get("pdf")
    if (
        (doc.get("has_content") or {}).get("pdf")
        and WORK.fullmatch(work)
        and link == FILE + work + ".pdf"
    ):
        return link
    return ""


class NoRedirect(web.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def authorized(address, token):
    if address != LIMITS and not PDF.fullmatch(address):
        raise ValueError("Unexpected content endpoint")
    req = web.Request(address)
    req.add_unredirected_header("Authorization", "Bearer " + token)
    try:
        return web.build_opener(NoRedirect()).open(req, timeout=30)
    except urllib.error.HTTPError as exc:
        return exc


def free_capacity(token):
    """Fail closed if the plan, unit cost or free balance cannot be established."""
    with authorized(LIMITS, token) as response:
        if response.status != 200:
            return 0
        d = json.load(response)["rate_limit"]
    if (
        d["daily_budget_usd"] == 1
        and d["prepaid_balance_usd"] == 0
        and 0 <= d["endpoint_costs_usd"]["content"] <= 0.01
        and 0 <= d["daily_remaining_usd"] <= 1
    ):
        return int(d["daily_remaining_usd"] * 100)
    return 0


def download(pool, links, online, key_file, refresh=()):
    """One writer. Never send bearer headers to mirrors or log response bodies."""
    pending = []
    for link in sorted(set(links)):
        if not PDF.fullmatch(link):
            raise ValueError("Unexpected content endpoint")
        if link in pool.refs and link not in refresh:
            pool.verify(pool.refs[link])
        else:
            pending.append(link)
    if not pending or not online:
        return "no new files" if not pending else "offline"
    if any(pool.paused(host) for host in ("api.openalex.org", "content.openalex.org")):
        return "limited host"
    if not key_file.is_file():
        return "no configured free access"
    try:
        token = key_file.read_text().strip()
        if not token:
            return "empty credential"
        count = free_capacity(token)
        for i, link in enumerate(pending):
            if i >= count:
                return "free allowance unavailable or exhausted"
            if shutil.disk_usage(pool.path).free < 155 * 1024 * 1024:
                return "storage limit"
            if i:
                time.sleep(9)
            with authorized(link, token) as response:
                status = str(response.status)
                r = {"status": status, "checked": dt.datetime.now(dt.UTC).isoformat()}
                data = None
                if status == "200":
                    body = response.read(LIMIT + 1)
                    if len(body) <= LIMIT and kind(body) == "PDF":
                        data = body
                    else:
                        r["status"] = "oversize or invalid PDF"
                if status == "429":
                    r["retry_after"] = response.headers.get("Retry-After", "")

                pool.add(link, r, data)
                if status in STOPS or status.startswith("3"):
                    return "paused " + status
        return "finished"
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return "access or budget check failed"
