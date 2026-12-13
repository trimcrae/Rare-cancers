"""Replay the paired search using frozen records or hash-checked source files."""

import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from extend import check as check_extra

BASE = Path(__file__).resolve().parent
rx = re.compile(
    r"myxoid[\W_]*chondr(?:o|ω)[\W_]*sarc|myxoid[\W_]*chondr(?!oma)|\bNR4A[ -]?3|(?<![a-z])(?:E[ -]?MCS?|E[ -]?SMCS?|EMCHS)(?![a-z])|extraskeletal[\W_]+myxo|extra[ -]?skel\w*\s+mx\b",
    re.IGNORECASE,
)


def table(file):
    with (BASE / file).open() as f:
        records = list(csv.DictReader(f))
    result = {r["pmcid"]: r for r in records}
    assert len(result) == len(records)
    return result


def sha(b):
    return hashlib.sha256(b).hexdigest()


def text(node):
    return " ".join("".join(node.itertext()).split())


def extract(doc, q):
    return " ".join(" ".join(text(x) for x in doc.xpath(q)).split())


def verify(path, rows, queries):
    from lxml import etree as et
    from lxml import html

    def inp(key, d):
        assert Path(key).name == key
        b = (path / key).read_bytes()
        assert sha(b) == d["sha256"], key
        return b

    info = {}
    for key, d in queries.items():
        if key == "plan_sha256":
            continue
        b = inp(key, d)
        if key.startswith("pub") and key != "pubids":
            for paper in et.fromstring(b).xpath("//PubmedArticle"):
                pm = paper.findtext('.//ArticleId[@IdType="pmc"]')
                info[pm] = (
                    paper.findtext(".//PMID"),
                    extract(paper, ".//ArticleTitle"),
                    extract(paper, ".//AbstractText"),
                )
        elif key != "pubids":
            ids = json.loads(b)["esearchresult"]["idlist"]
            assert len(set(ids)) == d["count"] == len(ids)
            col = {"m0": "core", "pmcphase": "clinical", "pmcother": "words"}[key]
            assert set(ids) == {
                row["pmid"] if key == "m0" else pm[3:]
                for pm, row in rows.items()
                if row[col] == "1"
            }
    assert set(info) == {pm for pm, r in rows.items() if r["core"] == "1"}
    for pm, r in rows.items():
        k = r["file"]
        data = inp(k, r)
        web = k.endswith(("ht", "alt"))
        if web:
            # Spaced extraction also checks web reference lists, a source of false positives.
            spaced = html.fromstring(data).xpath("//article")
            doc = html.fromstring(data)
            for x in doc.xpath(
                '//script|//style|//aside|//section[starts-with(@id,"ref-list") or @id="references"]|//div[@class="ref-list"]|//section[@class="ref-list"]'
            ):
                x.getparent().remove(x)
            title, abstract = (
                extract(doc, "//h1"),
                extract(doc, '//section[@class="abstract"]'),
            )
            body = extract(doc, "//article")
        else:
            doc = et.fromstring(data)
            spaced = doc.xpath("//body|//floats-group")
            title = extract(doc, "//article-meta/title-group/article-title")
            abstract = extract(doc, "//article-meta/abstract")
            body = extract(doc, "//body") + " " + extract(doc, "//floats-group")
        if pm in info:
            mid, title, abstract = info[pm]
            assert mid == r["pmid"]
        if not title and web:
            title = extract(doc, "//title")
        assert r["title"] == title, pm
        assert bool(rx.search(title + " " + abstract)) == (
            r["title_abstract_hit"] == "1"
        ), pm
        if r["access"] == "article":
            assert len(body) >= 500, pm
            body += " " + " ".join(
                " ".join(" ".join(x.itertext()) for x in spaced).split()
            )
            assert bool(rx.search(body)) == (r["content_hit"] == "1"), pm
    print("Verified searches, article hashes, titles and term flags")


def main():
    arg = argparse.ArgumentParser()
    arg.add_argument("--cache", type=Path)
    path = arg.parse_args().cache
    q = json.loads((BASE / "queries.json").read_text())
    assert q["plan_sha256"] == sha((BASE / "plan.md").read_bytes())
    rows, decisions = table("frame.csv"), table("decisions.csv")
    assert len(rows) == 945
    check_extra(rows, path)
    assert all(
        len(r["sha256"]) == 64 and r["url"].startswith("https://")
        for r in rows.values()
    )
    core = {k: r for k, r in rows.items() if r["core"] == "1"}
    assert len(core) == 659 == len({r["pmid"] for r in core.values()})
    assert all(r["access"] == "article" for r in core.values())
    assert sum(r["title_abstract_hit"] == "1" for r in core.values()) == 3
    candidates = {
        k for k, r in core.items() if "1" in (r["content_hit"], r["title_abstract_hit"])
    }
    assert candidates == set(decisions) and len(candidates) == 44
    classes = Counter((r["abstract"], r["deep"]) for r in decisions.values())
    assert classes == {
        ("-", "-"): 32,
        ("-", "C"): 5,
        ("-", "E"): 5,
        ("E", "E"): 1,
        ("-", "Q"): 1,
    }
    assert sum(r["prior59"] == "1" for r in core.values()) == 30
    assert not any(
        core[k]["prior59"] == "0" and v["deep"] in {"C", "E"}
        for k, v in decisions.items()
    )
    prev = BASE.parents[1] / "2026-12-13-emc-audit/screen/studies.csv"
    if prev.is_file():
        with prev.open() as f:
            old = {r["pmid"] for r in csv.DictReader(f)}
        assert len(old) == 59
        assert all((r["pmid"] in old) == (r["prior59"] == "1") for r in rows.values())
    assert sum(r["clinical"] == "1" for r in rows.values()) == 317
    assert sum(r["words"] == "1" for r in rows.values()) == 110
    assert sum(r["clinical"] == "1" or r["words"] == "1" for r in rows.values()) == 325
    print(
        "659 primary papers, 44 candidates, 1 to 6 clear trial groups. All 6 were in the earlier screen."
    )
    print("325 supplementary records, 39 shared with primary, one incomplete body")
    if path:
        verify(path, rows, q)


if __name__ == "__main__":
    main()
