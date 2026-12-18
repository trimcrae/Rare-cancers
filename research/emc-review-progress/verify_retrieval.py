"""Offline tests for the priority retrieval cache. No scientific routing here."""

import tempfile
from pathlib import Path
from unittest.mock import patch

import retrieve as v


def check():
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
