"""Check historical disease labels in source text of the frozen screen, incl. tables."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent
frame = root / "../../2026-12-13-emc-trials/survey/frame.csv"
patterns = {
    "chordoid": r"\bchordoid\b",
    "extra": r"\bextra[\W_]*(?:skeletal|osseous)[\W_]*(?:chondro[\W_]*sarcom|chondrosarc)",
    "code": r"(?<![0-9])9231(?![0-9])",
    "reverse": r"\bchondro[\W_]*sarcomas?[\W_]*(?:extra[\W_]*skeletal[\W_]*)?myxoid",
}


def extract(data, web):
    from lxml import etree, html

    d = html.fromstring(data) if web else etree.fromstring(data)
    for node in d.xpath(
        '//ref-list|//script|//style|//section[starts-with(@id,"ref-list") or @id="references"]|//div[@class="ref-list"]|//section[@class="ref-list"]'
    ):
        node.getparent().remove(node)
    sources = d.xpath("//article") if web else [d]
    return " ".join(
        " ".join(
            " ".join(n.itertext())
            + " "
            + "".join(n.itertext())
            + " "
            + " ".join(n.xpath(".//@alt|.//@title|.//@aria-label"))
            for n in sources
        ).split()
    )


def screen(rows, raw, controls):
    for r in rows:
        if r["access"] == "limited":
            continue
        fn = r["file"]
        data = (raw / fn).read_bytes()
        assert hashlib.sha256(data).hexdigest() == r["sha256"], fn
        yield r["pmcid"], extract(data, fn.endswith(("ht", "alt")))
    for k in ["PMC11534274", "PMC12355411"]:
        data = (controls / k).read_bytes()
        assert hashlib.sha256(data).hexdigest() == controls_meta[k]["sha256"]
        yield k, extract(data, False)


if __name__ == "__main__":
    with frame.open() as f:
        rows = list(csv.DictReader(f))
    controls_meta = json.loads((root / "../cog/sources.json").read_text())
    with (root / "hits.csv").open() as f:
        hits = list(csv.DictReader(f))
    saved = {r["pmcid"]: set(r["patterns"].split("+")) for r in hits}
    idx = {r["pmcid"]: r for r in rows if r["access"] == "article"}
    assert len(idx) == 944 and sum(r["core"] == "1" for r in idx.values()) == 659
    assert set(saved) - set(idx) == {"PMC11534274", "PMC12355411"}
    assert len(hits) == len(saved) == 30
    for r in hits:
        k = r["pmcid"]
        assert r["scope"] == (
            "control"
            if k not in idx
            else "main"
            if idx[k]["core"] == "1"
            else "supplementary"
        )
    assert Counter(r["scope"] for r in hits) == {
        "main": 4,
        "supplementary": 24,
        "control": 2,
    }
    counts = Counter(t for k in idx if k in saved for t in saved[k])
    assert counts == {"extra": 15, "reverse": 9, "chordoid": 7, "code": 1}
    prior = {
        k for k, r in idx.items() if "1" in (r["content_hit"], r["title_abstract_hit"])
    }
    assert (set(saved) & set(idx)) - prior == {"PMC10598203", "PMC5833654"}
    print(
        "944 in archive. 28 matches overall, four in the 659. Two outside initial flags, both previously reviewed."
    )
    if len(sys.argv) > 1:
        raw, control = map(Path, sys.argv[1:])
        found = {}
        for name, body in screen(rows, raw, control):
            terms = {
                k for k, pat in patterns.items() if re.search(pat, body, re.IGNORECASE)
            }
            if terms:
                found[name] = terms
        assert found == saved
        print(
            "All 944 archived inputs and both controls checked. Matching records and patterns reproduced."
        )
