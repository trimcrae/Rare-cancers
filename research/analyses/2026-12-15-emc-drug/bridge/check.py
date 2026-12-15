"""Test within-report first-column joins. A matching number is never sufficient."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

from lxml import etree as et
from lxml import html


def txt(node):
    return " ".join(" ".join(node.itertext()).split())


def table_rows(root):
    for i, t in enumerate(root.xpath("//table"), 1):
        for j, r in enumerate(t.xpath(".//tr"), 1):
            cells = [txt(c) for c in r.xpath("./th|./td")]
            if cells:
                yield i, j, cells


def key(c, wide):
    v = c[0].rstrip("*").strip() if wide else c[0]
    m = re.fullmatch(r"(?:(?:patient|case|pt)\s*)?#?\s*(\d{1,3})\.?", v, re.IGNORECASE)
    return m[1] if m else ""


def find(p, wide):
    x = html.parse(str(p)) if p.name.endswith(("ht", "alt")) else et.parse(str(p))
    a = list(table_rows(x))
    pattern = (
        r"extra[- ]?skeletal myxoid|\bES?MCS?\b|\bNR4A[23]\b"
        if wide
        else r"extra[- ]?skeletal myxoid|\bEMCS?\b|\bNR4A3\b"
    )
    hits = [r for r in a if re.search(pattern, " ".join(r[2]), re.IGNORECASE)]
    drug = {
        i
        for i, j, c in a
        if re.search(
            r"pazopanib|regorafenib|sunitinib|trabectedin|chemotherap|treatment|response|doxorubicin|therap(y|ies)|drug|cycles?",
            " ".join(c),
            re.IGNORECASE,
        )
    }
    out = []
    for i, j, c in hits:
        if not key(c, wide):
            continue
        found = [
            (k, l)
            for k, l, d in a
            if k != i and key(d, wide) == key(c, wide) and k in drug
        ]
        if found or i in drug:
            out.append((i, j, key(c, wide), i in drug, found))
    return len(a), len(hits), len(drug), out


base = Path(__file__).resolve().parent


def scan(recs, folder):
    for rec in recs:
        p = folder / rec["file"]
        assert hashlib.sha256(p.read_bytes()).hexdigest() == rec["sha256"], p
        n, h, d, out = find(p, False)
        _, h2, _, wide = find(p, True) if n else (0, 0, 0, [])

        def counts(o):
            return [len(o), sum(r[3] for r in o), sum(bool(r[4]) for r in o)]

        yield [
            rec["pmcid"],
            rec["core"],
            *map(str, [n, h, d, *counts(out), h2, *counts(wide)]),
        ]


if __name__ == "__main__":
    recs = json.loads((base / "sources.json").read_text())
    rows = list(csv.reader((base / "tables.csv").open()))[1:]
    assert len(rows) == len(recs) == len({r[0] for r in rows}) == 944
    assert all(
        (r[0], r[1]) == (s["pmcid"], s["core"]) and len(s["sha256"]) == 64
        for r, s in zip(rows, recs, strict=True)
    )
    for core in ("1", "0"):
        group = [r for r in rows if r[1] == core]
        totals = [len(group)] + [
            sum(int(r[k]) > 0 for r in group) for k in range(2, 12)
        ]
        print(core, totals)
        assert totals == (
            [659, 545, 18, 469, 1, 1, 1, 19, 1, 1, 1]
            if core == "1"
            else [285, 237, 111, 161, 11, 9, 5, 113, 11, 9, 6]
        )
    for k in [5, 7, 9, 11]:
        flagged = {r[0] for r in rows if int(r[k]) > 0}
        assert flagged == {
            r["pmcid"]
            for r in csv.DictReader((base / "review.csv").open())
            if k in (5, 9) or int(r["cross"] if k == 7 else r["wide_cross"])
        }
        print(k, " ".join(r[0] for r in rows if int(r[k]) > 0))
    if len(sys.argv) > 1:
        assert rows == list(scan(recs, Path(sys.argv[1])))
        print("Replayed both screens on all 944 original files.")
