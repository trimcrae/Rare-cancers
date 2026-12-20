"""Replay the December 20 OpenAlex capture for the priority reports. No live calls."""

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HERE = Path(__file__).resolve().parent
S = HERE.parent / "2026-12-20-emc-synthesis"
H = HERE.parents[1] / "emc-review-progress"
sys.path.insert(0, str(H))
import tiers
import track


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(path, items, write):
    if write:
        with path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, list(items[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(items)
    assert rows(path) == [{k: str(v) for k, v in x.items()} for x in items], path


def normalize(field, s):
    return (
        s.lower().removeprefix("https://doi.org/")
        if field == "doi"
        else s.rstrip("/").split("/")[-1].lower()
    )


def capture(cache, manifest, matched):
    # Do not turn an online version redirect into a match for the submitted ID.
    seen = {}
    rejected = []
    er = set()
    for name, q in manifest.items():
        raw = (cache / (name + ".json")).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == q["sha256"]
        obj = json.loads(raw)
        field, values = parse_qs(urlparse(q["url"]).query)["filter"][0].split(":", 1)
        assert obj["meta"]["count"] == len(obj["results"]) == q["count"]
        for x in obj["results"]:
            key = normalize(field, x["ids"].get(field) or "")
            if key not in values.split("|"):
                rejected.append(x["id"])
                continue
            k = matched[x["id"]]
            assert k not in seen
            seen[k] = (
                name,
                field,
                key,
                x["cited_by_count"],
                len(x["referenced_works"]),
                x["publication_date"],
            )
            er.update((k, matched[z]) for z in x["referenced_works"] if z in matched)
    assert set(rejected) == {
        "https://openalex.org/" + w
        for w in ["W4225154799", "W4389677898", "W7204475807", "W4286378256"]
    }
    assert len(rejected) == 4 and set(seen) == set(matched.values())
    return seen, sorted(er)


def verify(cache=None, write=False):
    cat = track.Catalogue()
    data, _ = track.collect(H, catalogue=cat)
    assert data == rows(H / "progress.csv")
    pr = {r["record"]: r for r in data if r["tier"] in ["Tier 1", "Tier 2"]}
    foc = {
        k
        for k, r in tiers.keyed(H / "tier_scope.csv", cat).items()
        if k in pr and r["focus"] == "Yes"
    }
    prev = {
        k: v for k, v in tiers.keyed(H / "citation_counts.csv", cat).items() if k in pr
    }
    old100 = {k for k in prev if int(pr[k]["citation_rank"]) <= 100}
    affected = {r["record"] for r in rows(S / "reports.csv")}
    assert affected == {k for k, r in pr.items() if r["major_roots"]}
    assert (len(pr), len(foc), len(prev), len(affected)) == (792, 497, 443, 85)
    doc = json.loads((HERE / "requests.json").read_text())
    aliases = {}
    for path in (
        HERE.parent / "2026-12-16-emc-systematic/inventory.csv",
        H / "candidates.csv",
    ):
        for r in rows(path):
            k = cat.resolve(r["record"])
            if k in pr:
                for field in ("openalex", "pmid", "doi"):
                    for token in (r.get(field) or "").split("|"):
                        if token:
                            aliases.setdefault(k, set()).add(
                                (field, normalize(field, token))
                            )
    for k in pr:
        if k.startswith(("DOI:", "PMID:")):
            field, id_ = k.split(":", 1)
            aliases.setdefault(k, set()).add((field.lower(), id_.lower()))
    for k, v in prev.items():
        aliases.setdefault(k, set()).add(("openalex", normalize("openalex", v["work"])))
    matched = {x["work"]: x["record"] for x in rows(HERE / "matches.csv")}
    assert len(matched) == len(set(matched.values())) == 713
    if cache:
        stats, edges = capture(cache, doc, matched)
    else:
        stats = {
            r["record"]: (
                r["request"],
                r["method"],
                r["identifier"],
                int(r["citations"]),
                int(r["references"]),
                r["published"],
            )
            for r in rows(HERE / "matches.csv")
        }
        edges = [(r["citing"], r["cited"]) for r in rows(HERE / "links.csv")]
    assert not write or cache
    assert set(stats) == set(matched.values()) and set(prev) <= set(stats) <= set(pr)
    linked = {k: url for url, k in matched.items()}
    for k, (name, field, id_, count, refs, published) in stats.items():
        assert (
            (field, id_) in aliases[k]
            and name in doc
            and min(count, refs) >= 0
            and published <= "2026-12-15"
        ), k
        if k in prev:
            assert linked[k] == prev[k]["work"]
    selection = sorted(foc & stats.keys(), key=lambda k: (-stats[k][3], k))
    ranks = {k: i for i, k in enumerate(selection, 1)}
    assert len(selection) == 445 and set(selection[:100]) == old100
    assert {k for k in selection if k not in prev} == {"W3126313433", "PMID:22371818"}
    assert sum(stats[k][3] != int(prev[k]["citations"]) for k in prev) == 3
    assert sum(ranks[k] != int(pr[k]["citation_rank"]) for k in old100) == 5
    assert [i for i, k in enumerate(selection, 1) if stats[k][3] == 20] == list(
        range(97, 103)
    )
    assert len(edges) == len(set(edges)) == 3773 and all(
        a in stats and b in stats and a != b for a, b in edges
    )
    incoming = Counter(k for _, k in edges)
    assert [incoming["PMID:" + p] for p in ("18951519", "24345066", "35144048")] == [
        108,
        31,
        25,
    ]
    assert len(affected & stats.keys()) == 78 and len(affected & old100) == 14
    assert sum(x[4] > 0 for x in stats.values()) == 567
    save(
        HERE / "matches.csv",
        [
            dict(
                record=k,
                work=linked[k],
                request=n,
                method=field,
                identifier=id_,
                citations=c,
                references=r,
                published=p,
            )
            for k, (n, field, id_, c, r, p) in sorted(stats.items())
        ],
        write,
    )
    save(HERE / "links.csv", [dict(citing=i, cited=j) for i, j in edges], write)
    save(
        HERE / "reach.csv",
        [
            dict(
                record=k,
                tier=pr[k]["tier"],
                focused="Yes" if k in foc else "No",
                dec18_rank=pr[k]["citation_rank"],
                priority_rank=ranks.get(k, ""),
                dec18_citations=pr[k]["citations"],
                dec20_citations=stats[k][3] if k in stats else "",
                priority_incoming=incoming[k] if k in stats else "",
                work=linked.get(k, ""),
                coverage=pr[k]["status"],
                eligibility=pr[k]["eligibility"],
                major="Yes" if k in affected else "No",
                title=pr[k]["title"],
                source=pr[k]["source"],
            )
            for k in sorted(pr, key=lambda k: (ranks.get(k, 9999), k))
        ],
        write,
    )
    print(
        "Verified 792 priority records, 713 exact matches, 3773 internal links, 445 focused matches, same 100 members."
    )
    return pr, cat


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    verify(args.cache, args.write)
