"""Prepare one source packet per priority report. No assignment or audit decisions."""

import argparse
import fcntl
import json
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

import alternatives
import archive_routes
import hosted
import public_copies
import retrieve
import track
from public_copies import location_key
from retrieve import HERE, Cache, digest, read, save, todo
from verify_texts import saved_texts

KEY = Path.home() / ".config/openalex/emc-api-key"
GAPS = HERE.parent / "analyses/2026-12-18-emc-linked/gaps.csv"


def requests(queue, catalogue, needs):
    """Keep each parent and need, even when several point to a single source."""
    for record, row in queue.items():
        if row["text_on_hand"] != "Yes":
            yield {
                "record": record,
                "need": "main",
                "identifier": record,
                "url": "",
                "source": row["source"],
                "target": record,
                "role": "main",
            }
    for row in needs:
        if row["record"] not in queue:
            continue
        key = row["identifier"]
        target = catalogue.aliases.get(track.identifier(key), key)
        if not key and not row["url"]:
            raise ValueError("Supply a specific source for " + row["record"])
        if row["url"]:
            loc = urlsplit(row["url"])
            if (
                loc.scheme != "https"
                or not loc.hostname
                or loc.username
                or loc.password
            ):
                raise ValueError("Require public HTTPS files")
        yield dict(row, target=target, role="support")


def local_files(pool, records, catalogue):
    aliases = {a for a, key in catalogue.aliases.items() if key in records}
    names = {
        r["record"]
        for f in (
            HERE / "text_receipts.csv",
            retrieve.SYSTEMATIC / "bodies/locations.csv",
        )
        for r in read(f)
        if track.identifier(r["record"]) in aliases
    }
    result = {}
    for record, path, sha, locator in saved_texts(pool.path.parent, names, pool.files):
        key = catalogue.resolve(record)
        # Later report-specific receipts supersede an original XML location.
        result[key] = {"path": str(path), "sha256": sha, "locator": locator}
    return result


def fetch_support(pool, needs, online):
    """Only reviewed, explicit public URLs. Never auto-follow a proposed location."""
    known = {location_key(address): address for address in pool.refs}
    previous = set(public_copies.previous_urls())
    paused = set()
    for row in needs:
        if not row["url"]:
            continue
        address = location_key(row["url"])
        if address not in known and address in previous:
            row["status"] = "prior receipt"
            continue
        host = urlsplit(address).hostname
        actual = known.setdefault(address, address)
        row["url"] = actual
        r = pool.get(actual, online and host not in paused, attachment=True)
        if r["status"] in hosted.STOPS:
            paused.add(host)


def wanted_ids(needs, files):
    meta = hosted.inventory()
    wanted = {}
    for row in needs:
        key = row["target"]
        if row["url"] or key in files:
            continue
        ids = dict(hosted.identifiers(key, meta.get(key, {})))
        for kind, value in hosted.identifiers(row["identifier"], {}):
            ids.setdefault(kind, value)
        if ids.get("doi") and ids["doi"] == meta.get(key, {}).get("reject_doi"):
            del ids["doi"]
        wanted.setdefault(key, {}).update(ids)
    return wanted


def stage(pool, needs, files, online, refresh, key_file):
    wanted = wanted_ids(needs, files)
    holds = {r["record"]: r for r in read(HERE / "openalex_held.csv")}
    docs, checks, stopped = hosted.lookup(
        pool, {k: list(ids.items()) for k, ids in wanted.items()}, online, refresh
    )
    for k, hold in holds.items():
        if k in docs and hold["reject_doi"]:
            docs[k] = [d for d in docs[k] if d["id"] != hold["work"]]
    links = {
        key: {link for d in rows if (link := hosted.pdf_url(d))}
        for key, rows in docs.items()
    }
    retry = {link for k in refresh for link in links[k]}
    result = hosted.download(
        pool,
        [a for group in links.values() for a in group],
        online and not stopped,
        key_file,
        retry,
    )
    print(
        "OpenAlex content:",
        len(wanted),
        "targets,",
        sum(bool(v) for v in links.values()),
        "with listed PDFs.",
        "Index paused." if stopped else "",
        result,
    )
    for row in needs:
        key = row["target"]
        if row["url"]:
            yield row
        elif key in files:
            yield dict(row, status="local text", **files[key])
        else:
            if key in holds:
                row["hold"] = holds[key]["locator"]
            lookups = checks.get(key, [])
            info = " | ".join(f"{field}:{value}" for (field, value), _, _ in lookups)
            if not docs[key]:
                status = "; ".join(s for _, s, _ in lookups) or "identifier needed"
                yield dict(row, status=status, lookup=info)
            for d in docs[key]:
                link = hosted.pdf_url(d)
                if any(status == "prior listing only" for _, status, _ in lookups):
                    row["hold"] = (
                        "Prior listing only. Inspect the failed update and earlier file."
                    )
                other = sorted(
                    {
                        loc["pdf_url"]
                        for loc in d.get("locations", [])
                        if loc.get("is_oa") and loc.get("pdf_url")
                    }
                )
                yield dict(
                    row,
                    work=d["id"],
                    title=d.get("title"),
                    lookup=info,
                    url=link,
                    status="no listed PDF" if not link else "deferred",
                    public_leads=" | ".join(other),
                )


