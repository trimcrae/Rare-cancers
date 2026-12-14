"""Run offline without arguments, or pass the directory of cached source responses."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRIPLE = r"(?<![.\d])90\b.{0,35}?\b70\b.{0,35}?\b60\s*%"
FLAGS = [TRIPLE, r"(?<![.\d])45\s*(?:months?|mos?)\b", r"(?<![.\d])70(?:\.0+)?\s*%"]
EXACT = {"4492482", "4305798", "4274445", "3506900", "3362353"}
RANGES = {"12504171", "9330136", "7563993", "5400622"}


def regenerate(root):
    from lxml import etree, html

    saved = (
        json.loads((HERE / "sources.json").read_text())
        if "--build" not in sys.argv
        else None
    )
    sources = {}

    def load(k):
        raw = (root / k).read_bytes()
        sources[k] = s = (
            saved[k]
            if saved is not None
            else json.loads((root / (k + ".receipt")).read_text())
        )
        assert hashlib.sha256(raw).hexdigest() == s["sha256"] and len(raw) == s["bytes"]
        return raw

    def links(k):
        return set(json.loads(load(k))["linksets"][0]["linksetdbs"][0]["links"])

    def text(e):
        return " ".join("".join(e.itertext()).split())

    def flags(ss):
        return "".join(
            str(int(any(re.search(f, s, re.IGNORECASE) for s in ss))) for f in FLAGS
        )

    pm = links("pmc")
    ids = links("nlm")
    objects = json.loads(load("refs"))
    assert len(objects) == 275 and all("pmid:10366145 " in o["cited"] for o in objects)
    oc = set(re.findall(r"pmid:(\d+)", " ".join(o["citing"] for o in objects)))
    without_pmid = {
        re.search(r"doi:(\S+)", o["citing"])[1].lower()
        for o in objects
        if "pmid:" not in o["citing"]
    }
    doi = {}
    records = {}
    for batch in ["pubs", "ex0", "ex64"]:
        for a in etree.fromstring(load(batch)).xpath("/PubmedArticleSet/PubmedArticle"):
            p = a.findtext("MedlineCitation/PMID")
            assert p not in records and (batch == "pubs") == (p in pm)
            abst = [
                text(e)
                for e in a.xpath("./MedlineCitation/Article/Abstract/AbstractText")
            ]
            cc = a.xpath('./PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]/text()')
            assert len(cc) <= 1
            for ident in a.xpath(
                './PubmedData/ArticleIdList/ArticleId[@IdType="doi"]/text()'
            ):
                doi[ident.lower()] = p
            records[p] = [
                p,
                str(int(p in pm)),
                str(int(p in oc)),
                flags(abst) if abst else "-",
                cc[0] if cc else "",
                "-",
                "-",
            ]
    assert set(records) == pm | oc
    byid = {r[4]: r for r in records.values() if r[4]}
    assert {"PMC" + i for i in ids} - set(byid) == {"PMC9813045"}
    for i in sorted(ids):
        k = "PMC" + i
        if (root / k).exists():
            d = etree.fromstring(load(k))
            if k not in byid:
                p = d.findtext('./front/article-meta/article-id[@pub-id-type="pmid"]')
                assert p == "36316541" and p not in records
                records[p] = byid[k] = [p, "0", "0", "-", k, "-", "-"]
                doi[
                    d.findtext(
                        './front/article-meta/article-id[@pub-id-type="doi"]'
                    ).lower()
                ] = p
            ps = d.xpath("//body//p|//abstract//p|//floats-group//p|//table|//caption")
            fmt = "xml"
        else:
            d = html.fromstring(load(k + "html"))
            ps = d.xpath(
                '//article//p[not(ancestor::section[contains(@id,"ref")])]|//article//table|//article//figcaption'
            )
            fmt = "html"
        assert ps
        ss = [text(e) for e in ps]
        byid[k][5:] = [fmt, flags(ss)]
        if i == "12504171":
            assert any(
                "Median survival after metastasis" in s and "45 months (McGrory" in s
                for s in ss
            )
            assert any("18 to 45 months" in s and "Brodsky" in s for s in ss)
        if i == "7308468":
            assert any(
                "solely lung metastases" in s
                and "70% of patients alive at 10 years" in s
                for s in ss
            )
            assert any("p = 0.137" in s for s in ss)
    matched = {ident: doi[ident] for ident in without_pmid if ident in doi}
    assert (
        len(without_pmid) == 85
        and len(matched) == 14
        and set(matched.values()) & oc == {"39086683"}
    )
    assert len(without_pmid - doi.keys()) == 71
    for row in records.values():
        row.append(next((i for i, p in matched.items() if p == row[0]), ""))
    controls = {
        a.findtext("MedlineCitation/PMID"): text(
            a.find("MedlineCitation/Article/Abstract")
        )
        for a in etree.fromstring(load("p3"))
    }
    assert (
        "mean survival after onset of metastases was 45 months" in controls["11153986"]
    )
    assert "90%, 70%, and 60%" in controls["10366145"]
    assert (
        "82%, 65%, and 58%" in controls["18951519"]
        and "91/84 %" in controls["22678528"]
    )
    return sorted(records.values()), sources


def main():
    if len(sys.argv) > 1:
        data, src = regenerate(Path(sys.argv[1]))
        if "--build" in sys.argv:
            with (HERE / "screen.csv").open("w", newline="") as f:
                w = csv.writer(f, lineterminator="\n")
                w.writerow(
                    [
                        "pmid",
                        "pubmed_link",
                        "opencitations_pmid",
                        "abstract_flags",
                        "pmcid",
                        "format",
                        "pmc_flags",
                        "extra_oc_doi",
                    ]
                )
                w.writerows(data)
            (HERE / "sources.json").write_text(
                json.dumps(src, sort_keys=True, indent=2) + "\n"
            )
    rows = list(csv.reader((HERE / "screen.csv").open()))[1:]
    sources = json.loads((HERE / "sources.json").read_text())
    if len(sys.argv) > 1:
        assert (rows, sources) == (data, src)
    assert len(rows) == len({r[0] for r in rows}) == 205
    assert [sum(r[j] == "1" for r in rows) for j in [1, 2]] == [79, 190]
    assert sum(r[1:3] == ["1", "1"] for r in rows) == 65
    assert sum(r[3] != "-" for r in rows) == 189
    assert [sum(r[5] == fmt for r in rows) for fmt in ["xml", "html"]] == [50, 10]
    assert sum(r[3] != "-" and not r[4] for r in rows) == 133
    assert sum(bool(r[7]) for r in rows) == 14
    assert [sum(r[j].endswith("1") for r in rows) for j in [3, 6]] == [3, 31]
    assert len(sources) == 67 and all(
        s["status"] == 200 and len(s["sha256"]) == 64 for s in sources.values()
    )
    assert all(r[3] == "-" or r[3][:2] == "00" for r in rows)
    assert {r[4][3:] for r in rows if r[6].startswith("1")} == EXACT | RANGES
    assert [r[4] for r in rows if r[6] != "-" and r[6][1] == "1"] == ["PMC12504171"]
    assert any(r[4] == "PMC7308468" and r[6] == "001" for r in rows)
    print(
        "205 records. Triple 5 exact + 4 ranges. 45 months in 1 PMC article. 70% flags (abstract, PMC):",
        *[sum(r[j].endswith("1") for r in rows) for j in [3, 6]],
    )


if __name__ == "__main__":
    main()
