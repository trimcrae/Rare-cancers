"""After seeing a different spelling, look again at the original text without revising its flags."""

import csv
import re
import sys
from pathlib import Path

pat = re.compile(
    r"\bmyxo[\W_]*chondr\w*|\bchordoid[\W_]*sarcoma|\bextra[\W_]*skeletal[\W_]*(?:chondros|chondr[oai])|\bE(?:S?MC|SMC|MXC|S?MXCS?|MCS|S?MCHS)S?\b|\bEWS(?:R1)?[\W_]*(?:CHN|TEC)\b|\bNR[\W_]*4[\W_]*A[\W_]*3\b|chondrosarc\w*[\W_]*(?:\(?extra|myxo)|myxoid[\W_]*extra[\W_]*skel|\bCHN[\W_]*EWS",
    re.IGNORECASE,
)


def check(root):
    import hashlib

    from lxml import etree as et
    from lxml import html

    hits = []
    for r in csv.DictReader(
        (
            Path(__file__).resolve().parent
            / "../../2026-12-13-emc-trials/survey/frame.csv"
        ).open()
    ):
        f = r["file"]
        if r["access"] != "article":
            continue
        assert hashlib.sha256((root / f).read_bytes()).hexdigest() == r["sha256"]
        if f.endswith(("ht", "alt")):
            el = html.fromstring((root / f).read_bytes())
            for x in el.xpath(
                '//script|//style|//aside|//section[starts-with(@id,"ref-list") or @id="references"]|//div[@class="ref-list"]|//section[@class="ref-list"]'
            ):
                x.getparent().remove(x)
            parts = el.xpath("//article")
        else:
            parts = et.parse(str(root / f)).xpath(
                "//body|//floats-group|//article-meta/abstract"
            )
        t = " ".join(" ".join(" ".join(x.itertext()).split()) for x in parts)
        m = list(pat.finditer(t))
        if not m:
            continue
        if r["content_hit"] == "0" and r["core"] == "1":
            hits.append(r["pmcid"])

    assert set(hits) == {"PMC6886464", "PMC5833654", "PMC10598203"}
    print("Three additional fixed-frame alias hits", hits)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
