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
    import subprocess

    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "a54"), "-"], text=True
    )
    abstract = " ".join(
        pdf.split("Abstract:")[1].split("Keywords:")[0].replace("-\n", "").split()
    )
    assert len(abstract) < 2000
    pool = {
        "IAP:1998:Meis-Kindblom-cellular": ("title", "eng", ""),
        "CorpusID:28809501": ("title", "eng", ""),
        "CorpusID:88368124": ("title", "fre", ""),
        "IJCEM0017713": ("a54", "eng", abstract),
    }
    for k in files:
        if (
            k.startswith("d") and k[1:].isdigit() and files[k].get("sha256")
        ) or k == "a132":
            j = json.loads((raw / k).read_text())
            abstract = " ".join(
                v
                for i, v in sorted(
                    (i, v)
                    for v, li in (j.get("abstract_inverted_index") or {}).items()
                    for i in li
                )
            )
            rid = (
                "W2411416792"
                if k == "a132"
                else "DOI:" + j["doi"].split("doi.org/")[1].lower()
            )
            pool[rid] = (
                k,
                {"en": "eng", "de": "ger", "fr": "fre", "tr": "tur", "es": "spa"}[
                    j["language"]
                ],
                abstract,
            )
    for k in files:
        if k == "extra" or k.startswith("pm") and k.endswith(".xml"):
            for e in E.parse(raw / k).getroot():
                ref = "PMID:" + e.findtext("./MedlineCitation/PMID")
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
        len(dec) == len(roster) == len({r["record"] for r in roster}) == 305
        and len(votes) == 610
    )
    assert Counter(r["abstract"] for r in roster) == {"yes": 260, "no": 45}
    assert Counter(r["language"] for r in roster) == {"eng": 300, "fre": 4, "ger": 1}
    assert Counter(r["code_pair"] for r in dec) == {
        "UU": 200,
        "DD": 92,
        "UD": 5,
        "DU": 4,
        "UL": 1,
        "SS": 1,
        "CC": 1,
        "LS": 1,
    }
    assert Counter(r["material_pair"] for r in dec) == {
        "NN": 200,
        "??": 77,
        "N?": 15,
        "?N": 11,
        "Y?": 1,
        "YY": 1,
    }
    assert sum(bool(r["body"]) for r in dec) == 133
    assert (
        sum(
            r["code_pair"][0] != r["code_pair"][1]
            or r["material_pair"][0] != r["material_pair"][1]
            for r in dec
        )
        == 32
    )
    for i, (d, r) in enumerate(zip(dec, roster, strict=True)):
        a, b = votes[2 * i : 2 * i + 2]
        assert d["record"] == r["record"] and a["rank"] == b["rank"] == d["rank"] == r[
            "rank"
        ] == str(i + 1)
        expected = (
            ["anthra trab2", "images scans", "operative lungcase"][i % 3]
            if i < 300
            else "images scans"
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
        import pymupdf

        conf = pymupdf.open(raw / "syedconf")
        for row, page, needle in zip(
            roster[300:],
            [129, 162, 163, 199, 274],
            ["Paper 037", "2325710", "2338727", "2329516", "2339451"],
            strict=True,
        ):
            assert (
                needle in " ".join(conf[page - 1].get_text().split())
                and row["file"] == "syedconf"
            )
        pool = pooltext(raw, book["items"])
        blocks = []
        for r, d in zip(roster[:300], dec[:300], strict=True):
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

    print("Verified 305 paired AI screens")


screen()
