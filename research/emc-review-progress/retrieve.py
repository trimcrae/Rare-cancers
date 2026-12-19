"""Stage public originals for the entire unfinished priority queue before review.

Run with a private cache outside git. Never change a scientific decision. HTTP
success, a publisher label and PDF syntax are all insufficient proof of identity.
"""

import argparse
import csv
import datetime
import email.utils
import hashlib
import json
import os
import re
import shutil
import tempfile
import time
import urllib.error
import urllib.parse as url
import urllib.request as web
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from threading import Lock
from typing import ClassVar

from track import HERE, LEDGER, read

SYSTEMATIC = HERE.parent / "analyses/2026-12-16-emc-systematic"
PRIORITY = {"Tier 1", "Tier 2"}
LIMIT = 32 * 1024 * 1024


def todo(rows):
    return {
        r["record"]: r
        for r in rows
        if r["tier"] in PRIORITY
        and r.get("available_exhausted") != "Yes"
        and r["status"] in {"Pending", "Partial", "Inaccessible"}
    }


def digest(b):
    return hashlib.sha256(b).hexdigest()


def normalize(address):
    return url.urldefrag(address.strip())[0].replace("http://", "https://", 1)


def save(path, rows, fields):
    with tempfile.NamedTemporaryFile(
        "w", dir=path.parent, encoding="utf8", newline="", delete=False
    ) as f:
        out = csv.DictWriter(f, fields, extrasaction="ignore", lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    os.replace(f.name, path)


def kind(data):
    if data.startswith(b"%PDF-"):
        return "PDF" if b"%%EOF" in data[-4096:] else "truncated"
    if (
        b"<article" in data[:6000]
        and b"<body" in data
        and b"</article>" in data
        and b"<html" not in data[:6000].lower()
    ):
        return "XML"
    if b"<html" in data[:10000].lower() or b"<!doctype html" in data[:300].lower():
        return "HTML"
    return "other"


def verification_page(data):
    """Recognize HTML interstitials before storing a response as article or API data."""
    if kind(data) != "HTML":
        return False
    title = re.search(rb"<title\b[^>]*>([^<]*)", data[:16384], re.IGNORECASE)
    if title is None:
        return False
    return bool(
        re.search(
            rb"making sure you.{0,12}re not a bot|just a moment|attention required|"
            rb"^request rejected$|verify (?:that )?you|robot check|human verification|security check|captcha",
            b" ".join(title[1].lower().split()),
        )
    )


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if (
            tag == "meta"
            and (d.get("name") or "").lower() == "citation_pdf_url"
            and d.get("content")
        ):
            self.urls.append(d["content"])


class Cache:
    # All stages of recover.py run in one process. Stop the host across caches.
    paused_hosts: ClassVar[set[str]] = set()
    retry_until: ClassVar[dict[str, float]] = {}

    @classmethod
    def paused(cls, host):
        return host in cls.paused_hosts or cls.retry_until.get(host, 0) > time.time()

    @classmethod
    def remember_limit(cls, row):
        if row.get("status") != "429" or not row.get("retry_after"):
            return
        host = url.urlsplit(row["url"]).hostname
        try:
            value = row["retry_after"]
            if value.isdecimal():
                end = datetime.datetime.fromisoformat(row["checked"]).timestamp() + int(
                    value
                )
            else:
                end = email.utils.parsedate_to_datetime(value).timestamp()
            cls.retry_until[host] = max(cls.retry_until.get(host, 0), end)
        except (TypeError, ValueError, OverflowError):
            return

    def __init__(self, path):
        self.path = path.resolve()
        if self.path.is_relative_to(HERE.parents[1]):
            raise ValueError("Use scratch outside the repository")
        self.files = self.path / "objects"
        self.files.mkdir(parents=True, exist_ok=True)
        self.index = self.path / "receipts.jsonl"
        self.refs = {}
        self.lock = Lock()
        self.hosts = defaultdict(Lock)
        if self.index.exists():
            for line in self.index.read_text().splitlines():
                r = json.loads(line)
                self.remember_limit(r)
                self.refs[r["url"]] = r

    def add(self, address, result, b=None, source=None):
        row = dict(result, url=address)
        self.remember_limit(row)
        if b is not None:
            sha = digest(b)
            if row.get("sha256", sha) != sha:
                raise ValueError("Source digest mismatch")
            row.update(sha256=sha, size=len(b), format=kind(b))
            if (
                row["format"] in {"PDF", "XML", "HTML"}
                or row.get("api")
                or row.get("attachment")
            ):
                dest = self.files / sha
                with self.lock:
                    if not dest.exists():
                        if source:
                            try:
                                os.link(source, dest)
                            except OSError:
                                dest.write_bytes(b)
                        else:
                            dest.write_bytes(b)
                row["object"] = sha
        with self.lock:
            last = self.refs.get(address, {})
            previous = last.get("object") or last.get("prior_object")
            if previous and not row.get("object"):
                row["prior_object"] = previous
            with self.index.open("a") as f:
                f.write(json.dumps(row) + "\n")
            self.refs[address] = row
        return row

    def verify(self, r):
        sha = r.get("object")
        if not sha:
            return None
        data = (self.files / sha).read_bytes()
        if digest(data) != sha:
            raise ValueError("Changed cache object " + sha)
        return data

    def get(self, address, online=False, api=False, attachment=False, *, refresh=False):
        if address in self.refs and not (refresh and online):
            r = self.refs[address]
            self.verify(r)
            return r
        if not online:
            return {"status": "untried"}
        target = url.urlsplit(address)
        if (
            target.scheme != "https"
            or target.username
            or target.password
            or not target.hostname
        ):
            raise ValueError("Require a public HTTPS address")
        with self.hosts[target.hostname]:
            if self.paused(target.hostname):
                return {"status": "deferred"}
            if shutil.disk_usage(self.files).free < 155 * 1024 * 1024:
                return {"status": "storage limit"}
            time.sleep(0.4)
            r = {
                "checked": datetime.datetime.now(datetime.UTC).isoformat(),
                "api": api,
                "attachment": attachment,
            }
            b = None
            try:
                with web.urlopen(address, timeout=18) as f:
                    r.update(status=str(f.status), final=f.url)
                    data = f.read(LIMIT + 1)
                    if len(data) > LIMIT:
                        r.update(status="size limit")
                    elif f.status == 200 and verification_page(data):
                        # An HTTP success here is neither article access nor a negative search.
                        self.paused_hosts.add(target.hostname)
                        redirected = url.urlsplit(f.url).hostname
                        if redirected:
                            self.paused_hosts.add(redirected)
                        r.update(
                            status="verification challenge",
                            http_status="200",
                            sha256=digest(data),
                            size=len(data),
                        )
                    elif f.status == 200:
                        b = data
            except urllib.error.HTTPError as err:
                r.update(status=str(err.code))
                if err.code == 429:
                    self.paused_hosts.add(target.hostname)
                    r["retry_after"] = (err.headers or {}).get("Retry-After", "")
            except (OSError, ValueError) as err:
                r.update(status=type(err).__name__)
            return self.add(address, r, b)


def epmc(pmids, cache, online, out):
    """Use only identifier-matched public locations. Reuse the original query batches."""
    prefix = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
    tried = set()

    def extract(r):
        data = cache.verify(r)
        if not data:
            return
        for x in json.loads(data)["resultList"]["result"]:
            key = pmids.get(x["id"])
            if not key or x["source"] != "MED":
                continue
            for link in x.get("fullTextUrlList", {}).get("fullTextUrl", []):
                address = normalize(link.get("url", ""))
                if (
                    link["availabilityCode"] in {"F", "OA"}
                    and address.startswith("https://")
                    and "europepmc.org/articles" not in address
                ):
                    out[key].setdefault(address, "EPMC free link")

    for a, r in list(cache.refs.items()):
        if r.get("api") and a.startswith(prefix):
            tried.update(re.findall(r"EXT_ID:(\d+)", url.unquote_plus(a)))
            extract(r)
    keys = [x for x in pmids if x not in tried]
    for i in range(0, len(keys), 25):
        batch = keys[i : i + 25]
        a = prefix + url.urlencode(
            {
                "query": "SRC:MED AND ("
                + " OR ".join("EXT_ID:" + p for p in batch)
                + ")",
                "resultType": "core",
                "pageSize": 25,
                "format": "json",
            }
        )
        extract(cache.get(a, online, True))


def routes(q, cache, online):
    inv = {x["record"]: x for x in read(SYSTEMATIC / "inventory.csv")}
    pmc = {
        x["pmcid"]: x
        for x in read(SYSTEMATIC / "bodies/sources.csv")
        if x["status"] == "200"
    }
    works = {
        r["record"]: r["work"].split("/")[-1]
        for r in read(HERE / "citation_counts.csv")
        if r["work"]
    }
    out = defaultdict(dict)
    lookup = defaultdict(list)
    for k, r in q.items():
        m = inv.get(k, {})
        name = works.get(k) or m.get("openalex", "").split("/")[-1]
        if re.fullmatch(r"W\d+", name or ""):
            lookup[name].append(k)
        if m.get("pmcid") in pmc:
            out[k][normalize(pmc[m["pmcid"]]["url"])] = "PMC"
        elif m.get("pmcid"):
            out[k]["https://pmc.ncbi.nlm.nih.gov/articles/" + m["pmcid"] + "/"] = "PMC"
        doi = m.get("doi", "") or k.removeprefix("DOI:")
        if doi.startswith("10."):
            out[k]["https://doi.org/" + doi] = "DOI"
        s = normalize(r["source"])
        if s and url.urlsplit(s).hostname not in {
            "pubmed.ncbi.nlm.nih.gov",
            "openalex.org",
            "doi.org",
        }:
            out[k].setdefault(s, "record")
        out[k]

    # Reuse the original batches even after the queue shrinks. Query only new keys.
    def parse(d):
        for w in d["results"]:
            for k in lookup.get(w["id"].split("/")[-1], []):
                if w.get("doi"):
                    out[k].setdefault(normalize(w["doi"]), "DOI")
                for l in w["locations"]:
                    for field in ("pdf_url", "landing_page_url"):
                        s = normalize(l.get(field) or "")
                        if not s or url.urlsplit(s).hostname in {
                            "pubmed.ncbi.nlm.nih.gov",
                            "openalex.org",
                            "europepmc.org",
                        }:
                            continue
                        out[k].setdefault(
                            s, "listed PDF" if field == "pdf_url" else "location"
                        )

    attempted = set()
    for a, r in list(cache.refs.items()):
        if r.get("api") and a.startswith("https://api.openalex.org/works?"):
            batch = (
                url.parse_qs(url.urlsplit(a).query)["filter"][0]
                .removeprefix("openalex:")
                .split("|")
            )
            attempted.update(batch)
            data = cache.verify(r)
            if data:
                parse(json.loads(data))
    keys = [x for x in lookup if x not in attempted]
    for i in range(0, len(keys), 45):
        ids = keys[i : i + 45]
        a = "https://api.openalex.org/works?" + url.urlencode(
            {
                "filter": "openalex:" + "|".join(ids),
                "per_page": len(ids),
                "select": "id,doi,ids,locations,open_access",
            }
        )
        data = cache.verify(cache.get(a, online, True))
        if data:
            parse(json.loads(data))
    pmids = {
        inv.get(k, {}).get("pmid") or k.removeprefix("PMID:"): k
        for k in q
        if inv.get(k, {}).get("pmid") or k.startswith("PMID:")
    }
    epmc(pmids, cache, online, out)
    return out


def run(cache, online, extra=None, ledger=HERE / LEDGER):
    q = todo(read(ledger))
    work = routes(q, cache, online)
    if not extra and (cache.path / "curated.csv").exists():
        extra = cache.path / "curated.csv"
    if extra:
        for row in read(extra):
            if row["record"] in q:
                address = row["url"]
                if row["route"] == "verified abstract page":
                    if not cache.refs.get(address, {}).get("original_sha256"):
                        raise ValueError("Missing reviewed page receipt")
                else:
                    address = normalize(address)
                work[row["record"]][address] = row["route"]

    def fetch():
        addresses = sorted(
            {s for h in work.values() for s in h}, key=lambda x: digest(x.encode())
        )
        with ThreadPoolExecutor(4) as pool:
            return dict(
                zip(addresses, pool.map(lambda a: cache.get(a, online), addresses))
            )

    refs = fetch()
    for h in work.values():
        for a in list(h):
            r = refs[a]
            if r.get("format") != "HTML":
                continue
            links = Links()
            links.feed(cache.verify(r).decode("utf8", "replace"))
            landing = r.get("final") or a
            for link in links.urls[:2]:
                address = normalize(url.urljoin(landing, link))
                if url.urlsplit(address).hostname == url.urlsplit(landing).hostname:
                    h.setdefault(address, "publisher PDF link")
    attachments = cache.path / "supplements.csv"
    if attachments.exists():
        for row in read(attachments, "record", "url"):
            if row["record"] in q:
                cache.get(normalize(row["url"]), online, attachment=True)
    rows = []
    refs = fetch()
    for k, h in work.items():
        for a, t in h.items():
            rows.append(dict(record=k, route=t, **(refs[a] | {"url": a})))
    save(
        cache.path / "routes.csv",
        rows,
        ["record", "route", "url", "status", "checked", "format", "object", "size"],
    )
    summary = []
    for k, r in q.items():
        counts = Counter(refs[a].get("format", "") for a in work[k])
        summary.append(
            {
                "record": k,
                "tier": r["tier"],
                "prior": r["status"],
                "text_on_hand": r.get("text_on_hand", "Unconfirmed"),
                "text_link": r.get("text_link", ""),
                "routes": len(work[k]),
                "pdf": counts["PDF"],
                "xml": counts["XML"],
                "html": counts["HTML"],
                "next_step": r["next_step"],
                "source": r["source"],
            }
        )
    save(
        cache.path / "queue.csv",
        summary,
        [
            "record",
            "tier",
            "prior",
            "text_on_hand",
            "text_link",
            "routes",
            "pdf",
            "xml",
            "html",
            "next_step",
            "source",
        ],
    )
    print(
        len(summary),
        "open records,",
        len(refs),
        "unique URLs,",
        sum(bool(r["pdf"] + r["xml"]) for r in summary),
        "with PDF or article XML candidates. Verify identity and completeness independently.",
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--online", action="store_true")
    p.add_argument("--extra", type=Path)
    p.add_argument(
        "--ledger",
        type=Path,
        default=HERE / LEDGER,
        help="Tracker snapshot before review",
    )
    args = p.parse_args()
    run(Cache(args.cache), args.online, args.extra, args.ledger)
