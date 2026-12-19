"""Offline tests for the priority retrieval cache. No scientific routing here."""

import tempfile
from pathlib import Path
from unittest.mock import MagicMock, patch

import alternatives as alt
import retrieve as v
from public_copies import (
    archive_batch,
    leads,
    location_key,
    new_links,
    query_batch,
    requests_for,
)


def check_routes():
    a = "https://api.crossref.org/works/10.5580%2F1ECA"
    b = "https://api.crossref.org/works/10.5580/1eca"
    assert location_key(a) == location_key(b)
    old = {"url": b, "record": "a"}
    fresh = {"url": "https://example.org/Main.pdf", "record": "a"}
    assert list(new_links([old, fresh, fresh], {location_key(a)})) == [fresh]
    page = {
        "available": True,
        "status": "200",
        "url": "http://web.archive.org/web/20240912200245/https://example.org/file.pdf",
    }
    result = list(leads("archive", {"archived_snapshots": {"closest": page}}))
    assert result == [
        (
            "archive version lead",
            "https://web.archive.org/web/20240912200245id_/https://example.org/file.pdf",
        )
    ]
    assert list(leads("archive", {"archived_snapshots": {}})) == []
    assert location_key("https://example.org/File.pdf") != location_key(
        "https://example.org/file.pdf"
    )
    assert location_key("https://doi.org/10.1234/a") != location_key(
        "https://doi.org/10.1234/a.2"
    )
    with tempfile.TemporaryDirectory() as root:
        cache = v.Cache(Path(root))
        with patch.object(
            v.web, "urlopen", side_effect=AssertionError("repeat request")
        ):
            assert (
                query_batch(cache, [("x", "S2", a)], {location_key(b)}, True)[0][3]
                == "prior receipt"
            )
    with tempfile.TemporaryDirectory() as root:
        cache = v.Cache(Path(root))
        for variant, license_id in [(a, "CCBY"), (b, "")]:
            cache.add(
                variant,
                {"status": "200", "api": True},
                (
                    '{"paperId":"1","openAccessPdf":{"license":"' + license_id + '"}}'
                ).encode(),
            )
            res = [
                (
                    "a",
                    "S2",
                    variant,
                    "200",
                    "S2 public copy",
                    "https://example.org/file.pdf",
                )
            ]
            assert bool(list(archive_batch(cache, res))) == bool(license_id)
    assert {x[1] for x in requests_for("key", "2022", "10.1/abc", "")} == {
        "S2",
        "biorxiv",
        "medrxiv",
    }
    assert {x[1] for x in requests_for("key", "2010", "10.1/abc", "")} == {"S2"}
    assert list(requests_for("key", "2010", "", "")) == []
    assert list(leads("biorxiv", {"collection": []})) == []
    assert list(
        leads("medrxiv", {"collection": [{"preprint_doi": "10.1101/123"}]})
    ) == [("medrxiv version lead", "https://doi.org/10.1101/123")]
    assert list(leads("S2", {"openAccessPdf": {"url": ""}})) == []
    assert (
        len(
            list(
                leads(
                    "S2",
                    {
                        "openAccessPdf": {"url": "https://example.org/file.pdf"},
                        "externalIds": {"ArXiv": "2011.00001"},
                    },
                )
            )
        )
        == 2
    )


def check_independent_routes():
    values = ["10.1002/a,b(2)<a:b>+x", "10.1234/another"]
    for service in ("Crossref", "OpenAIRE", "HAL"):
        assert alt.unpack(alt.queries(service, values)) == (service, values)
    title = "日本語 & EMC"
    assert alt.unpack(alt.queries("title", [title])) == ("title", [title])
    assert (
        alt.title_key("Case report of EMC.", "1999")
        == alt.title_key("CASE REPORT OF EMC", "1999")
        != alt.title_key("Case report of EMC", "2000")
    )
    assert not alt.title_key("EMC", "2020")
    assert not alt.title_key("A case report of EMC", "")
    wanted = {s: dict.fromkeys([title] if s == "title" else values) for s in alt.LIMITS}
    with tempfile.TemporaryDirectory() as root:
        cache = v.Cache(Path(root))

        def answer(address, *args, **kwargs):
            reply = {"status": "429" if address.startswith(alt.OPENAIRE) else "200"}
            cache.refs[address] = reply
            return reply

        with patch.object(cache, "get", side_effect=answer) as request:
            alt.request_index(cache, wanted, True)
            assert [alt.unpack(call.args[0])[0] for call in request.call_args_list] == [
                "OpenAIRE",
                "HAL",
                "Crossref",
            ]
            request.reset_mock()
            alt.request_index(
                cache,
                {s: {values[0]: None} if s != "title" else {} for s in wanted},
                True,
            )
            request.assert_not_called()
    obj = {
        "pid": {"@classid": "pmid", "$": "123"},
        "children": {
            "instance": [
                {
                    "url": {"$": "https://example.org/file.pdf"},
                    "accessright": {"@classid": "OPEN"},
                },
                {
                    "url": {"$": "https://example.org/closed.pdf"},
                    "accessright": {"@classid": "CLOSED"},
                },
            ]
        },
    }
    data = {
        "response": {
            "results": {"result": {"metadata": {"oaf:entity": {"oaf:result": obj}}}}
        }
    }
    assert list(alt.extract("title", data)) == [
        (["123"], ["https://example.org/file.pdf"])
    ]


