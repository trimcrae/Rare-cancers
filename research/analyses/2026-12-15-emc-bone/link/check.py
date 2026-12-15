"""Verify the broad screen and publication links. No inferred patient identities."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
sources = json.loads((root / "sources.json").read_text())


def scan(raw):
    from lxml import etree, html

    def text(e):
        return " ".join("".join(e.itertext()).split()) if e is not None else ""

    q = [
        set(json.loads((raw / k).read_text())["esearchresult"]["idlist"])
        for k in ("q0", "q1")
    ]
    for i in range(0, 454, 100):
        for a in etree.parse(str(raw / ("records" + str(i)))).findall("PubmedArticle"):
            pid = a.findtext("MedlineCitation/PMID")
            k = a.findtext('./PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]') or ""
            mode = "none"
            paras = []
            if k and (raw / k).exists():
                mode = "xml"
                d = etree.parse(str(raw / k))
                paras = d.xpath(
                    "//body//p[not(ancestor::table-wrap)]|//body//tr|//body//fig/caption"
                )
            elif k and (raw / (k + "html")).exists():
                d = html.parse(str(raw / (k + "html")))
                paras = d.xpath(
                    '//section[@class="body"]//p|//article//tr|//article//p[not(ancestor::table)]'
                )
                if paras:
                    mode = "html"
            # Include all floating table and figure groups as a second pass.
            if mode == "xml":
                extra = d.xpath("//floats-group//tr|//floats-group//fig/caption")
            else:
                extra = []

            def flag(p):
                v = text(p)
                return bool(
                    re.search(
                        r"\b(bones?|osseous|skeletal|vertebr\w+|spine|scapul\w+)\b",
                        v,
                        re.IGNORECASE,
                    )
                    and re.search(
                        r"\b(lungs?|pulmonary|chest|pleura\w*|metasta\w+|spread|dissemin\w+|secondary)\b",
                        v,
                        re.IGNORECASE,
                    )
                )

            yield [
                pid,
                int(pid in q[0]),
                int(pid in q[1]),
                k,
                mode,
                int(flag(a.find(".//Abstract"))),
                int(any(map(flag, paras))),
                int(any(map(flag, extra))),
            ]


if __name__ == "__main__":
    rows = list(csv.reader((root / "screen.csv").open()))[1:]
    assert len({r[0] for r in rows}) == len(rows) == 454
    assert sum(bool(r[3]) for r in rows) == 130
    assert sum(r[4] != "none" for r in rows) == 121
    assert all(r[1] == "1" or r[2] == "1" for r in rows)
    print(
        "Screen size 454, scanned texts 121. Abstract/body/float flags:",
        *[sum(int(r[k]) for r in rows) for k in (5, 6, 7)],
    )
    if len(sys.argv) == 1:
        sys.exit()
    raw = Path(sys.argv[1])
    for k, m in sources.items():
        if m.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"], k
    assert rows == [list(map(str, r)) for r in scan(raw)]

    def data(k):
        return json.loads((raw / k).read_text())

    (j,) = [
        d for d in data("nii5")["items"] if d["@id"].endswith("1570572699395025280")
    ]
    assert j["dc:creator"] == [
        "武田 明",
        "土屋 弘行",
        "毛利 良彦",
        "野々村 昭孝",
        "富田 勝郎",
    ]
    assert (
        j["prism:publicationDate"] == "2000-05-25" and j["prism:startingPage"] == "221"
    )
    t = data("tcr")["message"]
    assert [v["family"] for v in t["author"]] == [
        "Takeda",
        "Tsuchiya",
        "Mori",
        "Nonomura",
        "Tomita",
    ]
    assert data("ehcr")["message"]["reference"][3]["DOI"] == t["DOI"]
    assert any(
        "Kanazawa" in s
        for a in data("ehopen")["authorships"]
        for s in a["raw_affiliation_strings"]
    )
    assert sources["sp"]["sha256"] == sources["st2"]["sha256"]
    print("Verified raw sources, author order and direct citation")
