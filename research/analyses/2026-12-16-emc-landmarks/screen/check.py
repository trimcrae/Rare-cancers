import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def pmdata(f):
    for a in E.parse(f).findall("PubmedArticle"):
        z = {
            r.get("IdType"): norm(r)
            for r in a.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert z["pubmed"] == a.findtext("./MedlineCitation/PMID")
        yield {
            "pmid": z["pubmed"],
            "pmcid": z.get("pmc", ""),
            "doi": z.get("doi", "").lower(),
            "title": norm(a.find(".//ArticleTitle")),
            "year": norm(a.find(".//PubDate/Year"))
            or norm(a.find(".//PubDate/MedlineDate"))[:4],
        }


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


strong = re.compile(
    r"(?i)extra[\s-]?skeletal.{0,60}?(?:chondro|myxoid|\bCS\b)|\b(?:H?EMC[-‐–]?SS|EMCS?|EM-CHS|NR4A3|CHN[12]?|TAF15[/:\-]+TEC)\b|myxoid.{0,8}?chondro|chondrosarcoma.{0,10}?myxoid|\b9231\b"
)


def counts(doc):
    body = doc.find(".//body")
    floats = doc.xpath("//table-wrap[not(ancestor::body)]|//fig[not(ancestor::body)]")
    return len(strong.findall(norm(body))), sum(
        len(strong.findall(norm(x))) for x in floats
    )


def clean(e):
    return " ".join(" ".join(e.itertext()).split()) if e is not None else ""


def pooltext(raw, files):
    pool = {"CorpusId:215777347": ("title", "eng", "")}
    for k in files:
        if k.startswith("d") and k[1:].isdigit():
            j = json.loads((raw / k).read_text())
            abstract = " ".join(
                v
                for i, v in sorted(
                    (i, v)
                    for v, li in (j.get("abstract_inverted_index") or {}).items()
                    for i in li
                )
            )
            pool["DOI:" + j["doi"].split("doi.org/")[1].lower()] = (k, "eng", abstract)
    for k in files:
        if k in ("extra", "mapped") or k.startswith("pm") and k.endswith(".xml"):
            for e in E.parse(raw / k).getroot():
                ref = (
                    "PMID:" + e.findtext("./MedlineCitation/PMID")
                    if k != "mapped"
                    else "DOI:"
                    + e.findtext(
                        "./PubmedData/ArticleIdList/ArticleId[@IdType='doi']"
                    ).lower()
                )
                pool[ref] = (
                    k,
                    e.findtext(".//Language", "und"),
                    clean(e.find(".//Abstract")),
                )
    j = json.loads((raw / "v1").read_text())["message"]
    import re

    pool["DOI:" + j["DOI"]] = (
        "v1",
        "eng",
        " ".join(re.sub(r"<[^>]*>", " ", j["abstract"]).split()),
    )
    return pool


def screen():
    from collections import Counter

    dec = read("decisions.csv")
    roster = read("roster.csv")
    votes = read("votes.csv")
    assert len(dec) == len(roster) == len({r["record"] for r in roster}) == 240
    assert len(votes) == 480 and Counter(r["abstract"] for r in roster) == {
        "yes": 211,
        "no": 29,
    }
    assert Counter(r["stratum"] for r in roster) == {"addition": 78, "linked": 162}
    assert Counter(r["code_pair"] for r in dec) == {
        "UU": 129,
        "DD": 98,
        "DU": 7,
        "HH": 1,
        "LU": 1,
        "PP": 1,
        "LD": 1,
        "CC": 1,
        "UD": 1,
    }
    assert Counter(r["material_pair"] for r in dec) == {
        "NN": 161,
        "??": 46,
        "N?": 23,
        "?N": 10,
    }
    for i, (d, r) in enumerate(zip(dec, roster, strict=True)):
        a, b = votes[2 * i : 2 * i + 2]
        assert d["record"] == r["record"] and a["rank"] == b["rank"] == d["rank"] == r[
            "rank"
        ] == str(i + 1)
        assert [a["reader"], b["reader"]] == [
            "growth geisflow",
            "anemia arrays",
            "kit wounds",
        ][i % 3].split()
        for k, v in [("code_pair", "code"), ("material_pair", "material")]:
            assert d[k] == a[v] + b[v]
            if a[v] != b[v]:
                assert d["route"] == "specific" and d["rationale"]
        if d["body"]:
            assert int(d["hits"]) == int(d["body_hits"]) + int(d["float_hits"])
        else:
            assert d["hits"] == ""
    if len(sys.argv) == 2:
        from lxml import etree as et

        raw = Path(sys.argv[1])
        book = verify(raw)
        pool = pooltext(raw, book["items"])
        blocks = []
        for r, d in zip(roster, dec, strict=True):
            k, lang, t = pool[r["record"]]
            assert (k, lang, bool(t)) == (
                r["file"],
                r["language"],
                r["abstract"] == "yes",
            )
            blocks.append(f"{r['rank']}. {r['title']}\n{t}\n")
            if d["body"]:
                assert counts(et.parse(str(raw / d["body"]))) == (
                    int(d["body_hits"]),
                    int(d["float_hits"]),
                )
        assert (
            hashlib.sha256("".join(blocks).encode()).hexdigest()
            == book["reader_input_sha256"]
        )

    print("Verified 240 paired AI screens")


screen()
