"""Validate linked-report metadata offline or verify archived public responses."""

import csv
import hashlib
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from shutil import which
from subprocess import check_output
from urllib.parse import unquote

here = Path(__file__).resolve().parent
prior = here.parents[1] / "2026-12-16-emc-tables"
frozen = here.parents[1] / "2026-12-16-emc-systematic" / "inventory.csv"
thesis = "urn:nbn:de:hbz:38-804708"
alias = "10.1371/journal.pone.0280508"
manifest = json.loads((here / "sources.json").read_text())
files = manifest["files"]


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def norm(s):
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()))


def join_id(r):
    return {
        i.lower()
        for field in ["doi", "other_doi", "pmid", "pmcid", "openalex", "record"]
        for i in r.get(field, "").split("|")
        if i
    }


def crosswalk():
    old = read(frozen)
    assert len(old) == 2930
    keys = defaultdict(set)
    for r in old:
        for k in join_id(r):
            keys[k].add(r["record"])
    hits = defaultdict(list)
    for r in read(prior / "evidence.csv"):
        hits[r["report"].lower()].append("tables/" + r["section"] + "#" + r["id"])
    for f in sorted(here.parent.glob("*/checks.csv")):
        for r in read(f):
            hits[r["report"].lower()].append(
                "recurrence/" + f.parent.name + "#" + r["id"]
            )
    assert all(len(keys[k]) == 1 for k in hits if k in keys)
    return old, keys, hits


def text(z):
    return "".join(z.itertext())


