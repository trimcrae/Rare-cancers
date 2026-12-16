"""Verify the DOI crosswalk offline. Optionally replay the public metadata."""

import csv
import gzip
import hashlib
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

here = Path(__file__).resolve().parent
analyses = here.parents[1]
frozen = analyses / "2026-12-16-emc-systematic/inventory.csv"
prior = analyses / "2026-12-16-emc-recurrence/additions/records.csv"
pre = "10.1101/2023.11.18.567667"
journal = "10.1038/s43856-024-00522-x"
alias = "10.3892/ol.2024.14377"
cab = "10.1158/1078-0432.ccr-21-2480"
editorial = "10.1158/1078-0432.ccr-28-2-hi"
case = "10.1159/000534935"
sections = ["apatinib", "death", "imaging", "posthoc", "radiomics", "young"]
sources = json.loads((here / "sources.json").read_text())


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def norm(s):
    return re.sub("[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()))


def ids(r):
    return {
        x.lower()
        for field in ["doi", "other_doi", "pmid", "pmcid", "openalex", "record"]
        for x in r.get(field, "").split("|")
        if x
    }


def links(rows, incoming, inventory=frozen, previous=prior):
    old = read(inventory)
    extra = read(previous)
    assert len(old) == 2930 and len(extra) == 28
    for k, r in incoming.items():
        match = [
            s for s in old if ids(s) & ids(r) or norm(s["title"]) == norm(r["title"])
        ]
        assert not any(
            ids(s) & ids(r) or norm(s["title"]) == norm(r["title"]) for s in extra
        )
        if k == alias:
            assert [s["record"] for s in match] == [r["record"]]
            s = match[0]
            assert (
                not s["doi"]
                and not s["year"]
                and not s["other_doi"]
                and s["rows"] == "C2200"
            )
            assert all(s[f] == r[f] for f in ["pmid", "pmcid", "title", "screen"])
        else:
            assert not match, k
    for k, r in rows.items():
        match = [s for s in old if k in ids(s) or r["record"] == s["record"]]
        if r["match"] in ("candidate", "linked_comment", "linked_preprint"):
            assert not match
        else:
            assert len(match) == 1
            s = match[0]
            assert (k in ids(s)) == (r["match"] == "direct")
            assert all(s[f] == r[f] for f in ["record", "rows", "screen", "pmid"])
            assert not s["pmcid"] or s["pmcid"] == r["pmcid"]


def parse(d):
    files = sources["items"]
    for name, r in files.items():
        if r.get("status") == 200:
            assert hashlib.sha256((d / name).read_bytes()).hexdigest() == r["sha256"], (
                name
            )
        else:
            assert r["outcome"]

    def load(n):
        return json.loads((d / n).read_bytes())

    metadata = {}
    related = []
    for query, filename in [
        ("search.json", "articles.xml"),
        ("extras.json", "extras.xml"),
        ("subsets.json", "subsets.xml"),
        ("", "linked.xml"),
    ]:
        collected = {}
        for p in ET.parse(d / filename).iter("PubmedArticle"):
            a = {
                t.get("IdType"): t.text
                for t in p.findall("PubmedData/ArticleIdList/ArticleId")
            }
            k = a["doi"].lower()
            pmid = a["pubmed"]
            assert pmid == p.findtext("MedlineCitation/PMID")
            for e in p.findall(
                "MedlineCitation/CommentsCorrectionsList/CommentsCorrections"
            ):
                if query:
                    related.append((k, e.get("RefType"), e.findtext("PMID")))
                elif e.findtext("PMID") == "34716194":
                    assert e.get("RefType") == "CommentIn"
            m = p.find("MedlineCitation/Article")
            if k == editorial:
                assert "Editorial" in [
                    x.text for x in m.findall("PublicationTypeList/PublicationType")
                ]
                assert [t.text for t in m.find("Journal/JournalIssue/PubDate")] == [
                    "2022",
                    "Jan",
                    "15",
                ]
            dt = m.find("ArticleDate")
            date = "-".join(e.text for e in dt) if dt is not None else ""
            if k == editorial:
                date = "2022-01-15"
            collected[k] = {
                "pmid": pmid,
                "pmcid": a.get("pmc", ""),
                "title": "".join(m.find("ArticleTitle").itertext()),
                "language": m.findtext("Language"),
                "date": date,
                "venue": m.findtext("Journal/ISOAbbreviation"),
                "date_basis": "PubMed issue" if k == editorial else "PubMed electronic",
            }
        if query:
            hits = load(query)["esearchresult"]
            assert int(hits["count"]) == len(collected) == len(hits["idlist"])
            assert set(hits["idlist"]) == {x["pmid"] for x in collected.values()}
            assert set(
                re.findall(r'"(.*?)"\[AID\]', unquote(files[query]["url"]))
            ) == set(collected)
        metadata.update(collected)
    assert related == [(cab, "CommentOn", metadata[editorial]["pmid"])]
    cr = {}
    for name, r in files.items():
        if name.endswith(".cr") and r.get("status") == 200:
            c = load(name)["message"]
            assert not any(c.get(x) for x in ["update-to", "updated-by"])
            cr[c["DOI"].lower()] = c
    assert set(metadata) <= set(cr)
    updates = set()
    for f in [
        "updates.json",
        "extrasupdates.json",
        "subsetsupdates.json",
        "preupdates",
    ]:
        result = load(f)["message"]
        assert result["total-results"] == 0 and result["items"] == []
        updates.update(re.findall("updates:([^,&]+)", files[f]["url"]))
    assert updates == set(metadata) | {pre}
    for i in range(1, 9):
        x = load(f"oa{i}.json")
        k = x["doi"].split("doi.org/")[1].lower()
        m = metadata[k]
        assert not x["is_retracted"] and x["language"] == "en"
        assert x["ids"]["pmid"].split("/")[-1] == m["pmid"]
        assert x["ids"].get("pmcid", "").split("/")[-1] == m["pmcid"].removeprefix(
            "PMC"
        )
        assert x["publication_date"] == m["date"]
        m["openalex"] = x["id"].split("/")[-1]
        assert norm(m["title"]) == norm(cr[k]["title"][0]), k

    def refs(c, rel):
        return {r["id"].lower() for r in c["relation"][rel]}

    c = load("precr")["message"]
    (p,) = load("preapi")["collection"]
    assert refs(c, "is-preprint-of") == {journal} and refs(
        cr[journal], "has-preprint"
    ) == {pre}
    assert (
        p["doi"] == pre == c["DOI"]
        and p["published"] == journal
        and p["version"] == "1"
    )
    assert c["posted"]["date-parts"] == [[2023, 11, 20]] and p["date"] == "2023-11-20"
    assert p["title"] == c["title"][0] and p["server"] == "bioRxiv"
    assert any(
        x["key"].endswith(".13") and x.get("DOI") == "10.1089/jayao.2020.0010"
        for x in c["reference"]
    )
    assert load("prepm")["esearchresult"]["idlist"] == []
    assert load("preoa")["id"].split("/")[-1] == metadata[journal]["openalex"]
    assert load("preoa")["doi"].lower().endswith(journal)
    metadata[pre] = {
        "title": p["title"],
        "date": p["date"],
        "date_basis": "bioRxiv v1",
        "venue": p["server"],
        "pmid": "",
        "pmcid": "",
        "openalex": "",
    }
    supp = refs(cr[cab], "is-supplemented-by")
    versions = {x["doi"].lower() for x in load("collection")}
    assert len(supp) == 3 and versions == {s + ".v1" for s in supp}
    assert refs(cr[cab], "has-preprint") == versions | {
        "10.1158/1078-0432.c.6531276",
        "10.1158/1078-0432.c.6531276.v1",
    }
    for k in supp | versions:
        assert refs(cr[k], "is-supplement-to") == {cab}
        assert cr[k]["title"][0].startswith("Supplementary Data")
    for k in refs(cr[cab], "has-preprint") - versions:
        assert refs(cr[k], "is-preprint-of") == {cab}
        assert "/collections/" in cr[k]["resource"]["primary"]["URL"]
    fig = load("fig")
    receipt = json.loads((here / "supplement.json").read_text())
    assert receipt == {
        **{k: fig[k] for k in ["title", "doi", "url"]},
        "concept_doi": fig["doi"].removesuffix(".v1"),
        "parent": case,
    }
    assert refs(cr[case], "is-supplemented-by") == {fig["doi"].removesuffix(".v1")}
    assert fig["related_materials"][0]["identifier"] == case
    (item,) = fig["files"]
    assert item["name"] == "Supplementary material-CARE_checklist.pdf"
    assert (
        files["figpdf"]["url"] == item["download_url"]
        and item["size"] == files["figpdf"]["bytes"]
    )
    return metadata


def get_preprint(d):
    with gzip.open(d / "epids.gz") as g:
        assert b"PPR762588" in g.read().splitlines()
    data = b""
    with gzip.open(d / "PPR634307_PPR805750.xml.gz") as g:
        while block := g.read(2**20):
            *items, data = (data + block).split(b"</article>")
            for v in items:
                if b">PPR762588<" in v:
                    raw = v[v.index(b"<article ") :] + b"</article>"
                    assert (
                        hashlib.sha256(raw).hexdigest()
                        == sources["targets"]["PPR762588"]["sha256"]
                    )
                    return ET.fromstring(raw)
    raise ValueError("PPR762588 absent")


def compare(d):
    passages = []
    for x, k, ref in [
        (get_preprint(d), pre, "R13"),
        (ET.parse(d / "PMC11102500"), journal, "CR13"),
    ]:
        assert k in {a.text for a in x.iter("article-id")}
        assert "10.1089/jayao.2020.0010" in "".join(
            x.find(f".//ref[@id='{ref}']").itertext()
        )
        (p,) = [
            p
            for p in x.iter("p")
            if "chemoresistant in AYA patients" in "".join(p.itertext())
        ]
        assert any(a.get("rid") == ref for a in p.iter("xref"))
        t = "".join(p.itertext())
        passages.append(
            t[
                t.index("A recent study showed") : t.index(
                    "paediatric patients.", t.index("A recent study showed")
                )
            ]
        )
    assert passages[0] == passages[1]


def main():
    entries = read(here / "crosswalk.csv")
    supplement = read(here / "records.csv")
    rows = {r["key"]: r for r in entries}
    incoming = {r["key"]: r for r in supplement}
    assert len(rows) == len(entries) == len({r["record"] for r in entries})
    assert len(incoming) == len(supplement)
    assert set(rows) == set(sources["articles"])
    assert set(incoming) == {k for k, r in rows.items() if r["match"] != "direct"}
    assert Counter(r["match"] for r in entries) == {
        "direct": 23,
        "existing_alias": 1,
        "candidate": 6,
        "linked_preprint": 1,
        "linked_comment": 1,
    }
    for k, r in rows.items():
        a = sources["articles"][k]
        assert k == a["doi"].lower() and a["url"] == "https://doi.org/" + a["doi"]
        if k != pre:
            assert r["record"] == "PMID:" + r["pmid"]
            assert a["pmid"] == "https://pubmed.ncbi.nlm.nih.gov/" + r["pmid"] + "/"
        if k in incoming:
            m = incoming[k]
            assert all(
                m[f] == r[f] for f in ["record", "pmid", "pmcid", "screen", "origin"]
            )
            assert (
                m["disposition"] == r["match"]
                and m["doi"] == k
                and m["year"] == m["date"][:4]
            )
            assert m["date"] <= "2026-12-15" and m["url"] == "https://doi.org/" + k
            assert m["note"] and m["screen"] == "pending"
    assert rows[alias]["record"] == "PMID:38638849" and rows[alias]["rows"] == "C2200"
    assert rows[pre]["record"] == "DOI:" + pre and incoming[pre]["linked_to"] == journal
    assert incoming[editorial]["linked_to"] == cab
    if frozen.exists() and prior.exists():
        links(rows, incoming)
    for s in sections:
        p = here.parent / s / "checks.csv"
        if p.exists():
            assert {r["report"].lower() for r in read(p)} <= rows.keys()
    if len(sys.argv) == 2:
        d = Path(sys.argv[1])
        parsed = parse(d)
        compare(d)
        assert set(parsed) == set(rows)
        for k, m in parsed.items():
            assert all(rows[k][f] == m[f] for f in ("pmid", "pmcid"))
            if k in incoming:
                assert all(incoming[k][f] == v for f, v in m.items()), k
        (p,) = json.loads((d / "epmc3").read_text())["resultList"]["result"]
        assert (
            p["id"] == "PPR762588"
            and p["doi"] == pre
            and p["firstPublicationDate"] == incoming[pre]["date"]
        )
    print(
        "Verified 30 input reports, 6 new candidates among them, 1 alias and 2 further linked documents."
    )


if __name__ == "__main__":
    main()
