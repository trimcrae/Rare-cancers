"""Search the 659-paper treatment frame and 286 supplemental records with clinical growth terms."""

import argparse
import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
GROWTH = r"\bgrowth[ -]+(?:modulat|kinetic|dynamics|velocity|rate)|\b(?:doubling time|tumou?r doubling|PFS[ -]?ratio|TGR|GMI|TGI|TGK|pre[- ]?baseline|pre[- ]?treatment (?:tumou?r )?growth|PFS[- ]?2 ?[/÷] ?PFS[- ]?1|tumou?r kinetics|progression[- ]free survival ratio)"
LUNG = r"\b(?:lung|pulmonary|thoracic|chest|pleura|nodule)"
MEAS = r"\b(?:\d+(?:\.\d+)?\s*(?:mm|cm)\b|diameter|target lesion|shrink|grew|enlarg|reduc(?:ed|tion)|decreas|increase|doubling)"


def search(raw, record):
    from lxml import etree, html

    data = (raw / record["file"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == record["sha256"]
    if record["file"].endswith(("ht", "alt")):
        doc = html.fromstring(data)
        for x in doc.xpath(
            '//script|//style|//aside|//section[starts-with(@id,"ref-list") or @id="references"]|//div[@class="ref-list"]|//section[@class="ref-list"]'
        ):
            x.getparent().remove(x)
        sections = doc.xpath("//article")
    else:
        doc = etree.fromstring(data)
        sections = doc.xpath("//article-meta/abstract|//body|//floats-group")
    text = " ".join(" ".join(" ".join(k.itertext()) for k in sections).split())
    assert text
    keywords = sorted({m[0].lower() for m in re.finditer(GROWTH, text, re.IGNORECASE)})
    lung = [m.start() for m in re.finditer(LUNG, text, re.IGNORECASE)]
    near = any(
        re.search(MEAS, text[max(0, p - 140) : p + 140], re.IGNORECASE) for p in lung
    )
    return [
        record["pmcid"],
        record["core"],
        record["content_hit"],
        "|".join(keywords),
        int(bool(lung)),
        int(near),
    ], text


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("raw", type=Path)
    p.add_argument("frame", type=Path)
    args = p.parse_args()
    rows = []
    with args.frame.open() as f:
        for r in csv.DictReader(f):
            if r["access"] == "article":
                row, t = search(args.raw, r)
                rows.append(row)
                if row[3] or (row[2] == "1" and row[-1]):
                    print(*row, r["title"][:78])
    with open("screen.csv", "w") as f:
        csv.writer(f, lineterminator="\n").writerows(
            [["pmcid", "core", "emc_flag", "keyword", "chest", "nearby"], *rows]
        )
    print(Counter((r[1], r[2], bool(r[3]), bool(r[-1])) for r in rows))
