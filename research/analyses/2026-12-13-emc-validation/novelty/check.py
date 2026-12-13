"""Verify the saved search ledger, optionally against the original local files."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DX = re.compile(
    r"myxoid[\s_-]*chondrosarc|extraskeletal[ –-]+myxoid|extra[^a-z]?skeletal myxoid|NR4A3|\b(?:EMC|ESMC|EMCS|ESMCS)\b",
    re.IGNORECASE,
)
PERIOD = re.compile(
    r"(?<![\d.])(?:15[ –‐-]?(?:months?|mo)|696[ –‐-]?(?:days?|d)|22\.9[ –‐-]?(?:months?|mo)|23[ –‐-]?(?:months?|mo))\b",
    re.IGNORECASE,
)
METHODS = {
    "PMC4405619": "1286 SDM publications",
    "PMC7940237": "75 recruited ES among larger disease inclusion criteria",
    "PMC9840247": "did not report tumor-specific responses (n = 29)",
    "PMC12281959": "processed through a semi-automatic extraction process",
    "PMC12896480": "lacked data specifically for the Ewing sarcoma subgroup",
    "PMC13248297": "12,404, which is 66.1% over baseline",
}


def article(b):
    from lxml import etree as et
    from lxml import html

    try:
        e = et.fromstring(b)
    except et.XMLSyntaxError:
        e = html.fromstring(b)
    body = e.xpath("//body[p or sec]|//article//body|//article//floats-group")
    if not body:
        body = e.xpath("//article")
        for node in e.xpath('//script|//nav|//section[@class="ref-list"]'):
            node.getparent().remove(node)
    return " ".join(" ".join("".join(el.itertext()).split()) for el in body)


def distance(z):
    dd = [m.start() for m in DX.finditer(z)]
    tt = [m.start() for m in PERIOD.finditer(z)]
    return min((abs(x - y) for x in dd for y in tt), default=None)


def main(cache=None):
    rows = list(csv.DictReader((ROOT / "screen.csv").read_text().splitlines()))
    ids = {r["pmcid"] for r in rows}
    members = {
        name: {r["pmcid"] for r in rows if r[name] == "1"}
        for name in ("combination", "idasanutlin", "recent")
    }
    a, b, c = members.values()
    assert len(ids) == len(rows) == 99 and ids == a | b | c
    assert [len(a), len(b), len(c), len(a & b), len(c & (a | b))] == [74, 8, 20, 2, 1]
    assert {
        r["pmcid"] for r in rows if r["min_chars"] and int(r["min_chars"]) <= 1000
    } == {"PMC4978949", "PMC8541972", "PMC10206273", "PMC13259740"}
    assert sum(r["decision"] == "original" for r in rows) == 2
    assert sum(r["decision"] == "unrelated" for r in rows) == 8
    assert sum(bool(r["context"]) for r in rows) == 10
    assert [
        sum(bool(r["min_chars"]) and int(r["min_chars"]) <= cut for r in rows)
        for cut in (250, 500, 1000, 2000)
    ] == [3, 4, 4, 6]
    meta = json.loads((ROOT / "sources.json").read_text())
    assert all(len(meta[r["file"]]["sha256"]) == 64 for r in rows)
    print("99 distinct bodies, four proximity flags, two original reports.")
    if not cache:
        return
    from lxml import etree as et

    def read(k):
        item = meta[k]
        assert Path(k).name == k
        buf = (cache / k).read_bytes()
        assert hashlib.sha256(buf).hexdigest() == item["sha256"], k
        return buf

    for key, item in meta.items():
        if "sha256" in item:
            read(key)
    for key, group in [("pcdoc", a), ("pcida", b)]:
        expected = {"PMC" + i for i in json.loads(read(key))["esearchresult"]["idlist"]}
        assert expected == group
    records = et.fromstring(read("pmfocus2xml0"))
    assert len(records) == 40 and len(records.xpath("PubmedArticle")) == 38
    assert c == {
        p
        for p in records.xpath(
            'PubmedArticle/PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]/text()'
        )
        if p.startswith("PMC")
    }
    for k, s in METHODS.items():
        assert s in article(read(k)), k
    found = {}
    for r in rows:
        z = article(read(r["file"]))
        assert len(z) > 600
        d = distance(z)
        assert bool(PERIOD.search(z)) == bool(r["context"])
        assert r["min_chars"] == ("" if d is None else str(d)), r["pmcid"]
        if d is not None and d <= 1000:
            found[r["pmcid"]] = z
    assert "myxoid chondrosarcoma, achieved SD for 696 days" in found["PMC8541972"]
    assert "extraskeletal myxoid chondrosarcoma (15 months)" in found["PMC4978949"]
    assert "leiomyosarcoma (15 months)" in found["PMC4978949"]
    assert "endometrial carcinosarcoma" in found["PMC10206273"]
    assert "15 months after surgery" in found["PMC13259740"]
    print("Verified search results, hashes, body flags and method passages.")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
