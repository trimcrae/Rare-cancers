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


phase_title = "Phase I/II trial of Doxorubicin and dose escalation prolonged infusion Gemcitabine as first line treatment in advanced soft tissue sarcomas. A study of the Spanish Group for Research in Sarcomas (GEIS)."


def pooltext(raw, files):
    pool = {
        "ASCO:2003:3317": ("geis", "eng", ""),
        "CorpusID:186202865": ("title", "eng", ""),
        "CorpusID:202690673": ("s3", "eng", ""),
    }
    for k in files:
        if (
            k.startswith("d") and k[1:].isdigit() and files[k].get("sha256")
        ) or k == "s4":
            j = json.loads((raw / k).read_text())
            if k == "s4":
                j = j["results"][0]
            abstract = " ".join(
                v
                for i, v in sorted(
                    (i, v)
                    for v, li in (j.get("abstract_inverted_index") or {}).items()
                    for i in li
                )
            )
            rid = (
                "CorpusID:33929328"
                if k == "s4"
                else "W7236986260"
                if k == "d20"
                else "DOI:" + j["doi"].split("doi.org/")[1].lower()
            )
            pool[rid] = (
                k,
                {"en": "eng", "de": "ger", "tr": "tur", "es": "spa"}[j["language"]],
                abstract,
            )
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
    return pool


def screen():
    from collections import Counter

    dec = read("decisions.csv")
    roster = read("roster.csv")
    votes = read("votes.csv")
    assert (
        len(dec) == len(roster) == len({r["record"] for r in roster}) == 300
        and len(votes) == 600
    )
    assert Counter(r["abstract"] for r in roster) == {"yes": 286, "no": 14}
    assert Counter(r["language"] for r in roster) == {
        "eng": 294,
        "ger": 4,
        "tur": 1,
        "spa": 1,
    }
    assert Counter(r["code_pair"] for r in dec) == {
        "UU": 200,
        "DD": 96,
        "DU": 2,
        "SH": 1,
        "UD": 1,
    }
    assert Counter(r["material_pair"] for r in dec) == {
        "NN": 222,
        "??": 66,
        "?N": 10,
        "N?": 2,
    }
    assert sum(bool(r["body"]) for r in dec) == 132
    for i, (d, r) in enumerate(zip(dec, roster, strict=True)):
        a, b = votes[2 * i : 2 * i + 2]
        assert d["record"] == r["record"] and a["rank"] == b["rank"] == d["rank"] == r[
            "rank"
        ] == str(i + 1)
        assert [a["reader"], b["reader"]] == [
            "ifos meeting",
            "leg ews",
            "wang pulmonary",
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
        import subprocess

        source = " ".join(
            subprocess.check_output(
                ["pdftotext", "-layout", str(raw / "geis"), "-"], text=True
            ).split()
        )
        assert (
            phase_title in source
            and "22(825):3317" in source
            and roster[0]["title"] == phase_title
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

    print("Verified 300 paired AI screens")


screen()
