"""Check tier boundaries, coverage, rank provenance and optional OpenAlex source bytes."""

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from unittest.mock import patch

import track
from tiers import ranking, recent, route


def boundaries():
    assert recent("2021", date(2021, 12, 15)) == "No"
    assert recent("2021", date(2021, 12, 16)) == "Yes"
    assert recent("2026", date(2026, 12, 15)) == "Yes"
    assert recent("2026", date(2026, 12, 16)) == "No"
    assert recent("2021", None) == recent("", None) == "Unknown"
    assert recent("2023", date(2020, 1, 1)) == "No"
    assert recent("2027", date(2026, 12, 1)) == "Yes"
    lead = {
        "status": "Pending",
        "eligibility": "Pending",
        "clinical": "No",
        "title": "Marker",
        "paired": "Yes",
    }
    focus = {"focus": "Yes", "role": "assess"}
    assert route(lead, focus, 100, "No", False, "")[0] == "Tier 2"
    assert route(lead, focus, 101, "No", False, "")[0] == "Tier 3"
    assert route(lead, focus, None, "No", False, "")[0] == "Unassigned"
    assert route(lead, focus, 1, "Yes", True, "")[0] == "Tier 1"
    assert route(lead, focus | {"role": "clinical"}, 5, "Yes", False, "")[0] == "Tier 1"
    assert (
        route(lead, focus | {"role": "foundation"}, None, "No", False, "")[0]
        == "Tier 2"
    )
    assert (
        route(lead | {"status": "Excluded"}, focus, 1, "Yes", True, "")[0] == "Excluded"
    )
    assert (
        route(
            lead | {"title": "Extraskeletal myxoid chondrosarcoma survival"},
            {},
            None,
            "No",
            False,
            "",
        )[0]
        == "Tier 1"
    )
    assert (
        route(
            lead | {"title": "Soft tissue sarcoma trial"}, {}, None, "Yes", False, "NN"
        )[0]
        == "Tier 3"
    )
    assert (
        route(lead | {"title": ""}, {}, None, "Unknown", False, "")[0] == "Unassigned"
    )
    test = track.Catalogue()
    test.records = {k: lead for k in ("A", "B", "C")}
    x = {
        "work": "https://openalex.org/W3",
        "citations": "0",
        "publication_date": "2001-06-02",
    }
    assert ranking({"C": x, "B": x | {"work": "https://openalex.org/W2"}}, test) == {
        "B": 1,
        "C": 2,
    }
    try:
        ranking({"A": x, "C": x}, test)
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate citation identifiers accepted")


def check_flags(root, cat):
    """Rebuild the record-to-problem relation directly from dated evidence."""
    expected = defaultdict(set)
    full_roots, all_roots = set(), set()
    for path in (root.parent / "analyses").glob("20??-??-??-emc-*/evidence.csv"):
        if path.parent.name < track.BASE:
            continue
        for check in track.read(path):
            if (
                check["id"] in track.WITHDRAWN
                or check["status"] != "conflict_as_printed"
            ):
                continue
            record = cat.resolve(check["record"], check["report"])
            row = cat.records[record]
            if (
                check["stream"] in {"primary", "secondary"}
                and row["eligibility"] == "Eligible"
            ):
                expected[record].add(check["root"])
                all_roots.add(check["root"])
                if row["status"] == "Fully audited":
                    full_roots.add(check["root"])
    assert {key for key, r in cat.records.items() if r["flagged"] == "Yes"} == set(
        expected
    )
    for key, r in cat.records.items():
        ids = r["flag_roots"].split("|") if r["flag_roots"] else []
        assert ids == sorted(expected.get(key, set()))
    priority = {k for k in expected if cat.records[k]["tier"] in ("Tier 1", "Tier 2")}
    roots = {root for k in priority for root in expected[k]}
    audited = {
        root
        for k in priority
        if cat.records[k]["status"] == "Fully audited"
        for root in expected[k]
    }
    print(
        "Historical definition, raw priority conflicts",
        len(priority),
        "roots",
        len(roots),
        "in full audits",
        len(audited),
        "partial only",
        len(roots - audited),
    )
    print(
        "Raw inventory conflict records",
        len(expected),
        "distinct roots",
        len(all_roots),
        "in full audits",
        len(full_roots),
        "other roots",
        len(all_roots - full_roots),
    )


