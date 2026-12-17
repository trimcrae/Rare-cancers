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
    import re

    title13 = json.load((raw / "rs13").open())["message"]
    pool = {
        "DOI:10.21203/rs.3.rs-4072434/v1": (
            "rs13",
            "eng",
            " ".join(re.sub("<[^>]+>", " ", title13["abstract"]).split()),
        ),
        "CorpusId:224425764": ("title", "eng", ""),
        "CorpusID:91182216": ("title", "eng", ""),
    }
    for k in ("registered", "expansion"):
        trial = json.load((raw / k).open())["protocolSection"]
        pool["CTG:" + trial["identificationModule"]["nctId"] + ":results"] = (
            k,
            "eng",
            trial["descriptionModule"]["briefSummary"],
        )
    for k in files:
        if k.startswith(("x", "d")) and k[1:].isdigit() and files[k].get("sha256"):
            j = json.loads((raw / k).read_text())
            abstract = " ".join(
                v
                for i, v in sorted(
                    (i, v)
                    for v, li in (j.get("abstract_inverted_index") or {}).items()
                    for i in li
                )
            )
            rid = "DOI:" + j["doi"].split("doi.org/")[1].lower()
            pool[rid] = (
                k,
                {
                    "en": "eng",
                    "de": "ger",
                    "fr": "fre",
                    "tr": "tur",
                    "es": "spa",
                    "pt": "por",
                }[j["language"]],
                abstract,
            )
    for k in files:
        if k in ("extra", "more") or k.startswith("pm") and k.endswith(".xml"):
            for e in E.parse(raw / k).getroot():
                ref = "PMID:" + e.findtext("./MedlineCitation/PMID")
                pool[ref] = (
                    k,
                    e.findtext(".//Language", "und"),
                    clean(e.find(".//Abstract")),
                )
    for k in ["WHO:2020:303-305", "OpenAlex:W7241720617", "CorpusID:228731407"]:
        pool[k] = ("title", "eng", "")
    return pool


def screen():
    from collections import Counter

    dec = read("decisions.csv")
    roster = read("roster.csv")
    votes = read("votes.csv")
    assert (
        len(dec) == len(roster) == len({r["record"] for r in roster}) == 299
        and len(votes) == 598
    )
    assert Counter(r["abstract"] for r in roster) == {"yes": 267, "no": 32}
    assert Counter(r["language"] for r in roster) == {
        "eng": 286,
        "fre": 2,
        "ger": 4,
        "por": 2,
        "ita": 2,
        "rus": 1,
        "hun": 1,
        "und": 1,
    }
    assert Counter(r["code_pair"] for r in dec) == {
        "UU": 173,
        "DD": 117,
        "UD": 3,
        "DU": 1,
        "LL": 2,
        "SS": 1,
        "PP": 1,
        "HH": 1,
    }
    assert Counter(r["material_pair"] for r in dec) == {
        "NN": 172,
        "??": 107,
        "?N": 12,
        "N?": 4,
        "Y?": 1,
        "YY": 3,
    }
    assert sum(bool(r["body"]) for r in dec) == 171
    assert (
        sum(
            r["code_pair"][0] != r["code_pair"][1]
            or r["material_pair"][0] != r["material_pair"][1]
            for r in dec
        )
        == 19
    )
    previous = read("prior_splits.csv")
    with (
        here.parents[1] / "2026-12-17-emc-completion/screen/decisions.csv"
    ).open() as fp:
        assert [x["record"] for x in previous] == [
            x["record"]
            for x in csv.DictReader(fp)
            if len(set(x["code_pair"])) + len(set(x["material_pair"])) > 2
        ]
    assert len(previous) == 32
    for i, (d, r) in enumerate(zip(dec, roster, strict=True)):
        a, b = votes[2 * i : 2 * i + 2]
        assert d["record"] == r["record"] and a["rank"] == b["rank"] == d["rank"] == r[
            "rank"
        ] == str(i + 1)
        expected = (
            ["jseries ankle", "italian chugh", "lungmass joint"][i % 3]
            if i < 233
            else "joint chugh"
        )
        assert [a["reader"], b["reader"]] == expected.split()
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
        for prev in previous:
            if prev["body"]:
                text = norm(et.parse(str(raw / prev["body"])).find(".//body")).lower()
                assert ("chondrosarc" in text) == (prev["rank"] in {"272", "276"})
                if prev["rank"] == "272":
                    assert (
                        "histologic diagnosis of osteosarcoma, chondrosarcoma" in text
                    )
                if prev["rank"] == "276":
                    assert "dedifferentiated chondrosarcoma" in text
        assert json.load((raw / "d13").open())["doi"].endswith("10.21037/tcr-2025-605")
        assert (
            json.load((raw / "rs13").open())["message"]["title"][0]
            == roster[12]["title"]
        )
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

    print("Verified 299 paired AI screens")


screen()
