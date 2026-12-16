"""Deterministic candidate clustering. No automated final inclusion or exclusion."""

import collections
import csv
import sys
from pathlib import Path

here = Path(__file__).resolve().parent


def read(p):
    return list(csv.DictReader((here / p).open()))


def save(p, rows):
    if "--create" in sys.argv:
        with (here / p).open("w") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    assert read(p) == rows, p


def records():
    for n, r in enumerate(read("search/records.csv"), 1):
        yield "A" + str(n), r
    for n, r in enumerate(read("supplement/candidates.csv"), 1):
        yield "B" + str(n), dict(r, route=r["source"])
    for n, r in enumerate(read("historical.csv"), 1):
        if r["pmid"] == "33500692":
            assert r["pmcid"] == "PMC8645513"
            r["pmcid"] = "PMC7827372"
        yield "C" + str(n), r
    for n, r in enumerate(read("downstream/roster.csv"), 1):
        doi = r["report"] if r["report"].lower().startswith("10.") else ""
        yield (
            "D" + str(n),
            {"route": "Forward", "pmid": r["pmid"], "doi": doi, "key": r["report"]},
        )


def create():
    src = dict(records())
    parent = {k: k for k in src}

    def find(k):
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k

    by_id = {}
    for k, r in src.items():
        ids = [
            f"{a}:{r[a].lower()}"
            for a in ["pmid", "pmcid", "doi", "openalex"]
            if r.get(a)
        ]
        if not ids:
            ids = [r["key"].lower()]
        for key in ids:
            if key in by_id:
                parent[find(k)] = find(by_id[key])
            by_id[key] = k
    groups = collections.defaultdict(list)
    for k in src:
        groups[find(k)].append(k)
    triage = {r["pmid"]: r["action"] for r in read("screening/decisions.csv")}
    output = []
    for members in groups.values():
        group = [src[k] for k in members]

        def values(key, group=group):
            return list(dict.fromkeys(r[key] for r in group if r.get(key)))

        def single(key):
            v = values(key)
            assert len(v) <= 1, (key, v)
            return v[0] if v else ""

        pmid, pmc = single("pmid"), single("pmcid")
        dois = values("doi")
        if len(dois) > 1:
            assert pmid in ("23230139", "14708728", "10330205"), (pmid, dois)
        oa = "|".join(values("openalex"))
        preferred = {
            "10330205": "10.1016/s1084-8592(96)70025-5",
            "14708728": "10.1080/01913120390239999",
        }
        doi = preferred.get(pmid, (dois or [""])[0])
        assert not dois or doi in dois
        code = next(
            i
            for i in ["PMID:" + pmid if pmid else "", pmc, doi, oa, group[0].get("key")]
            if i
        )
        route = values("route")
        action = triage.get(pmid, "pending")
        output.append(
            {
                "record": code,
                "pmid": pmid,
                "pmcid": pmc,
                "doi": doi,
                "other_doi": "|".join(d for d in dois if d != doi),
                "openalex": oa,
                "year": (values("year") or [""])[0],
                "title": (values("title") or [""])[0],
                "route": "|".join(route),
                "rows": " ".join(members),
                "screen": action,
            }
        )
    assert len(output) == len({r["record"] for r in output})
    assert sum(len(r["rows"].split()) for r in output) == len(src)
    save("inventory.csv", output)
    print(
        "Source rows",
        len(src),
        "clusters",
        len(output),
        "by first source",
        collections.Counter(r["route"].split("|")[0] for r in output),
    )
    print(
        "Dec-validation coverage",
        collections.Counter(
            r["route"].split("|")[0] for r in output if "Dec-validation" in r["route"]
        ),
    )
    print(
        "Pending",
        sum(r["screen"] == "pending" for r in output),
        "with PMC",
        sum(bool(r["pmcid"]) for r in output),
    )
    print("No title", sum(not r["title"] for r in output))
    return output


if __name__ == "__main__":
    create()
