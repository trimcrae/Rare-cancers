"""Replay pinned ClinicalTrials.gov API v2 pages. No account or third-party packages.
Example: python3 screen.py /tmp/emc-registry-cache --fetch
"""

import argparse
import csv
import gzip
import hashlib
import io
import json
import re
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
# Use literal forms plus nearby confounders, regardless of study condition.
RX = re.compile(
    r"(?<![a-z0-9])(?:e[. -]?s?[. -]?m[. -]?c(?:h|s|ss)?|hemcs{1,2})(?![a-z])|myxoi|myxo[ -]|mixoid|myxosar|myxochon|c[h]?ondro[ -]?sarc|chordoid[ -]?sarc|extra[ -]?ske|nr[ -]?4[ -]?a|nor-?1(?!\d)|ews[-: ](?:tec|chn)|ewsr1|taf15|t\(9[;:]22\)|9q22",
    re.IGNORECASE,
)
# Fast byte prefilter. Full candidate records are decoded and matched by value.
KEYS = [
    s.encode()
    for s in [
        "emc",
        "esmc",
        "myxo",
        "mixoi",
        "chondro",
        "condro",
        "chordoid",
        "extraske",
        "nr4",
        "nor1",
        "ews",
        "taf15",
        "t(9",
        "9q22",
    ]
]


def texts(v, p="resultsSection"):
    if isinstance(v, list):
        for i, c in enumerate(v):
            yield from texts(c, f"{p}[{i}]")
    elif isinstance(v, dict):
        for k, c in v.items():
            yield from texts(c, p + "." + k)
    elif isinstance(v, str):
        yield p, v


def scan(arg):
    page, cache = arg
    data = gzip.decompress((cache / page["name"]).read_bytes())
    assert hashlib.sha256(data).hexdigest() == page["sha256"], page["name"]
    out = {}
    for line in data.splitlines():
        if not line.startswith(b'{"protocolSection"'):
            continue
        line = line.rstrip(b",")
        n = line.split(b'"nctId":"', 1)[1][:11].decode()
        assert re.fullmatch("NCT[0-9]{8}", n) and n not in out
        out[n] = []
        key = line.lower().translate(None, b" .-")
        if not any(w in key for w in KEYS):
            continue
        study = json.loads(line)
        for path, t in texts(study.get("resultsSection", {})):
            if "pointOfContact" in path:
                continue
            h = RX.search(t)
            if h:
                snippet = " ".join(t[max(0, h.start() - 36) : h.end() + 58].split())
                out[n].append((path, snippet))
    assert len(out) == page["records"], page
    return page["name"].split(".")[0], out


def download(page, cache):
    path = cache / page["name"]
    if path.exists():
        return
    time.sleep(0.6)
    with urlopen(
        Request(page["url"], headers={"Accept-Encoding": "gzip"}), timeout=90
    ) as r:
        raw = r.read()
    b = gzip.decompress(raw) if raw.startswith(b"\x1f\x8b") else raw
    if hashlib.sha256(b).hexdigest() != page["sha256"]:
        raise ValueError(
            "Registry changed. Re-query and review before replacing " + page["name"]
        )
    path.write_bytes(gzip.compress(b, compresslevel=3, mtime=0))


def checkfile(name, rows, write):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    if write:
        (ROOT / name).write_text(buf.getvalue())
    assert (ROOT / name).read_text() == buf.getvalue(), name


def report(cache, write, fetch):
    meta = json.loads((ROOT / "sources.json").read_text())
    pages = meta["registry_pages"]
    if fetch:
        cache.mkdir(exist_ok=True, parents=True)
        for p in pages:
            download(p, cache)
    roles = {}
    hits = {}
    with ProcessPoolExecutor(2) as pool:
        for frame, batch in pool.map(scan, [(p, cache) for p in pages]):
            ids = roles.setdefault(frame, set())
            assert not ids.intersection(batch)
            ids.update(batch)
            for n, rows in batch.items():
                if rows:
                    hits.setdefault(n, {}).update(rows)
    assert roles["all"] == roles["extra"]
    for k, ids in roles.items():
        assert len(ids) == meta["counts"][k] and ids <= roles["all"]
        assert (
            hashlib.sha256(("\n".join(sorted(ids)) + "\n").encode()).hexdigest()
            == meta["id_set_sha256"][k]
        )
    checkfile(
        "hits.csv",
        [["nct", "path", "matched_context"]]
        + [[n, p, t] for n in sorted(hits) for p, t in sorted(hits[n].items())],
        write,
    )
    print({k: len(v) for k, v in roles.items()}, "matching records", len(hits))
    return hits, roles


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("cache", type=Path)
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    report(args.cache, args.write, args.fetch)
