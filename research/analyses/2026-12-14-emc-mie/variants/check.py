"""Rebuild identifier and DOI comparisons for six CiNii query strings."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
RECEIPTS = json.loads((ROOT / "sources.json").read_text())
TERMS = ("typo", "gata", "sei", "short", "you")
EXPECTED = [(3, 2, 3, 2), (54, 25, 22, 13), (17, 8, 6, 5), (2, 0, 2, 0), (1, 0, 0, 0)]
FIELDS = ["crid_url", "doi", "standard_id", "standard_doi", *TERMS]


def load(keys, cache):
    out = {}
    for key in keys:
        rec = RECEIPTS[key]
        if cache:
            data = (cache / key).read_bytes()
            assert hashlib.sha256(data).hexdigest() == rec["sha256"]
        else:
            with urlopen(rec["url"], timeout=35) as response:
                data = response.read()
        page = json.loads(data)
        assert int(page["opensearch:startIndex"]) == len(out) + 1
        for x in page["items"]:
            ids = [
                t["@value"].strip().casefold()
                for t in x.get("dc:identifier", [])
                if t["@type"] == "cir:DOI"
            ]
            out[x["@id"]] = frozenset(ids)
    assert len(out) == int(page["opensearch:totalResults"])
    return out


def compare(cache):
    std = load(["standard", "standard2"], cache)
    assert len(std) == 361
    alt = {k: load([k], cache) for k in TERMS}
    all_ids = set().union(*(set(r) for r in alt.values()))
    known = set().union(*std.values())
    output = []
    for uid in sorted(all_ids):
        matches = {k: d[uid] for k, d in alt.items() if uid in d}
        assert len(set(matches.values())) == 1
        group = next(iter(matches.values()))
        assert len(group) <= 1
        doi = next(iter(group), "")
        if uid in std:
            assert std[uid] == group
        output.append(
            [
                uid,
                doi,
                str(int(uid in std)),
                str(int(doi in known)) if doi else "",
                *[str(int(k in matches)) for k in TERMS],
            ]
        )
    return output


def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--cache", type=Path)
    mode.add_argument("--fetch", action="store_true")
    args = p.parse_args()
    with (ROOT / "ids.csv").open(encoding="utf8") as f:
        saved = list(csv.reader(f))
    assert saved[0] == FIELDS
    rows = saved[1:]
    if args.cache or args.fetch:
        assert compare(args.cache) == rows, "Review record changes"
    assert len({r[0] for r in rows}) == len(rows) == 75

    def counts(group):
        return (
            len(group),
            sum(int(r[2]) for r in group),
            sum(bool(r[1]) for r in group),
            sum(r[3] == "1" for r in group),
        )

    for i, k in enumerate(TERMS):
        x = counts([r for r in rows if r[i + 4] == "1"])
        assert x == EXPECTED[i]
        print(k, x)
    japanese = [r for r in rows if "1" in r[5:]]
    assert counts(japanese) == (73, 33, 29, 18)
    assert len({r[1] for r in japanese if r[2] == "0" and r[1]}) == 11
    assert {r[1] for r in rows if r[4] == "1" and r[2] == "0"} == {
        "10.15106/j00764.2011288556"
    }
    assert all(r[2] == r[3] for r in rows if r[1])
    assert 1702 - 285 == 1417 and 1448 - 1303 == 145
    print(
        "Japanese union",
        counts(japanese),
        "days after lung metastasis to last stated follow-up",
        1417,
    )


if __name__ == "__main__":
    main()
