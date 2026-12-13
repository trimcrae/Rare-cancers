"""Check the follow-up against the prior ledger. Optional raw cache check."""

import csv
import hashlib
import html
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main(earlier, cache=None):
    initial = rows(earlier)
    reviewed = rows(HERE / "review.csv")
    meta = json.loads((HERE / "sources.json").read_bytes())
    before = {
        r["pmcid"]: r["stage"]
        for r in initial
        if r["stage"] in {"unresolved", "archived abstract"}
    }
    current = {r["pmcid"]: r["prior"] for r in reviewed}
    assert len(initial) == len({x["pmcid"] for x in initial}) == 646
    assert len(reviewed) == 60 and before == current
    assert Counter(current.values()) == {"unresolved": 54, "archived abstract": 6}
    assert Counter(r["review"] for r in reviewed) == {
        "title": 38,
        "article text": 21,
        "page image": 1,
    }
    fixed = {
        r["pmcid"] for r in reviewed if "myxoid chondrosarcoma" in r["title"].casefold()
    }
    assert fixed == {k for k, v in before.items() if v == "archived abstract"}
    assert all(r["title"] and r["finding"] for r in reviewed)
    assert {r["pmcid"] for r in reviewed if r["review"] != "title"} == set(meta) - {
        "titles",
        "PMC471608_230",
    }
    assert {r["pmcid"] for r in reviewed if r["review"] == "article text"} >= fixed
    print(
        "All 54 missing titles resolved. No additional title matches. All six archived abstracts checked in article text."
    )
    if cache is not None:
        raw = {
            hashlib.sha256(f.read_bytes()).hexdigest(): f
            for f in cache.iterdir()
            if f.is_file()
        }
        for item in meta.values():
            assert raw[item["sha256"]].stat().st_size == item["bytes"]
        response = json.loads(raw[meta["titles"]["sha256"]].read_bytes())["result"]
        assert all(
            html.unescape(response[r["pmcid"][3:]]["title"]) == r["title"]
            for r in reviewed
        )
        print("Source hashes and NCBI titles match.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization.")
    main(
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else HERE.parents[1] / "2026-12-13-emc-lung-outcomes/search/discovery.csv",
        Path(sys.argv[2]) if len(sys.argv) > 2 else None,
    )