class Meta(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta" and "name" in a:
            self.values[a["name"]] = a.get("content")


def load(d, name):
    return json.loads((d / name).read_text())


def parse(d, expected):
    for name, meta in files.items():
        if meta["status"] == 200:
            assert (
                hashlib.sha256((d / name).read_bytes()).hexdigest() == meta["sha256"]
            ), name
    search = load(d, "search.json")["esearchresult"]
    query = unquote(files["search.json"]["url"].split("&term=")[1])
    assert set(re.findall(r'"(.*?)"\[AID\]', query)) == expected - {thesis}
    assert int(search["count"]) == len(search["idlist"]) == 22
    pm, related = {}, {}
    for filename in ["articles.xml", "comments.xml"]:
        ids = set()
        for paper in ET.parse(d / filename).iter("PubmedArticle"):
            identifiers = {
                e.get("IdType"): e.text
                for e in paper.findall("PubmedData/ArticleIdList/ArticleId")
            }
            doi = identifiers["doi"].lower()
            assert doi not in pm
            pmid = identifiers["pubmed"]
            assert pmid == paper.findtext("MedlineCitation/PMID")
            ids.add(pmid)
            m = paper.find("MedlineCitation/Article")
            dat = m.find("ArticleDate")
            pub_date = "-".join(e.text for e in dat) if dat is not None else ""
            pm[doi] = {
                "pmid": pmid,
                "pmcid": identifiers.get("pmc", ""),
                "title": text(m.find("ArticleTitle")),
                "language": m.findtext("Language"),
                "date": pub_date,
                "venue": m.findtext("Journal/ISOAbbreviation"),
            }
            if filename == "articles.xml":
                for v in paper.findall(
                    "MedlineCitation/CommentsCorrectionsList/CommentsCorrections"
                ):
                    related[v.findtext("PMID")] = (doi, v.get("RefType"))
        assert ids == (
            set(search["idlist"]) if filename == "articles.xml" else set(related)
        )
    works = load(d, "works.json")["results"]
    data = {w["doi"].removeprefix("https://doi.org/").lower(): w for w in works}
    assert len(data) == len(works) == 27
    assert set(data) == expected - {thesis} | {
        k for k, v in pm.items() if v["pmid"] in related
    }
    output = {}
    for k, x in data.items():
        c = load(d, k.replace("/", "_") + ".crossref")["message"]
        assert c["DOI"].lower() == k
        assert x["language"] == "en"
        if k in pm:
            r = pm[k]
            assert x["ids"]["pmid"].split("/")[-1] == r["pmid"]
            if x["ids"].get("pmcid"):
                assert x["ids"]["pmcid"].split("/")[-1].removeprefix("PMC") == r[
                    "pmcid"
                ].removeprefix("PMC")
            r["date_basis"] = "PubMed electronic"
            if not r["date"]:
                r["date"] = x["publication_date"]
                r["date_basis"] = "OpenAlex"
                if k.startswith("10.21037/"):
                    r["date"] = r["date"][:7]
                    r["date_basis"] = "PubMed issue month"
                if k == "10.1001/jamaoncol.2023.0056":
                    assert "March 30, 2023" in (d / "JAMAprime.html").read_text()
                    r["date_basis"] = "PMC online line"
            if r["pmid"] in related:
                r["linked_to"], r["link"] = related[r["pmid"]]
        else:
            r = {
                "pmid": "",
                "pmcid": "",
                "title": c["title"][0],
                "venue": c["container-title"][0],
                "language": "eng",
                "date_basis": "publisher PDF p1",
            }
            r["date"] = {
                "10.20473/joints.v15i1.2026.56-67": "2026-04-30",
                "10.5603/ocp.100872": "2024-08-12",
            }[k]
        r["openalex"] = x["id"].split("/")[-1]
        r["doi"] = k
        output[k] = r
    m = Meta()
    m.feed((d / "thesis.html").read_text())
    a = m.values
    assert a["eprints.urn"] == thesis and a["eprints.language"] == "eng"
    oa = load(d, "thesisOA.json")
    assert norm(oa["title"]) == norm(a["eprints.title"])
    output[thesis] = {
        "pmid": "",
        "pmcid": "",
        "doi": "",
        "title": a["eprints.title"],
        "language": a["eprints.language"],
        "date": a["eprints.datestamp"][:10],
        "date_basis": "repository datestamp",
        "openalex": oa["id"].split("/")[-1],
        "venue": "Universität zu Köln",
    }
    return output


def notice(d):
    a, b = (ET.parse(d / name) for name in ("c0.xml", "PMC12249201.xml"))
    assert b.getroot().get("article-type") == "correction"
    assert any(
        e.get("related-article-type") == "correction-forward"
        and e.get("{http://www.w3.org/1999/xlink}href") == "PMC12249201"
        for e in a.iter("related-article")
    )

    def margin(t):
        w = next(z for z in t.iter("table-wrap") if z.findtext("label") == "Table 3")
        assert "surgical margins" in text(w.find("caption"))
        return [
            ["".join(text(cell).split()) for cell in row]
            for row in w.find("table").iter("tr")
        ]

    assert len(margin(a)) == 6 and margin(a) == margin(b)
    assert "Table 3" in text(b.find("body"))
    park = next(z for z in a.iter("ref") if z.get("id") == "B111-cancers-17-00401")
    assert "10.1186/s40644-023-00645-9" in text(park)
    assert any(x.get("rid") == park.get("id") for x in a.iter("xref"))
    assert "Published 2025-1-1" in (d / "jca.html").read_text()
    if which("pdftotext"):
        for n, s in [("c2.pdf", "12.08.2024"), ("c5.pdf", "30 April 2026")]:
            page = check_output(
                ["pdftotext", "-f", "1", "-l", "1", "-layout", str(d / n), "-"],
                text=True,
            )
            assert s in page


def main():
    records = read(here / "records.csv")
    rows = {r["key"]: r for r in records}
    assert len(rows) == len(records) == len({r["record"] for r in records}) == 28
    assert Counter(r["disposition"] for r in records) == {
        "existing_alias": 1,
        "candidate": 24,
        "linked_comment": 2,
        "linked_notice": 1,
    }
    old, keys, hits = crosswalk()
    assert len(hits) == 79
    direct = set(hits) & set(keys)
    missing = set(hits) - direct
    assert len(direct) == 54
    assert missing == {
        k
        for k, r in rows.items()
        if r["disposition"] in ("candidate", "existing_alias")
    }
    titles = {norm(x["title"]) for x in old}
    assert rows[alias]["record"] == "PMID:36857355"
    assert rows["10.1186/s12885-024-13159-9"]["record"] == "PMID:39567898"
    for k, r in rows.items():
        assert r["date"][:4] == r["year"] and r["date"] <= "2026-12-15"
        assert manifest["identifiers"][k]["url"] == r["url"]
        if r["pmid"]:
            assert (
                manifest["identifiers"][k]["pubmed_url"]
                == "https://pubmed.ncbi.nlm.nih.gov/" + r["pmid"] + "/"
            )
        assert r["language"] == "eng" and r["title"] and r["note"] and r["screen"]
        assert r["doi"] == k or (k == thesis and not r["doi"])
        assert r["record"] == ("PMID:" + r["pmid"] if r["pmid"] else k)
        matches = join_id(r) & set(keys)
        if k == alias:
            assert all(keys[j] == {r["record"]} for j in matches)
            assert {"36857355", "pmc9977011"} <= matches
            assert norm(r["title"]) in titles
        else:
            assert not matches and norm(r["title"]) not in titles
        if k in hits:
            assert r["origin"] == "|".join(hits[k])
        else:
            assert (
                r["linked_to"] in missing
                and r["origin"] == "PubMed:" + r["link"] + ":" + r["linked_to"]
            )
    assert len({r["openalex"] for r in records}) == 28
    print(
        "79 report keys. 54 direct matches, 1 recovered alias, 24 candidates. Separately 2 comments and 1 correction."
    )
    if len(sys.argv) > 1:
        d = Path(sys.argv[1])
        out = parse(d, missing)
        assert set(out) == set(rows)
        for key, fields in out.items():
            for name, value in fields.items():
                assert rows[key][name] == value, (key, name)
        notice(d)
        print(
            "Receipt hashes, identifier joins, source dates and corrected margin table verified."
        )


if __name__ == "__main__":
    main()
