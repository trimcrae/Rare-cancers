"""Verify four bibliographic groups and test the September exception explicitly."""

import csv
import gzip
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

if not __debug__:
    raise ValueError("Checks require assertions enabled")
base = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def normalized(s):
    return re.sub("[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()))


manifest = json.loads((base / "sources.json").read_text())
groups = read(base / "groups.csv")
assert groups == manifest["reports"]
byname = {g["group"]: g for g in groups}


def keys(row):
    return {row[x] for x in ["pmid", "pmcid", "doi", "other_doi"] if row.get(x)}


index = {k: g["group"] for g in groups for k in keys(g)}
assert len(index) == sum(len(keys(g)) for g in groups) == 11


def assign(row):
    ids = keys(row)
    if ids == {"33500692", "PMC8645513", "10.25259/cytojournal_69_2019"}:
        ids.remove("PMC8645513")
    hits = {index[k] for k in ids}
    if len(hits) != 1:
        raise ValueError(f"Unresolved group {hits}")
    return hits.pop()


obs = read(base / "occurrences.csv")
assert all(assign(row) == row["group"] for row in obs)
assert Counter(row["group"] for row in obs) == {
    "domanski": 6,
    "rao": 5,
    "dubal": 2,
    "inuganti": 1,
}
# The exception applies only to the complete observed historical tuple.
try:
    assign({"pmid": "33500692", "pmcid": "PMC8645513"})
except ValueError:
    pass
else:
    raise AssertionError("Ambiguous link was silently accepted")
print("14 inventory occurrences, 4 reports. The pleural case remains distinct.")
# When installed in the review, compare every implicated row to its inventory.
tables = ["search/records.csv", "historical.csv", "supplement/candidates.csv"]
if all((base.parent / n).exists() for n in tables):
    observed = []
    for filename in tables:
        for r in read(base.parent / filename):
            if keys(r) & index.keys():
                observed.append(
                    [
                        filename,
                        r.get("route", r.get("source")),
                        r.get("key", r.get("locations")),
                        r["pmid"],
                        r["pmcid"],
                        r["doi"],
                        assign(r),
                    ]
                )
    assert observed == [list(row.values()) for row in obs]
    print("Matched all three local inventories.")
if len(sys.argv) == 2:
    raw = Path(sys.argv[1])

    def obj(name):
        return json.loads((raw / name).read_text())

    for e in manifest["sources"]:
        if e["coverage"] == "unavailable evidence":
            continue
        path = raw / e["file"]
        data = (
            gzip.decompress(path.read_bytes())
            if e.get("digest") == "uncompressed"
            else path.read_bytes()
        )
        assert hashlib.sha256(data).hexdigest() == e["sha256"], path

    def pm(name, pmid):
        [article] = [
            x
            for x in ET.parse(raw / name).findall(".//PubmedArticle")
            if x.findtext("MedlineCitation/PMID") == pmid
        ]
        assert not article.findall(".//CommentsCorrections")
        return article

    def ids(article):
        return {
            x.get("IdType"): x.text
            for x in article.findall("PubmedData/ArticleIdList/ArticleId")
        }

    def cr(k):
        c = obj(f"{k}.cr")["message"]
        assert not (c.get("update-to") or c.get("updated-by") or c.get("relation"))
        return c

    for key, j, f in [("domanski", 1, "pm0400.xml"), ("rao", 3, "pm0500.xml")]:
        g = byname[key]
        p = pm(f, g["pmid"])
        m = ids(p)
        c = cr(j)
        assert m["doi"].lower() == g["other_doi"] and c["DOI"] == g["doi"]
        assert normalized(p.findtext(".//ArticleTitle")) == normalized(c["title"][0])
        assert [
            normalized(x.text) for x in p.findall(".//AuthorList/Author/LastName")
        ] == [normalized(x["family"]) for x in c["author"]]
        assert p.findtext(".//Journal/ISSN") in c["ISSN"]
        assert (
            p.findtext(".//PubDate/Year")
            == str(c["published"]["date-parts"][0][0])
            == g["year"]
        )
        for field in ["volume", "issue"]:
            assert p.findtext(".//JournalIssue/" + field.title()) == c[field]
        start, end = p.findtext(".//MedlinePgn").split("-")
        if len(end) < len(start):
            end = start[: -len(end)] + end
        assert f"{start}-{end}" == c["page"] == g["pages"]
        oa = obj(f"{j}.oa")
        assert (
            oa["ids"]["pmid"].endswith("/" + g["pmid"])
            and oa["ids"]["doi"].endswith("/" + g["doi"])
            and not oa["is_retracted"]
        )
    assert [
        k["data"]["value"] for k in obj("0.handle")["values"] if k["type"] == "HS_ALIAS"
    ] == [byname["domanski"]["doi"]]
    assert cr(0) == cr(1)
    assert (
        obj("2.handle")["responseCode"] == 100 and obj("3.handle")["responseCode"] == 1
    )
    assert ids(pm("pm0500.xml", "10330205"))["pii"] == "S1084859296000070"
    assert cr(3)["alternative-id"] == ["S1084859296700255"]
    print(
        "Confirmed a registered alias and a separate title/author/journal match with unresolved old DOI."
    )
    old = json.loads(gzip.decompress((raw / "expanded-006.json.gz").read_bytes()))
    [hist] = [z for z in old["resultList"]["result"] if z.get("pmid") == "33500692"]
    assert hist["pmcid"] == "PMC8645513" and hist["doi"] == byname["inuganti"]["doi"]
    fresh = pm("33500692.xml", "33500692")
    assert ids(fresh)["pmc"] == "PMC7827372" and fresh.findtext(".//MedlinePgn") == "29"
    assert fresh.findtext(".//ELocationID[@EIdType='pii']") == "1"
    for f in ("inuganti.ep", "nodepmc.ep", "nodedoi.ep"):
        [y] = obj(f)["resultList"]["result"]
        assert (
            y["pmid"] == "33500692"
            and y["pmcid"] == "PMC7827372"
            and y["pageInfo"] == "29"
        )
    for f in ("pmquery", "pmdoi"):
        assert obj(f)["esearchresult"]["count"] == "0"
    for key, j, stem in [("inuganti", 4, "nodes"), ("dubal", 5, "pleural")]:
        g = byname[key]
        m = cr(j)
        a = ET.parse(raw / (stem + ".xml"))
        xmlids = {
            z.get("pub-id-type"): z.text
            for z in a.findall(".//article-meta/article-id")
        }
        assert xmlids["pmcid"] == g["pmcid"] and xmlids.get("pmid", "") == g["pmid"]
        assert m["DOI"] == xmlids["doi"].lower() == g["doi"]
        assert normalized(m["title"][0]) == normalized(
            "".join(a.find(".//article-title").itertext())
        )
        assert [x["family"] for x in m["author"]] == [
            x.text for x in a.findall(".//contrib-group/contrib/name/surname")
        ]
        assert m["page"] == g["pages"] == a.findtext(".//article-meta/elocation-id")
        assert not a.findall(".//related-article")
        assert g["doi"] in (raw / f"{j}.doi").read_text().lower()
        pdf = subprocess.check_output(
            ["pdftotext", "-layout", raw / (stem + ".pdf"), "-"]
        ).decode()
        assert "2021;18:" + g["pages"] + "." in pdf
        for identifier in [g["pmcid"], g["pmid"]]:
            if not identifier:
                continue
            [mapping] = obj(identifier + ".map")["records"]
            assert (
                mapping["pmcid"] == g["pmcid"]
                and str(mapping.get("pmid", "")) == g["pmid"]
                and mapping["doi"].lower() == g["doi"]
            )
        body = " ".join("".join(a.find(".//body").itertext()).split()).lower()
        if stem == "pleural":
            assert (
                "consistent with metastatic emc" in body
                and "biopsy of the lung mass" in body
            )
        else:
            assert (
                "metastatic melanotic medullary carcinoma thyroid" in body
                and "chondrosarcoma" not in body
            )
    for f in ("pleural.ep", "dubladoi.ep"):
        [entry] = obj(f)["resultList"]["result"]
        assert entry.get("pmcid") == "PMC8645513" and not entry.get("pmid")
    assert obj("pair.pmc")["result"]["7827372"]["pages"] == "29"
    assert obj("pair.pmc")["result"]["8645513"]["title"].startswith(
        "An uncommon diagnosis"
    )
    for name, j in [("inuganti", 4), ("dubal", 5)]:
        check_group = byname[name]
        pmc = obj("pair.pmc")["result"][check_group["pmcid"][3:]]
        article_ids = {x["idtype"]: x["value"] for x in pmc["articleids"]}
        assert article_ids.get("pmid", "") == check_group["pmid"]
        assert article_ids["doi"].lower() == check_group["doi"]
        assert normalized(pmc["title"]) == normalized(cr(j)["title"][0])
    assert normalized(fresh.findtext(".//ArticleTitle")) == normalized(
        cr(4)["title"][0]
    )
    assert ids(fresh)["doi"].lower() == byname["inuganti"]["doi"]
    print("Confirmed two separate CytoJournal cases and the historical PMCID mismatch.")
