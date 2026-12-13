"""Check coverage, paired case flags and patient groupings locally. Requires Python 3.10+."""

import csv
import gzip
import hashlib
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[1] / "literature/emc-census-2026-09-12"


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def check_trials():
    a = rows("lung/evidence.csv")
    b = rows("broader/evidence.csv")
    prior = rows("../2026-12-13-emc-validation/outcomes.csv")
    index = {x["id"]: x["source"] for x in a + b}
    assert len(a + b) == len(index) == len(prior) == 34
    assert index == {x["id"]: x["source"] for x in prior}
    print("Reconciled all 34 previous entries once, by ID and article.")


def check_history():
    f = ARCHIVE / "anthracycline-2013-tables.json"
    info = json.loads((HERE / "history/sources.json").read_bytes())
    receipt = next(
        x for x in info["sources"] if x.get("repo_path", "").endswith(f.name)
    )
    assert digest(f) == receipt["sha256"]
    labels, *data = json.loads(f.read_bytes())["tables"]["T2"]
    assert labels[7:9] == [
        "Site of relapse at the time of chemotherapy",
        "RECIST evaluation",
    ]
    groups = defaultdict(Counter)
    for row in data:
        sites = set(row[7].split(", "))
        group = (
            "lung alone"
            if sites == {"lung"}
            else "mixed"
            if "lung" in sites
            else "other"
        )
        groups[group][row[8]] += 1
    assert groups == {
        "lung alone": {"SD": 2, "PD": 2},
        "mixed": {"SD": 1, "PD": 1, "PR": 3, "NV": 1},
        "other": {"PR": 1},
    }
    print("2013 overall scan results by starting site", dict(groups))


def check_discovery():
    q = json.loads((HERE / "search/queries.json").read_bytes())
    decisions = rows("search/decisions.csv")
    result = rows("search/discovery.csv")
    articles = json.loads((HERE / "search/articles.json").read_bytes())
    assert all(
        int(q[k]["count"]) == len(set(q[k]["idlist"]))
        for k in ("ti", "narrow", "spelling")
    )
    assert [x["pmid"] for x in decisions if x["origin"] == "PubMed"] == q["ti"][
        "idlist"
    ]
    assert {r["pmcid"] for r in result} == {
        "PMC" + i for k in ("narrow", "spelling") for i in q[k]["idlist"]
    }
    assert len(result) == len({x["pmcid"] for x in result}) == 646
    assert all(x["decision"] and x["source"].startswith("https://") for x in decisions)
    by_pmc = {r["pmcid"]: r for r in decisions if r["pmcid"]}
    assert len(by_pmc) == 55 and len(decisions) == 65
    assert set(articles) == {
        r["pmcid"] for r in decisions if r["material"] == "article"
    }
    pages = {}
    for r in result:
        key = r["pmcid"]
        if r["stage"] == "unresolved":
            assert not any(r[c] for c in ("title", "source", "sha256"))
            continue
        assert r["title"] and len(r["sha256"]) == 64
        if r["stage"].startswith("archived"):
            file = ARCHIVE / "sources" / r["source"]
            if file not in pages:
                data = json.loads(gzip.decompress(file.read_bytes()))["resultList"][
                    "result"
                ]
                pages[file] = (
                    digest(file),
                    {(x.get("pmcid"), x.get("title")) for x in data},
                )
            assert r["sha256"] == pages[file][0] and (key, r["title"]) in pages[file][1]
        if "myxoid chondrosarcoma" in r["title"].lower():
            assert key in by_pmc
        if key in by_pmc:
            assert r["stage"] in {"examined", "archived abstract"}
        if key in articles:
            assert (
                r["sha256"] == articles[key]["sha256"]
                and r["source"] == articles[key]["url"]
            )
    assert Counter(r["stage"] for r in result) == {
        "unresolved": 54,
        "archived title": 136,
        "archived abstract": 6,
        "examined": 49,
        "other title": 401,
    }
    assert Counter(r["origin"] for r in decisions) == {
        "PubMed": 23,
        "PMC title": 36,
        "Archived title": 6,
    }
    assert {k for k, r in by_pmc.items() if r["observation"] == "different sites"} == {
        "PMC12660641",
        "PMC9831112",
    }
    print(
        "65 dispositions including 23 PubMed hits. PMC titles unresolved for 54 of 646."
    )


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Run without Python optimization so assertions execute")
    for child in ("lung", "growth", "broader"):
        subprocess.run([sys.executable, "-B", "check.py"], cwd=HERE / child, check=True)
    check_trials()
    check_history()
    check_discovery()
