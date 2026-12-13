"""Retrieve public GEIS-52 source documents and compare SHA256 to the original audit.

Uses only Python's standard library. CTIS gives temporary links, so always fetch
a current download link. No credentials are needed. Store raw documents locally
outside the repository. No links with temporary signatures enter the manifest.
"""

import argparse
import csv
import json
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen


def download(row):
    body = row["post_json"].encode() or None
    headers = {"Content-Type": "application/json"} if body else {}
    with urlopen(Request(row["url"], body, headers), timeout=55) as response:
        data = response.read()
    if row["artifact"].endswith(".pdf"):
        if not data.startswith(b"%PDF"):
            with urlopen(json.loads(data)["url"], timeout=90) as response:
                data = response.read()
        if not data.startswith(b"%PDF"):
            raise ValueError("Expected PDF")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument(
        "--all",
        action="store_true",
        help="Include dynamic searches and secondary records",
    )
    parser.add_argument(
        "--offline", action="store_true", help="Verify an existing local download"
    )
    args = parser.parse_args()
    args.directory.mkdir(exist_ok=True, parents=True)
    manifest = Path(__file__).with_name("sources.tsv")
    failed = 0
    with manifest.open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key = row["artifact"]
            if row["status"] != "200":
                continue
            if (
                not args.all
                and key not in {"source", "registry", "trial", "drilon_html"}
                and not key.endswith(".pdf")
            ):
                continue
            path = args.directory / key
            try:
                data = path.read_bytes() if args.offline else download(row)
                digest = sha256(data).hexdigest()
                match = digest == row["sha256"]
                if not args.offline:
                    if path.exists() and data != path.read_bytes():
                        path = path.with_name(path.name + "." + digest[:12])
                    path.write_bytes(data)
                print(key, "match" if match else "changed, review source", digest)
                failed += int(not match)
            except (OSError, ValueError, KeyError, TypeError) as e:
                print(key, type(e).__name__, getattr(e, "code", ""))
                failed += 1
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