def check_verification_stop():
    host = "check.example.org"
    destination = "redirect.example.org"
    address = "https://" + host + "/test"
    page = b"<html><title>Making sure you&#39;re not a bot!</title></html>"
    assert v.verification_page(page)
    assert v.verification_page(b"<html><head><title>Request Rejected</title></head>")
    assert not v.verification_page(
        b"<html><title>Request rejected by a journal</title>"
    )
    assert v.verification_page(b"<html><TITLE> Just a moment... </TITLE></html>")
    assert not v.verification_page(b"<html><title>EMC</title>robot check</html>")
    assert not v.verification_page(b"%PDF-1.7 <html><title>robot check</title>%%EOF")
    with (
        tempfile.TemporaryDirectory() as tmp,
        patch.object(v.Cache, "paused_hosts", set()),
        patch.object(v.shutil, "disk_usage", return_value=MagicMock(free=10**9)),
        patch.object(v.time, "sleep"),
        patch.object(v.web, "urlopen") as fetch,
    ):
        response = fetch.return_value.__enter__.return_value
        response.url = "https://" + destination + "/check"
        response.status = 200
        response.read.return_value = page
        pool = v.Cache(Path(tmp))
        row = pool.get(address, online=True, api=True)
        assert row["status"] == "verification challenge"
        assert row["sha256"] == v.digest(page) and pool.verify(row) is None
        reopened = v.Cache(Path(tmp))
        assert reopened.get(address) == row
        for name in (host, destination):
            assert (
                reopened.get("https://" + name + "/next", online=True)["status"]
                == "deferred"
            )
        fetch.assert_called_once()


def check():
    check_verification_stop()
    check_independent_routes()
    check_routes()
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        cache = v.Cache(base / "pool")
        address = "https://example.org/one"
        alt = "https://example.org/two"
        b = b"%PDF-1.4\n%%EOF\n"
        assert v.kind(b) == "PDF" and v.kind(b[:-7]) == "truncated"
        assert v.kind(b"<article><body>text</body></article>") == "XML"
        assert v.kind(b"<html><article><body>text</body></article></html>") == "HTML"
        cache.add(address, {"status": "200"}, b)
        cache.add(alt, {"status": "200"}, b)
        failed = "https://example.org/missing"
        cache.add(failed, {"status": "403"})
        assert len(list(cache.files.iterdir())) == 1
        reopened = v.Cache(cache.path)
        with patch.object(
            v.web, "urlopen", side_effect=AssertionError("unexpected network access")
        ):
            assert reopened.verify(reopened.get(address, True)) == b
            assert reopened.get(failed, True)["status"] == "403"
            assert reopened.get("https://example.org/new")["status"] == "untried"
            ledger = base / "progress.csv"
            ledger.write_text(
                "record,tier,status,next_step,source\na,Tier 1,Partial,recheck,public\nb,Tier 2,Inaccessible,retry,public\nc,Tier 1,Fully audited,done,public\nd,Tier 3,Pending,later,public\ne,Tier 2,Excluded,done,public\nf,Tier 1,Pending,obtain,public\n"
            )
            with patch.object(
                v,
                "routes",
                return_value={
                    "a": {address: "pdf", alt: "mirror"},
                    "b": {failed: "gap"},
                    "f": {},
                },
            ):
                v.run(reopened, False, ledger=ledger)
            rows = v.read(reopened.path / "queue.csv")
            assert [x["record"] for x in rows] == ["a", "b", "f"]
            assert [x["routes"] for x in rows] == ["2", "1", "0"]
            assert [x["prior"] for x in rows] == ["Partial", "Inaccessible", "Pending"]
            assert len(v.read(reopened.path / "routes.csv")) == 3
        (cache.files / v.digest(b)).write_bytes(b"changed")
        try:
            reopened.get(address)
        except ValueError:
            pass
        else:
            raise AssertionError("accepted changed copy")
        print(
            "Verified offline caching, zero-route records, scope, deduplication, failures and integrity."
        )


if __name__ == "__main__":
    check()