def handoffs(pool, queue, files, rows, gaps):
    """Keep verified parents distinct from candidate files and unresolved needs."""
    by_parent = defaultdict(list)
    for row in rows:
        if row["url"]:
            r = pool.refs.get(row["url"], {})
            row["status"] = r.get("status", row.get("status", "deferred"))
            if r.get("prior_object"):
                sha = r["prior_object"]
                pool.verify({"object": sha})
                row.update(
                    path=str(pool.files / sha),
                    sha256=sha,
                    status=row["status"] + " (prior file only)",
                )
            if pool.verify(r) is not None:
                row.update(
                    path=str(pool.files / r["object"]),
                    sha256=r["object"],
                    format=r["format"],
                )
        by_parent[row["record"]].append(row)
    save(
        pool.path / "recovery.csv",
        rows,
        [
            "record",
            "role",
            "need",
            "identifier",
            "source",
            "target",
            "lookup",
            "work",
            "title",
            "url",
            "public_leads",
            "status",
            "format",
            "path",
            "sha256",
            "locator",
            "hold",
        ],
    )
    papers = []
    folder = pool.path / "papers"
    folder.mkdir(exist_ok=True)
    for key, r in sorted(queue.items(), key=lambda p: (p[1]["tier"], p[0])):
        if r["text_on_hand"] != "Yes":
            continue
        file = files.get(key, {})
        packet = {
            k: r[k]
            for k in (
                "record",
                "tier",
                "title",
                "status",
                "text_link",
                "evidence",
                "next_step",
            )
        }
        packet.update(
            original=file,
            earlier_gap=gaps.get(key, "") if not r.get("review_action") else "",
            support=by_parent[key],
        )
        if r.get("review_action"):
            packet.update(
                {
                    k: r[k]
                    for k in (
                        "audit_outcome",
                        "review_action",
                        "review_locator",
                        "gap",
                        "materiality",
                    )
                }
            )
        body = json.dumps(packet, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        path = folder / (digest(body.encode()) + ".json")
        if not path.exists():
            path.write_text(body)
        if path.read_text() != body:
            raise ValueError("Changed handoff " + key)
        papers.append(
            dict(
                r,
                packet=str(path),
                local="Yes" if file else "Missing",
                dependencies=len(packet["support"]),
                local_support=len(
                    {x["sha256"] for x in packet["support"] if x.get("sha256")}
                ),
            )
        )
    save(
        pool.path / "papers.csv",
        papers,
        [
            "record",
            "tier",
            "status",
            "local",
            "dependencies",
            "local_support",
            "audit_outcome",
            "review_action",
            "next_step",
            "packet",
        ],
    )
    print(
        len(papers),
        "open with text.",
        sum(r["local"] == "Yes" for r in papers),
        "verified local files.",
        sum(r.get("review_action") == "Await new evidence" for r in papers),
        "await new evidence. Skip unchanged assignments. No automatic clearance.",
    )


def prepare(pool, online, refresh=(), key_file=KEY, *, full_pass=False):
    catalogue = track.Catalogue()
    track.collect(HERE, catalogue=catalogue)
    queue = todo(read(HERE / track.LEDGER))
    gaps = {r["record"]: r["first_check"] for r in read(GAPS)}
    needs = list(
        requests(
            queue,
            catalogue,
            read(HERE / "dependencies.csv", "record", "need", "source"),
        )
    )
    local = {k for k, r in queue.items() if r["text_on_hand"] == "Yes"}
    local.update(r["target"] for r in needs if r["role"] == "support" and not r["url"])
    files = local_files(pool, local, catalogue)
    if refresh and (not online or set(refresh) - wanted_ids(needs, files).keys()):
        raise ValueError("Recheck only an outstanding exact target ID online")
    if full_pass:
        retrieve.run(pool, online)
        public_copies.run(pool.path, online)
        alternatives.run(pool.path, online)
        archive_routes.run(pool, online)
    fetch_support(pool, needs, online)
    rows = list(stage(pool, needs, files, online, set(refresh), key_file))
    handoffs(pool, queue, files, rows, gaps)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--online", action="store_true")
    parser.add_argument(
        "--refresh-id",
        action="append",
        default=[],
        help="Exact target for a documented version change or released hold",
    )
    args = parser.parse_args()
    pool = Cache(args.cache)
    with (pool.path / "recovery.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        prepare(pool, args.online, args.refresh_id, full_pass=True)


if __name__ == "__main__":
    main()
