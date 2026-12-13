"""Recompute each query's intersection with the frozen search and verify matched reports."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
A = HERE.parents[1]
SURVEY = A / "2026-12-13-emc-trials/survey"
VALIDATION = A / "2026-12-13-emc-validation"


def rows(file):
    with file.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(raw=None):
    queries = json.loads((HERE / "searches.json").read_bytes())
    frame = {r["pmcid"]: r for r in rows(SURVEY / "frame.csv") if r["core"] == "1"}
    prior = {
        r["source"].rstrip("/").split("/")[-1]: r["id"]
        for r in rows(VALIDATION / "outcomes.csv")
        if "pmc.ncbi.nlm.nih.gov/articles/PMC" in r["source"]
    }
    targets = {k for k in frame if prior.get(k) in {"CAB", "JP", "IM1", "SOR", "LI"}}
    assert targets == {
        r["pmcid"]
        for r in rows(VALIDATION / "reread/assessments.csv")
        if r["deep"] == "E"
    }
    strict = targets - {"PMC11443219"}
    weaker = targets | {"PMC9187109", "PMC7489365"}
    assert len(frame) == 659 and len(prior) == 29 and len(targets) == 5
    sets = {}
    for db in ["pubmed", "pmc"]:
        scope = (
            {r["pmid"]: k for k, r in frame.items()}
            if db == "pubmed"
            else {k[3:]: k for k in set(frame) | set(prior)}
        )
        assert len(set(scope.values()) & frame.keys()) == 659
        assert "" not in scope
        for idx in range(3):
            prefix = db + str(idx)
            parts = [(k, r) for k, r in queries.items() if k.split("_")[0] == prefix]
            assert len(parts) == (16 if idx == 2 else 1)
            covered = set()
            combined = set()
            for _, r in parts:
                assert parse_qs(urlsplit(r["url"]).query)["db"] == [db]
                subset = set(re.findall(r"(\d+)\[uid\]", r["query"]))
                found = set(r["ids"])
                if idx == 2:
                    assert found <= subset and not (covered & subset)
                    covered.update(subset)
                combined.update(found)
            if idx == 2:
                assert scope.keys() <= covered
            sets[prefix] = {scope[i] for i in combined if i in scope}
            if idx:
                assert sets[db + str(idx - 1)] <= sets[prefix]
    for key in ["short", "prior"]:
        sets[key] = {"PMC" + i for i in queries[key]["ids"]}
    assert sets["prior"] == {
        r["pmcid"] for r in rows(SURVEY / "frame.csv") if r["clinical"] == "1"
    }
    assert sets["short"] <= sets["prior"]
    assert sets["short"] & frame.keys() == sets["pmc0"] & frame.keys()
    counts = []
    for key, s in sets.items():
        matched = s & frame.keys()
        row = [
            key,
            len(matched),
            len(matched & targets),
            len(matched & strict),
            len(matched & weaker),
        ]
        print(*row)
        counts.append(row)
    assert counts[:3] == [["pubmed" + str(i), 3, 2, 2, 2] for i in range(3)]
    assert counts[3:] == [
        [name, n, 5, 4, 7]
        for name, n in [
            ("pmc0", 38),
            ("pmc1", 44),
            ("pmc2", 45),
            ("short", 38),
            ("prior", 39),
        ]
    ]
    assert sets["pubmed0"] == {
        k for k, r in frame.items() if r["title_abstract_hit"] == "1"
    }
    assert (sets["pmc2"] & frame.keys()) - {
        k for k, r in frame.items() if r["content_hit"] == "1"
    } == {"PMC10598203", "PMC6886464"}
    assert set(prior) - sets["short"] == {"PMC9092704", "PMC8541972"}
    assert set(prior) - sets["prior"] == {"PMC9092704"}
    assert (queries["short"]["count"], queries["prior"]["count"]) == (293, 317)
    for name, r in queries.items():
        assert r["count"] == len(set(r["ids"])) == len(r["ids"])
        assert parse_qs(urlsplit(r["url"]).query)["term"] == [r["query"]]
        assert not any((r["errors"] or {}).values())
        if raw:
            b = (raw / name).read_bytes()
            assert hashlib.sha256(b).hexdigest() == r["sha256"]
            assert json.loads(b)["esearchresult"]["idlist"] == r["ids"]
    records = [
        [
            pm,
            frame.get(pm, {}).get("pmid", ""),
            int(pm in frame),
            prior.get(pm, ""),
            *[int(pm in hits) for hits in sets.values()],
        ]
        for pm in sorted(set(frame) | prior.keys())
        if pm in prior or any(pm in hits for hits in sets.values())
    ]
    return [["pmcid", "pmid_in_frame", "in_659", "index_key", *sets.keys()], *records]


if __name__ == "__main__":
    data = check(
        Path(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] != "--save" else None
    )
    if "--save" in sys.argv:
        with (HERE / "matches.csv").open("w", encoding="utf-8", newline="") as out:
            csv.writer(out, lineterminator="\n").writerows(data)
    else:
        with (HERE / "matches.csv").open(encoding="utf-8", newline="") as f:
            assert list(csv.reader(f)) == [[str(x) for x in row] for row in data]
