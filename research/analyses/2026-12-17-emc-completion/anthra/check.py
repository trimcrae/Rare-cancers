"""Replay the chemotherapy report audit, optionally checking the public receipts."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from math import comb
from pathlib import Path

here = Path(__file__).resolve().parent


def table(k):
    with (here / f"{k}.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def binomial_bound(upper):
    lo, hi = 0.0, 1.0
    for _ in range(70):
        p = (lo + hi) / 2
        prob = sum(
            comb(10, i) * p**i * (1 - p) ** (10 - i) for i in range(5 if upper else 4)
        )
        if prob > (0.025 if upper else 0.975):
            lo = p
        else:
            hi = p
    return round(100 * p, 1)


assert [binomial_bound(u) for u in (False, True)] == [12.2, 73.8]
checks, refs, coverage, passages, trials = map(
    table, ["checks", "references", "coverage", "passages", "registry"]
)
assert [v["id"] for v in checks] == [f"anthra-{i:02}" for i in range(1, 34)]
assert all(all(v.values()) for v in checks + coverage)
assert [v["root"] for v in checks[30:32]] == [checks[25]["root"], checks[29]["root"]]
assert Counter(v["record"] for v in coverage) == {
    "PMID:24345066": 23,
    "PMID:32967265": 1,
    "10.4172/clinical-practice.1000433": 1,
}
assert {v["area"] for v in coverage[:23]} == {
    "text",
    "tables",
    "figures",
    "results",
    "supplements",
    "linked sources",
}
assert [len(v["assessment"].split(", ")) for v in coverage[21:23]] == [22, 21]
assert len(refs) == 29 and len(passages) == 24 and len(trials) == 13
assert all(v["first_posted"] <= "2013-12-18" for v in trials)
assert sum(v["pmc"] == "3" and v["pdf_and_crossref"] != "3" for v in refs) == 26
assert sum(v["pdf_and_crossref"] == v["pubmed_volume"] != "" for v in refs) == 23
assert sum(v["method"].startswith("JATS") for v in passages) == 16
assert all(v["assessment"] and v["source_url"].startswith("https://") for v in refs)
manifest = json.loads((here / "sources.json").read_text())
items = manifest["items"]
for item in items.values():
    assert item["url"] and any(item.get(k) for k in ["checked", "utc", "time"])
    assert item.get("error") or len(item["sha256"]) == 64
assert all(v["record"] in manifest["identifiers"] for v in passages)
assert all(v["file"] in items for v in passages)
print(
    "33 checks, 29 references, 24 targeted citation screens, 13 registry records and coverage verified"
)

if len(sys.argv) > 1:
    import pymupdf
    from lxml import etree as e

    root = Path(sys.argv[1])

    def raw(k):
        return (root / k).read_bytes()

    def read(k):
        return json.loads(raw(k))

    def norm(v):
        return " ".join("".join(v.itertext()).split())

    def xml(k):
        return e.parse(str(root / k))

    for k, v in items.items():
        if "sha256" in v:
            assert hashlib.sha256(raw(k)).hexdigest() == v["sha256"], k
    x = xml("full.xml")

    def body(t):
        return [[norm(c) for c in v] for v in x.xpath(f'.//table-wrap[@id="T{t}"]//tr')]

    ta, tb, tc = map(body, [1, 2, 3])
    assert [v[0] for v in ta[1:]] == tc[0][1:]
    assert len(tb) == len(tc) == 12 and len(x.xpath(".//fig")) == 2
    assert len(x.xpath(".//contrib")) == 14 and len(x.xpath(".//aff")) == 9
    tb, tc = tb[1:], tc[1:]
    assert all(a[0] == b[0] == str(i) for i, (a, b) in enumerate(zip(tb, tc), 1))
    assert Counter(s for v in tb for s in v[7].split(", ")) == {
        "lung": 10,
        "LN": 5,
        "abdomen": 1,
        "bone": 1,
        "liver": 1,
        "soft tissue": 2,
        "buttock": 1,
    }
    assert Counter(("lung" in v[6], "lung" in v[7]) for v in tb) == {
        (True, True): 4,
        (False, True): 6,
        (False, False): 1,
    }
    assert sum(v[7] == "lung" for v in tb) == 4
    assert Counter(v[8] for v in tb) == {"PR": 4, "SD": 3, "PD": 3, "NV": 1}
    assert [v[9] for v in tb if v[8] == "PR"] == ["7*", "8", "8", "5*"]
    assert [v[9] for v in tb if v[9].endswith("*")] == ["7*", "5*", "5*"]
    assert [sum(int(v[9].strip("*")) > m for v in tb) for m in range(2, 11, 2)] == [
        10,
        7,
        5,
        1,
        0,
    ]
    for i, (positive, tested, restricted) in enumerate(
        [(3, 11, 2), (1, 9, 1), (7, 11, 6), (9, 10, 8)], 1
    ):
        calls = [v[i] for v in tc if v[i] != "not done"]
        pos = [v for v in calls if v.startswith("+")]
        assert (
            len(pos),
            len(calls),
            sum(v not in ["+ focal", "+ weak"] for v in pos),
        ) == (positive, tested, restricted)
    assert sum(v[1][0] == v[3][0] == "+" for v in tc) == 2
    assert [t[8] for t, u in zip(tb, tc) if u[2] == "+"] == ["NV"]
    assert Counter(t[8] for t, u in zip(tb, tc) if u[4].startswith("+")) == {
        "PR": 4,
        "PD": 2,
        "SD": 2,
        "NV": 1,
    }
    assert len(xml("assets").xpath('//*[local-name()="Key"]')) == 6
    assert {a for a in e.HTML(raw("article")).xpath("//@href") if "ESM" in a} == {
        items[k]["url"] for k in ["fig1.pdf", "fig2.pdf"]
    }
    with pymupdf.open(root / "pub.pdf") as pdf:
        assert len(pdf) == 7
        text = (
            pdf[5].get_text("text", clip=(0, 592, 300, 774))
            + pdf[5].get_text("text", clip=(300, 74, 595, 774))
            + pdf[6].get_text("text", clip=(0, 74, 305, 176))
        )
    fields = re.split(r"(?m)^(\d{1,2})\.\s*", text.strip())
    assert fields[1::2] == [v["number"] for v in refs]
    loc = [v["pdf_and_crossref"] for v in refs]
    assert [r.get("volume", "") for r in read("cr")["message"]["reference"]] == loc
    for vol, field in zip(loc, fields[2::2]):
        assert not vol or f"{vol}:" in "".join(field.split()).replace("(3):", ":")
    assert "92:205–206" in fields[34]
    assert read("recist")["message"]["page"] == "205-216"
    assert read("kaplan")["message"]["author"][0]["given"] == "E. L."
    assert read("kaplan")["message"]["volume"] == "53"
    pm = [v["pmc"] for v in refs]
    for tree in [x, xml("epmc")]:
        assert [r.findtext(".//volume", "") for r in tree.xpath(".//ref")] == pm
    assert [
        t["infons"].get("volume", "")
        for t in read("pmcbin")[0]["documents"][0]["passages"]
        if t["infons"].get("type") == "ref"
    ] == pm
    byid = {
        a.findtext("MedlineCitation/PMID"): a
        for a in xml("pubmed").findall("PubmedArticle")
    }
    main = byid["24345066"]
    assert main.find(".//CommentsCorrections") is None

    def mid(q):
        return q.findtext('.//pub-id[@pub-id-type="pmid"]', "")

    ids = [mid(q) for q in x.xpath(".//ref")]
    assert ids == [
        r.findtext('.//ArticleId[@IdType="pubmed"]', "")
        for r in main.findall(".//Reference")
    ]
    assert [
        byid[m].findtext(".//JournalIssue/Volume", "") if m else "" for m in ids
    ] == [v["pubmed_volume"] for v in refs]
    for targets in [
        main.findall(".//Reference/Citation"),
        e.HTML(raw("pmcpage")).xpath('//li[starts-with(@id,"B")]'),
    ]:
        assert [
            "3" if re.search(r";3(?:\(3\))?:", norm(q)) else "" for q in targets
        ] == pm
    for v in passages:
        if v["file"].startswith("PMC"):
            hits = []
            for j, b in enumerate(xml(v["file"]).xpath(".//ref"), 1):
                if mid(b) and mid(b) in ids:
                    i = ids.index(mid(b))
                    if loc[i]:
                        hits.append(f"{j}/{i + 1}/" + b.findtext(".//volume", "-"))
            assert (" ".join(hits) or "none") == v["matches"]
            assert not any(h.endswith("/3") for h in hits)
    for k in ["updates", "caseup", "oguraup2"]:
        assert read(k)["message"]["total-results"] == 0
    case = e.HTML(raw("casereport"))
    assert "Cancer. 3, 1504-1521" in norm(case.xpath('//*[@id="ref-5"]')[0])
    assert (
        "dedifferentiated ecm" in norm(case).lower()
        and "dedifferentiated ecm" in norm(x.getroot()).lower()
    )
    assert "Stacchiotti" in norm(case.xpath('//*[@id="ref-18"]')[0])
    assert loc[3] == "83" and pm[3] == "3"
    assert read("oguracr")["message"]["reference"][57]["first-page"] == "4132"
    with pymupdf.open(root / "pdf2") as p:
        assert "2012,9,4132–4138" in "".join(p[12].get_text().split())
    assert mid(xml("PMC7563993").xpath(".//ref")[57]) == ids[14] == "22678528"
    assert loc[14:16] == ["132", "9"]
    assert read("early")["esearchresult"]["idlist"] == ["23775297", "18830667"]
    assert [
        s["protocolSection"]["identificationModule"]["nctId"]
        for s in read("earlytrial")["studies"]
    ] == [a["nct"] for a in trials]
    status = read("views")["protocolSection"]["statusModule"]
    assert (
        status["studyFirstPostDateStruct"]["date"] == "2014-02-19"
        and status["startDateStruct"]["date"] == "2014-06"
    )
    print("Raw hashes, public versions, row cross-checks and linked sources verified")
