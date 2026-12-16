"""Check reading assignments and log every nonidentical routing, count or unit."""

import csv
import sys
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
prev = here.parents[1] / "2026-12-16-emc-systematic"
create = "--create" in sys.argv


def read(f):
    with f.open() as file:
        return list(csv.DictReader(file))


def verify(name, rows):
    path = here / (name + ".csv")
    if create:
        with path.open("w") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    assert read(path) == rows, name


def index(rows, k):
    return {v[k]: v for v in rows}


def route(r):
    return r["code"], r["n"], r["unit"]


def valid(r):
    c, n, u = route(r)
    assert c in ("P", "M", "S", "U", "Z", "D") and (
        not n or (c in "PM" and n.isdecimal())
    )
    assert u in (
        "people",
        "specimens",
        "lesions",
        "models",
        "unclear",
        "other",
        "na",
    ) and (c in "PM") == (u != "na")


def crosswalk(roster):
    a = index(read(prev / "inventory.csv"), "record")
    b = index(read(prev / "screening/decisions.csv"), "pmid")
    c = index(read(prev / "screening/titles.csv"), "record")
    d = index(read(prev / "metadata/linked.csv"), "pmid")
    e = index(read(prev / "safeguard/triage.csv"), "pmid")
    z = index(read(prev / "bodies/locations.csv"), "record")
    out = []
    for row in roster:
        uid = row["record"]
        j = a[uid]
        p = j["pmid"]
        loc = z[uid]
        assert (
            "T" in loc["explicit"]
            and loc["explicit"] != "T"
            and loc["key"] == row["key"]
        )
        vote = b.get(p, c.get(uid, {}))
        out.append(
            {
                "rank": row["rank"],
                "record": uid,
                "pmcid": j["pmcid"],
                "year": j["year"],
                "route": j["route"],
                "xml_version": loc["xml_version"],
                "pair_zone": loc["pair"],
                "short_zone": loc["short"],
                "prior_stage": j["screen"],
                "prior_first": vote.get("first", ""),
                "prior_second": vote.get("second", ""),
                "abstract": b.get(p, d.get(p, {})).get("abstract", ""),
                "linked_signal": d.get(p, {}).get("signal", ""),
                "safeguard": e.get(p, {}).get("next_step", ""),
            }
        )
    return out


def main():
    roster = read(here.parent / "rows/roster.csv")
    if prev.exists():
        verify("crosswalk", crosswalk(roster))
    walk = read(here / "crosswalk.csv")
    names = [
        "ultrasound",
        "diffusion",
        "reconstruction",
        "margins",
        "exposure",
        "brachy",
    ]
    if create and len(sys.argv) == 3:
        verify(
            "votes",
            [
                dict(reader=reader, **r)
                for reader in names
                for r in read(Path(sys.argv[2]) / reader / "votes.csv")
            ],
        )
    votes = read(here / "votes.csv")
    assert Counter(v["reader"] for v in votes) == {k: 50 for k in names}
    checks = read(here / "resolution.csv")
    rev = index(checks, "rank")
    assert len(checks) == len(rev) == 16
    decisions = []
    for i, (r, h) in enumerate(zip(roster, walk, strict=True)):
        k = r["rank"]
        assert (
            str(i + 1) == h["rank"] == k
            and h["record"] == r["record"]
            and h["pmcid"] == r["key"].split(".")[0]
        )
        a, b = [v for v in votes if v["rank"] == k]
        assert [a["reader"], b["reader"]] == names[2 * (i // 50) : 2 * (i // 50) + 2]
        for v in [a, b]:
            assert v["key"] == r["key"] and v["locator"] and 0 < len(v["basis"]) <= 155
            valid(v)
        disagree = route(a) != route(b)
        assert disagree == (k in rev)
        v = rev.get(k, a)
        valid(v)
        decisions.append(
            {
                "rank": k,
                "key": r["key"],
                "record": r["record"],
                "first": a["code"],
                "second": b["code"],
                "review": "routing"
                if a["code"] != b["code"]
                else "unit or n"
                if disagree
                else "concordant",
                "code": v["code"],
                "n": v["n"],
                "unit": v["unit"],
                "evidence": v["recheck"] if disagree else a["basis"],
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/" + h["pmcid"] + "/",
            }
        )
    verify("decisions", decisions)
    print(
        Counter(a["review"] for a in decisions),
        Counter(a["code"] for a in decisions),
        Counter(a["code"] for a in decisions if a["n"]),
    )
    print(
        "Previous:",
        Counter(w["prior_stage"] for w in walk),
        Counter(w["linked_signal"] for w in walk),
    )
    print(
        "Number of paired routes to clinical or material:",
        sum(v["first"] == v["second"] and v["first"] in "PM" for v in decisions),
    )


if __name__ == "__main__":
    main()
