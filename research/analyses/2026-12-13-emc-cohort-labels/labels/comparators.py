"""Compare matched code screening in two other data files using the same dictionary."""

import csv
import hashlib
import json
import sys
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(terms, table):
    lookup = defaultdict(set)
    for code, (name, parent) in terms.items():
        lookup[name].add(code)

    def ancestors(c):
        a = set()
        while c in terms:
            a.add(c)
            c = terms[c][1]
        return a

    eligible = discordant = 0
    for (code, name), n in table.items():
        if code not in terms or len(lookup[name]) != 1:
            continue
        other = next(iter(lookup[name]))
        eligible += n
        if other not in ancestors(code) and code not in ancestors(other):
            discordant += n
    return sum(table.values()), eligible, discordant


def main():
    terms = json.loads((HERE / "terms.json").read_bytes())
    for key, record in json.loads((HERE / "comparators.json").read_text()).items():
        table = {(a, b): n for a, b, n in record["table"]}
        if "--fetch" in sys.argv:
            with urllib.request.urlopen(record["url"], timeout=90) as r:
                data = r.read()
            assert hashlib.sha256(data).hexdigest() == record["sha256"]
            rows = csv.DictReader(
                (s for s in data.decode().splitlines() if s and s[0] != "#"),
                delimiter="\t",
            )
            assert (
                Counter((r["ONCOTREE_CODE"], r["CANCER_TYPE_DETAILED"]) for r in rows)
                == table
            )
        results = check(terms, table)
        print(key, "all, uniquely mapped, discordant", results)
        assert (
            results
            == {
                "msk_ch_2020": (24146, 22556, 0),
                "msk_chord_2024": (25040, 25040, 0),
                "msk_ch_2023": (42714, 38570, 12998),
            }[key]
        )


if __name__ == "__main__":
    main()
