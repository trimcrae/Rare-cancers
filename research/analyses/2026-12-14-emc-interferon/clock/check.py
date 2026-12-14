"""Screen a fixed set of Meis-Kindblom citers. Pass a source folder for full checks."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

here = Path(__file__).parent
src = json.loads((here / "sources.json").read_text())
patterns = [
    r"(?<![.\d])(?:5[.,·]5|66|(?:five|5)(?:[- ]and)?[- ](?:a[- ])?half|5½)(?!\d)",
    r"(?<![.\d])(?:1[.,]7|17[.,]8)\s*(?:years?|months?)\b",
]


def full(root):
    import pymupdf
    from lxml import etree, html

    def raw(k):
        b = (root / k).read_bytes()
        assert hashlib.sha256(b).hexdigest() == src[k]["sha256"], k
        return b

    def norm(s):
        return " ".join(s.split())

    def text(e):
        return norm("".join(e.itertext()))

    def xml(k):
        return etree.fromstring(raw(k))

    def pdf(k):
        with pymupdf.open(stream=raw(k), filetype="pdf") as d:
            return [norm(p.get_text()) for p in d]

    for k, r in src.items():
        if "sha256" in r:
            raw(k)
    bd = json.loads(raw("nlm"))["linksets"][0]
    assert bd["ids"] == ["10366145"]
    rows = []
    for i in bd["linksetdbs"][0]["links"]:
        k = "PMC" + i
        if k in src:
            ps = xml(k).xpath(
                "//body//p|//abstract//p|//floats-group//p|//table|//caption"
            )
        else:
            ps = html.fromstring(raw(k + "html")).xpath(
                '//article//p[not(ancestor::section[contains(@id,"ref")])]|//article//table|//article//figcaption'
            )
        assert ps
        rows.append(
            [
                k,
                *[
                    str(sum(bool(re.search(p, text(e), re.IGNORECASE)) for e in ps))
                    for p in patterns
                ],
            ]
        )

    def checkref(pmc, ref, pmid):
        r = xml(pmc).xpath(f'//ref[@id="{ref}"]')[0]
        assert pmid in text(r)

    for k, p in [("B2", "18951519"), ("B3", "10366145"), ("B8", "1451062")]:
        checkref("PMC3177793", k, p)
    for k in ("CIT0007", "CIT0020"):
        checkref("PMC4587080", k, "10366145")
    checkref("PMC4587080", "CIT0021", "11153986")
    checkref("PMC12504171", "CR111", "31331701")
    assert "1.7 years [2] to 5.5 years [3]" in pdf("mitpdf")[2]
    assert "on average 66 months." in pdf("farpdf")[2]
    assert "median time to local recurrence of 66 months" in text(xml("PMC8891938"))
    assert "17.8 months" in text(xml("PMC2779719"))
    a = next(x for x in xml("p3") if x.findtext("MedlineCitation/PMID") == "10366145")
    ab = text(a.find(".//Abstract"))
    assert "35 (46%) of 76" in ab and not re.search(patterns[0], ab, re.IGNORECASE)
    review = pdf("reviewpdf")
    assert "17.8 months (Stacchiotti et al. 2019)" in review[3]
    for p, label in zip(review[10:12], ["Qiu", "Takagawa"], strict=True):
        assert (
            "expected survival of 17.8 months" in p
            and "partial radiographic response" in p
            and label in p
        )
    tr = text(xml("trial").find(".//Abstract"))
    assert "one patient died before the primary analysis" in tr
    assert "No deaths or grade 4 adverse events" in tr and "17.8 months" not in tr
    appendix = pdf("PAZsup")
    assert "DNAJC6 0.8 17.8" in appendix[20]
    assert all("17.8 months" not in s for s in appendix)
    for k in ("qiu", "qiupdf"):
        t = norm(
            " ".join(
                html.fromstring(raw(k)).xpath(
                    "//body//text()[not(ancestor::style) and not(ancestor::script)]"
                )
            )
        )
        assert "10-year history of metastatic" in t and "3. Drilon" in t
    return rows


if len(sys.argv) > 1:
    generated = full(Path(sys.argv[1]))
    if "--build" in sys.argv:
        with (here / "screen.csv").open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["pmc", "broad_numeric_blocks", "secondary_interval_blocks"])
            w.writerows(generated)
with (here / "screen.csv").open() as f:
    rows = list(csv.reader(f))[1:]
if len(sys.argv) > 1:
    assert rows == generated
assert len(rows) == len({k for k, _, _ in rows}) == 60
assert {k for k, _, n in rows if int(n)} == {"PMC12504171", "PMC3177793", "PMC2779719"}
assert 5.5 * 12 == 66
assert sum(int(n) > 0 for _, n, _ in rows) == 21
print(
    "PMC records, broad hits, shorter time hits",
    len(rows),
    sum(int(n) > 0 for _, n, _ in rows),
    sum(int(n) > 0 for _, _, n in rows),
)
