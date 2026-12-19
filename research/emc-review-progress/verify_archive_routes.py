"""Exercise public archive discovery entirely offline using synthetic receipts."""

import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import archive_routes as a
import retrieve

SOURCE = "https://academic.oup.com/ajcp/article-pdf/112/2/189/123/A.pdf"
OTHER = SOURCE.replace("/123/", "/456/")
OLD = "https://ajcp.oxfordjournals.org/content/112/2/189.full.pdf"
SNAP = "https://web.archive.org/web/20230301122000/"


def response(target, status=200):
    page = {"available": True, "status": status, "url": SNAP + target}
    return json.dumps({"archived_snapshots": {"closest": page}}).encode()


def fixture(pool):
    (pool.path / "queue.csv").write_text(
        "record,tier,prior,text_on_hand\nPMID:1,Tier 1,Partial,Unconfirmed\n"
        "b,Tier 3,Pending,Unconfirmed\nc,Tier 2,Pending,Yes\n"
        "d,Tier 1,Excluded,Unconfirmed\n"
    )
    (pool.path / "routes.csv").write_text(
        "record,url\n"
        + "".join(
            f"{k},https://doi.org/10.1000/TEST\n" for k in ("PMID:1", "b", "c", "d")
        )
    )
    (pool.path / "progress.csv").write_text("record,year\nPMID:1,2016\n")
    cache = a.Cache(pool.path / "alternatives")

    def result(pmid, right, address):
        obj = {
            "pid": [
                {"@classid": "pmid", "$": pmid},
                {"@classid": "doi", "$": "10.1000/test"},
            ],
            "children": {
                "instance": {"accessright": {"@classid": right}, "url": {"$": address}}
            },
        }
        return {"metadata": {"oaf:entity": {"oaf:result": obj}}}

    docs = [
        result("1", "OPEN", SOURCE),
        result("1", "OPEN", SOURCE),
        result("1", "CLOSED", SOURCE.replace("A.pdf", "B.pdf")),
        result("2", "OPEN", "https://teikyo-u.repo.nii.ac.jp/records/42"),
        result("1", "OPEN", SOURCE + "?token=private"),
        result("1", "OPEN", SOURCE.replace("https://", "https://user@")),
    ]
    cache.add(
        a.OPENAIRE + "doi=10.1000/test",
        {"status": "200", "api": True},
        json.dumps({"response": {"results": {"result": docs}}}).encode(),
    )
    items = [
        {
            "DOI": "10.1000/test",
            "link": [
                {"URL": u, "content-version": "vor"}
                for u in (
                    OTHER,
                    OTHER.replace("A.pdf", "B.pdf"),
                    "https://www.cjcrcn.org/pdf/Test.pdf",
                )
            ],
        }
    ]
    cache.add(
        a.CROSSREF + "filter=doi:10.1000/test",
        {"status": "200", "api": True},
        json.dumps({"message": {"items": items}}).encode(),
    )


def check(pool):
    fixture(pool)
    assert a.file_key(OTHER) != a.file_key(OTHER.lower())
    assert a.request_key(
        a.archive_request("https://host/doi/pdf/10.1000/WORD%3A1")
    ) == a.request_key(a.AVAILABILITY + "url=host/doi/pdf/10.1000/word:1")
    assert a.snapshot(response(OTHER), SOURCE) == ("check response", "")
    assert a.snapshot(response(SOURCE + "#fragment"), SOURCE) == ("check response", "")
    assert (
        a.snapshot(response("https://www.host/file.pdf"), "https://host/file.pdf")[0]
        == "capture"
    )
    assert (
        a.snapshot(response("https://host.evil/file.pdf"), "https://host/file.pdf")[0]
        == "check response"
    )
    assert list(
        a.legacy("https://cebp.aacrjournals.org/content/cebp/29/11/2351.full.pdf")
    ) == ["https://cebp.aacrjournals.org/content/29/11/2351.full.pdf"]
    assert list(
        a.legacy("https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/AID-CNCR123")
    ) == ["https://acsjournals.onlinelibrary.wiley.com/doi/pdf/10.1002/AID-CNCR123"]
    assert a.snapshot(response(SOURCE, 403), SOURCE) == ("unavailable", "")
    assert a.snapshot(b"<html>", SOURCE) == ("check response", "")
    assert a.snapshot(b'{"archived_snapshots":{}}', SOURCE) == ("no capture", "")

    pool.add(SNAP + SOURCE, {"status": "200"}, b"<html>not a PDF</html>")
    prior = a.Cache(pool.path / "public-index")
    prior.add(a.AVAILABILITY + "url=" + a.url.quote(SOURCE, safe=""), {"status": "429"})
    cache = a.Cache(pool.path / "alt-archives")
    cache.add(a.archive_request(OTHER), {"status": "200", "api": True}, response(OTHER))
    cache.add(
        a.archive_request(SOURCE) + "&timestamp=20161231",
        {"status": "200", "api": True},
        response(SOURCE),
    )
    a.run(pool, False)
    checks = a.read(pool.path / "archive_checks.csv")
    assert {r["record"] for r in checks} == {"PMID:1"}
    assert {(r["source"], r["status"]) for r in checks} == {
        (OLD, "deferred"),
        (SOURCE, "prior receipt"),
        (SOURCE, "known capture"),
        (OTHER, "capture"),
    }
    links = a.read(pool.path / "archive_links.csv")
    assert len(links) == 1 and links[0]["url"] == SNAP[:-1] + "id_/" + OTHER
    assert links[0]["crossref"] and links[0]["openaire"]
    pool.add(links[0]["url"], {"status": "200"}, b"<html>check</html>")
    a.run(pool, False)
    assert not a.read(pool.path / "archive_links.csv")

    def blocked(self, query, online, api):
        assert query == a.archive_request(OLD) and online and api
        return self.add(query, {"status": "429", "api": True})

    pending = [
        ("A", "route", OLD, "proof", "", ""),
        ("B", "route", OLD + "2", "proof", "", ""),
    ]
    with (
        patch.object(a, "candidates", return_value=pending),
        patch.object(a.Cache, "get", autospec=True, side_effect=blocked) as request,
        patch.object(a.time, "sleep"),
    ):
        a.run(pool, True)
        request.assert_called_once()
        assert [r["status"] for r in a.read(pool.path / "archive_checks.csv")] == [
            "429",
            "deferred",
        ]


if __name__ == "__main__":
    with (
        tempfile.TemporaryDirectory() as tmp,
        patch.object(
            retrieve.web, "urlopen", side_effect=AssertionError("network request")
        ),
        patch.object(a, "previous_urls", return_value=[]),
        patch.object(a, "HERE", Path(tmp)),
    ):
        check(a.Cache(Path(tmp)))
    print(
        "Verified archive scope, public metadata, receipt reuse, matching, deferrals and deduplication."
    )