def verify(root, raw=None):
    boundaries()
    cat = track.Catalogue()
    with patch.object(track, "Catalogue", return_value=cat):
        rows, _ = track.collect(root)
    assert rows == track.read(root / track.LEDGER)
    check_flags(root, cat)
    assert len(rows) == len({x["record"] for x in rows})
    scopes = {
        cat.resolve(s["record"])
        for s in track.read(root / "tier_scope.csv")
        if s["focus"] == "Yes"
    }
    data = track.read(
        root / "citation_counts.csv",
        "record",
        "work",
        "citations",
        "publication_date",
        "query",
    )
    src = json.loads((root / "citation_sources.json").read_text())
    for r in src["requests"].values():
        assert r["url"].startswith("https://api.openalex.org/works?filter=")
        assert re.fullmatch("[0-9a-f]{64}", r["sha256"])
        assert r["retrieved"][:10] == src["snapshot"]
    atlas = {cat.resolve(m["record"]): m for m in data}
    assert len(atlas) == len(data) and set(atlas) <= scopes
    original = root.parent / "analyses/2026-12-16-emc-systematic/inventory.csv"
    links = {
        cat.resolve(m["record"]): set(m["openalex"].split("|"))
        for m in track.read(original)
        if m["openalex"]
    }
    ranked = sorted(
        (k for k in atlas if cat.records[k]["status"] != "Excluded"),
        key=lambda k: (-int(atlas[k]["citations"]), k),
    )
    for position, k in enumerate(ranked, 1):
        row = cat.records[k]
        assert (
            int(row["citation_rank"]) == position
            and row["citations"] == atlas[k]["citations"]
        )
        if position <= 100:
            assert row["tier"] in ("Tier 1", "Tier 2"), k
    for row in rows:
        k = row["record"]
        assert (row["tier"] == "Excluded") == (row["status"] == "Excluded")
        if k not in atlas:
            assert row["citations"] == row["citation_rank"] == ""
        if k in scopes and row["recent"] == "Yes" and row["status"] != "Excluded":
            assert row["tier"] in ("Tier 1", "Tier 2"), k
        if row["targeted"] == "Yes":
            assert row["tier"] == "Tier 3" and row["tier_review"] == "Reviewed"
    if raw:
        lookup = {}
        for file, receipt in src["requests"].items():
            body = (raw / file).read_bytes()
            assert hashlib.sha256(body).hexdigest() == receipt["sha256"], file
            result = json.loads(body)
            assert result["meta"]["count"] == len(result["results"])
            lookup[file] = {m["id"]: m for m in result["results"]}
        for k, t in atlas.items():
            m = lookup[t["query"]][t["work"]]
            assert (
                str(m["cited_by_count"]) == t["citations"]
                and m["publication_date"] == t["publication_date"]
            )
            wid = m["id"].split("/")[-1]
            if wid not in links.get(k, set()):
                assert (
                    cat.resolve(
                        (m.get("doi") or "").removeprefix("https://doi.org/"),
                        (m["ids"].get("pmid") or "").split("/")[-1],
                        wid,
                    )
                    == k
                )
    print(
        "Focused pool",
        len(scopes),
        "with citation data",
        len(data),
        "top 100 by tier",
        Counter(cat.records[k]["tier"] for k in ranked[:100]),
    )
    print(
        "Verified routing, date boundaries, eligibility separation and citation order.",
        "Original responses verified." if raw else "Offline ledger check.",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw", type=Path)
    verify(track.HERE, parser.parse_args().raw)
