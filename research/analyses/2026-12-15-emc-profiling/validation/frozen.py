"""Test within-report first-column joins. A matching number is never sufficient."""

import re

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
