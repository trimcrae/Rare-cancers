"""Recheck public counts. Optional arguments: cached responses, prior archive, prior frame.csv."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
D = r"(?i)\b(?:EMCs?|ESMCs?|NR4A3|9231|chordoid[\W_]*sarcom\w+|myxoid[\W_]*chondro[\W_]*sarcom\w+|chondro[\W_]*sarcom\w+[, ]+(?:extraskeletal +)?myxoid|extra[\W_]*(?:skeletal|osseous)[\W_]*(?:myxoid[\W_]*)?chondro[\W_]*sarcom\w+)\b"
X = r"(?i)(?:interferon|(?<!\w)IFN(?![a-z]{2})|roferon|pegasys|pegintron|intron[ \-]a\b)"


def paragraphs(raw, web):
    from lxml import etree, html

    d = html.fromstring(raw) if web else etree.fromstring(raw)
    for n in d.xpath(
        '//ref-list|//script|//style|//section[starts-with(@id,"ref-list") or @id="references"]|//div[@class="ref-list"]|//section[@class="ref-list"]|//li[.//cite]'
    ):
        if n.getparent() is not None:
            n.getparent().remove(n)
    tags = (
        d.xpath(
            "//article//p|//article//tr|//article//figcaption|//article//li|//article//title|//article//h1"
        )
        if web
        else d.xpath(
            "//article-title|//abstract//p|//body//p|//tr|//caption|//list-item"
        )
    )
    return [" ".join("".join(n.itertext()).split()) for n in tags]


def check_counts():
    # 32 out of 39 metastatic and 32 response observations. Only a group bound.
    assert [n for n in range(33) if 32 + 32 - n <= 39] == list(range(25, 33))
    print("25 to 32 courses may be both evaluable and for metastatic disease.")


def rows(p):
    with (root / p).open() as f:
        return list(csv.DictReader(f))


def make_table(cache, frame, prior):
    from lxml import etree, html

    def search(k):
        return json.loads((cache / k).read_bytes())["esearchresult"]["idlist"]

    def med(k):
        return etree.parse(str(cache / k)).findall("PubmedArticle")

    for k, v in sources.items():
        if v.get("sha256"):
            assert (
                hashlib.sha256((cache / k).read_bytes()).hexdigest() == v["sha256"]
            ), k
    assert [
        len(search(x)) for x in ["disease", "any", "mixed", "pmcall", "NCTsearch"]
    ] == [4, 10, 41, 152, 10]
    assert len(json.loads((cache / "ctall").read_bytes())["studies"]) == 0
    ct = json.loads((cache / "ctmixed").read_bytes())["studies"]
    assert len(ct) == 23 and sum(s["hasResults"] for s in ct) == 3
    assert all(not re.search(D, json.dumps(s)) for s in ct)
    ix = {s["protocolSection"]["identificationModule"]["nctId"]: s for s in ct}
    assert (
        "myxoid/round cell liposarcoma"
        in ix["NCT01957709"]["protocolSection"]["eligibilityModule"][
            "eligibilityCriteria"
        ]
    )
    assert "enrollmentInfo" not in ix["NCT00026416"]["protocolSection"]["designModule"]
    papers = {
        a.findtext("MedlineCitation/PMID"): a
        for f in ["dis0", "mix0", "linked0"]
        for a in med(f)
    }
    assert set(papers) == set().union(
        *[set(search(k)) for k in ["disease", "any", "mixed", "NCTsearch"]]
    )

    def abst(p):
        return " ".join(
            "".join(x.itertext()) for x in papers[p].findall(".//AbstractText")
        )

    assert "One patient is currently on beta-interferon." in abst("7900708")
    assert "16 months of therapy with interferon alfa-2b" in abst("7606973")
    assert "87 patients with EMC" in " ".join(
        etree.parse(str(cache / "extra0")).xpath("//AbstractText/text()")
    )
    d = etree.parse(str(cache / "DrilonXML"))

    def tbl(x):
        return [[" ".join("".join(y.itertext()).split()) for y in tr] for tr in x]

    table = tbl(d.xpath('//table-wrap[@id="T4"]//tr'))
    assert table[0][2] == "PD" and ["", "Interferon", "1", "", ""] in table
    web = tbl(html.parse(str(cache / "DrilonPub")).xpath("//tr"))
    assert web[0][2] == "PD" and ["", "Interferon", "1", "", ""] in web
    assert [
        sum(
            int(r[j] or 0)
            for r in table
            if r[-4]
            not in (
                "Agents",
                "Other agents",
                "Doxorubicin-containing",
                "All lines of therapy",
            )
        )
        for j in [-3, -2, -1]
    ] == [11, 13, 8]
    body = " ".join("".join(d.find("body").itertext()).split())
    for term in (
        "1975 and 2006",
        "76 of 86",
        "34% of patients",
        "lung in 80%",
        "63% with metastasis",
        "17% with metastasis",
        "20% of patients",
        "39 courses",
        "32 for metastatic disease",
        "32 of these courses in 21 patients",
    ):
        assert term in body, term
    rows1 = tbl(d.xpath('//table-wrap[@id="T1"]//tbody/tr'))
    assert [int(r[1]) for r in rows1] == [53, 15, 11, 7]
    assert etree.parse(str(cache / "Davis")).xpath(
        '//ref[4]/descendant::pub-id[@pub-id-type="pmid"]/text()'
    ) == ["18951519"]
    assert etree.parse(str(cache / "Davis")).xpath(
        '//ref[5]/descendant::pub-id[@pub-id-type="pmid"]/text()'
    ) == ["7900708"]
    with frame.open() as f:
        idx = {r["pmcid"]: r for r in csv.DictReader(f) if r["access"] == "article"}
    assert len(idx) == 944
    more = {"PMC" + k for k in search("pmcall")}
    linked = {
        q
        for k in ["mix0", "linked0"]
        for q in etree.parse(str(cache / k)).xpath(
            '/PubmedArticleSet/PubmedArticle/PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]/text()'
        )
    }
    ret = []
    for k in sorted(set(idx) | more | linked):
        if k in more | linked:
            p = cache / k
            if not p.exists():
                p = cache / (k + "ht")
            data = p.read_bytes()
        else:
            p = prior / idx[k]["file"]
            data = p.read_bytes()
            assert hashlib.sha256(data).hexdigest() == idx[k]["sha256"]
        ps = paragraphs(data, p.name.endswith(("ht", "alt")))
        assert ps, k
        dx = sum(bool(re.search(D, x)) for x in ps)
        xs = sum(bool(re.search(X, x)) for x in ps)
        if dx and xs:
            ret.append([k, str(dx), str(xs)])
    return ret


sources = json.loads((root / "sources.json").read_text())
if not __debug__:
    raise RuntimeError("Run without -O")
check_counts()
hits = rows("flags.csv")
assert len(hits) == len({r["pmcid"] for r in hits}) == 100
assert len(rows("articles.csv")) == 62
assert len(rows("trials.csv")) == 23
if len(sys.argv) > 1:
    cache = Path(sys.argv[1])
    prior = Path(sys.argv[2])
    frame = (
        Path(sys.argv[3])
        if len(sys.argv) > 3
        else root / "../../2026-12-13-emc-trials/survey/frame.csv"
    )
    assert make_table(cache, frame, prior) == [list(r.values()) for r in hits]
    print(
        "Hashes, search counts, clinical extracts, two representations of Table 4 and text flags verified."
    )
