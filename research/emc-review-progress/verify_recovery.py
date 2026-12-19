"""Offline checks of identifier joins, one-paper packets and free-only retrieval."""

import io
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import hosted as h
import recover
import retrieve
import track

URL = h.FILE + "W123.pdf"
PDF = b"%PDF-1.4\nsynthetic test only\n%%EOF"
DOC = {
    "id": "https://openalex.org/W123",
    "ids": {"pmid": "https://pubmed.ncbi.nlm.nih.gov/1"},
    "content_urls": {"pdf": URL},
    "has_content": {"pdf": True},
}


class Reply(io.BytesIO):
    def __init__(self, data=b"", status=200):
        super().__init__(data)
        self.status = status
        self.url = "https://api.openalex.org/works"
        self.headers = {"Retry-After": "180"}


def check_lookup(pool):
    assert list(h.identifiers("DOI:10.1010/123456", {})) == [("doi", "10.1010/123456")]
    assert not list(h.identifiers("https://example.org/W123", {}))
    assert not list(h.identifiers("https://example.org/123", {}))
    for hold in retrieve.read(h.HERE / "openalex_held.csv"):
        if hold["reject_doi"]:
            ids = dict(h.identifiers(hold["record"], h.inventory()[hold["record"]]))
            assert ids.get("doi") != hold["reject_doi"] and "pmid" in ids
    assert not h.pdf_url(dict(DOC, content_urls={"pdf": URL + "?key=secret"}))
    assert not h.pdf_url(dict(DOC, id="https://openalex.org/W234"))
    cache = h.Cache(pool.path / "hosted-index")
    group = h.query("openalex", ["W123", "W345"])
    cache.add(
        group,
        {"status": "200", "api": True},
        json.dumps({"results": [dict(DOC, content_urls=None)]}).encode(),
    )
    requested = {
        "x": [("openalex", "W123"), ("pmid", "1")],
        "y": [("openalex", "W345")],
        "z": [("pmid", "2")],
    }
    with (
        patch.object(retrieve.time, "sleep"),
        patch.object(
            retrieve.web,
            "urlopen",
            return_value=Reply(json.dumps({"results": [DOC]}).encode()),
        ) as req,
    ):
        results, _, _ = h.lookup(pool, requested, True)
        req.assert_called_once()
        assert h.unpack(req.call_args.args[0]) == [("pmid", "1"), ("pmid", "2")]
    assert len(results["x"]) == 1 and h.pdf_url(results["x"][0]) == URL
    assert not results["z"] and not results["y"]
    assert h.lookup(pool, {"z": requested["z"]}, True)[0]["z"] == []


def check_download(pool):
    key = pool.path / "test-key"
    key.write_text("fixture-only")
    limits = {
        "daily_budget_usd": 1,
        "daily_remaining_usd": 0.02,
        "prepaid_balance_usd": 0,
        "endpoint_costs_usd": {"content": 0.01},
    }

    def budget(**change):
        return Reply(json.dumps({"rate_limit": dict(limits, **change)}).encode())

    for invalid in (
        {"prepaid_balance_usd": 1},
        {"daily_remaining_usd": 0},
        {"daily_budget_usd": 2},
        {"endpoint_costs_usd": {}},
    ):
        with patch.object(h, "authorized", return_value=budget(**invalid)) as ask:
            h.download(pool, [URL], True, key)
            ask.assert_called_once_with(h.LIMITS, "fixture-only")
            assert URL not in pool.refs
    with patch.object(h, "authorized", side_effect=[budget(), Reply(PDF)]) as ask:
        assert h.download(pool, [URL, URL], True, key) == "finished"
        assert ask.call_count == 2
    assert pool.verify(pool.refs[URL]) == PDF
    with patch.object(
        h, "authorized", side_effect=AssertionError("duplicate download")
    ):
        h.download(pool, [URL], True, key)
    assert "fixture-only" not in pool.index.read_text()
    with patch.object(
        h, "authorized", side_effect=[budget(), Reply(b"login", 429)]
    ) as ask:
        result = h.download(pool, [URL, h.FILE + "W456.pdf"], True, key, {URL})
        assert result == "paused 429" and ask.call_count == 2
        assert pool.refs[URL]["prior_object"] == retrieve.digest(PDF)
    assert h.Cache(pool.path).paused("content.openalex.org")
    assert not h.NoRedirect().redirect_request(None, None, None, None, None, None)


def check_packets(pool):
    cat = track.Catalogue()
    cat.register({"record": "PMID:1", "doi": "10.1/xx"})
    q = {
        n: {
            "record": n,
            "tier": "Tier 1",
            "title": n,
            "status": "Partial",
            "text_link": "link",
            "source": "source",
            "evidence": "prior",
            "next_step": "check",
            "text_on_hand": "Unconfirmed" if n == "C" else "Yes",
        }
        for n in "ABC"
    }
    links = [
        {
            "record": n,
            "need": "table",
            "identifier": "10.1/xx",
            "url": "",
            "source": "proof",
        }
        for n in "ABD"
    ]
    needs = list(recover.requests(q, cat, links))
    assert {r["record"] for r in needs} == set("ABC")
    assert [r["target"] for r in needs if r["role"] == "support"] == ["PMID:1"] * 2
    files = {"A": {"path": "first"}, "PMID:1": {"path": "shared"}}
    rows = list(recover.stage(pool, needs, files, False, set(), Path("unused")))
    q["A"].update(
        audit_outcome="Blocked",
        review_action="Await new evidence",
        review_locator="p2",
        gap="Table",
        materiality="Cannot determine population",
    )
    recover.handoffs(pool, q, files, rows, {"A": "Superseded gap"})
    papers = retrieve.read(pool.path / "papers.csv")
    assert [(p["record"], p["local"]) for p in papers] == [
        ("A", "Yes"),
        ("B", "Missing"),
    ]
    for p in papers:
        packet = json.loads(Path(p["packet"]).read_text())
        assert len(packet["support"]) == 1
        assert packet["support"][0]["record"] == p["record"]
        assert packet["support"][0]["path"] == "shared"
        assert packet["status"] == "Partial"
        if p["record"] == "A":
            assert p["review_action"] == packet["review_action"] == "Await new evidence"
            assert not packet["earlier_gap"] and packet["gap"] == "Table"


def check_targets():
    rows = retrieve.read(h.HERE / "dependencies.csv", "record", "source", "need")
    keys = set()
    for r in rows:
        key = tuple(r.values())
        assert key not in keys
        keys.add(key)
        path, anchor = r["source"].split("#", 1)
        source = (h.HERE.parents[1] / path).read_text()
        if anchor.startswith("L") and anchor[1:].isdigit():
            line = source.splitlines()[int(anchor[1:]) - 1]
            assert not r["url"] or r["url"] in line
        else:
            assert anchor in source, anchor
        assert r["url"] or list(h.identifiers(r["identifier"], {}))


if __name__ == "__main__":
    with (
        tempfile.TemporaryDirectory() as d,
        patch.object(retrieve.web, "urlopen", side_effect=AssertionError("network")),
    ):
        pool = h.Cache(Path(d))
        check_lookup(pool)
        check_packets(pool)
        check_targets()
        check_download(pool)
    print(
        "Verified exact matches, reuse, one-paper handoffs, provenance, free limits and stops."
    )
