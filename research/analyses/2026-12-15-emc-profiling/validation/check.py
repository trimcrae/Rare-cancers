"""Check the set difference and rerun the table rule on held-out reports."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

from frozen import find, table_rows
from lxml import etree as et
from lxml import html

here = Path(__file__).resolve().parent


def extract(p):
    n, h, d, out = find(p, False)
    wide = find(p, True)[3] if n else []
    x = html.parse(str(p)) if p.name.endswith(("ht", "alt")) else et.parse(str(p))
    a = list(table_rows(x))
    drug = {
        i
        for i, j, c in a
        if re.search(
            r"pazopanib|regorafenib|sunitinib|trabectedin|chemotherap|treatment|response|doxorubicin|therap(y|ies)|drug|cycles?",
            " ".join(c),
            re.IGNORECASE,
        )
    }
    broad = sum(
        i in drug
        and re.search(
            r"extra[- ]?skeletal myxoid|\bES?MCS?\b|\bNR4A[23]\b",
            " ".join(c),
            re.IGNORECASE,
        )
        is not None
        for i, j, c in a
    )
    return [n, h, d, len(out), sum(bool(z[-1]) for z in out), len(wide), broad]


if __name__ == "__main__":
    src = json.loads((here / "sources.json").read_text())
    ids = src["pmcsearch"]["ids"]
    prior = src["overlap"]
    rows = list(csv.DictReader((here / "screen.csv").open()))
    assert len(ids) == len(set(ids)) == 715 and len(prior) == 164
    assert sorted(set(ids) - set(prior)) == [r["id"] for r in rows]
    assert len(rows) == 551
    prev = here.parents[1] / "2026-12-13-emc-trials/survey/frame.csv"
    if prev.is_file():
        assert set(prior) == set(ids) & {
            x["pmcid"] for x in csv.DictReader(prev.open())
        }
    ok = [r for r in rows if r["file"]]
    assert len(ok) == 512
    keys = ["rows", "marker", "treat", "flag", "cross", "wide", "unkeyed"]
    totals = [sum(int(r[k]) > 0 for r in ok) for k in keys]
    assert totals == [357, 158, 163, 9, 7, 9, 38]
    print("Available", len(ok), "totals", *totals)
    print("positive ids", [(r["id"], r["cross"]) for r in ok if int(r["flag"])])
    assert (
        {r["id"] for r in ok if int(r["wide"])}
        == {r["id"] for r in ok if int(r["flag"])}
        == {r["id"] for r in csv.DictReader((here / "review.csv").open())}
    )
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        q = raw / "pmcsearch"
        assert [
            "PMC" + x for x in json.loads(q.read_text())["esearchresult"]["idlist"]
        ] == ids
        for name, s in src["files"].items():
            if "sha256" in s:
                assert (
                    hashlib.sha256((raw / name).read_bytes()).hexdigest() == s["sha256"]
                )
        assert all(extract(raw / r["file"]) == [int(r[k]) for k in keys] for r in ok)
        print("Reparsed all available reports.")
