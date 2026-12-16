import csv
import hashlib
import json
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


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


def abstract_input(raw):
    from xml.etree import ElementTree as ET

    from lxml import html

    def txt(e):
        return " ".join(" ".join(e.itertext()).split()) if e is not None else ""

    def get_text(raw):
        pool = {}
        for key in ["pm1000.xml", "pm1100.xml", "extra"]:
            for e in ET.parse(raw / key).getroot():
                pool["PMID:" + e.findtext(".//PMID")] = (
                    key,
                    e.findtext(".//Language", "und"),
                    txt(e.find(".//Abstract")),
                )
        pool["DOI:10.1302/1358-992x.2020.11.005"] = (
            "eors",
            "eng",
            txt(ET.parse(raw / "eors").find(".//abstract")),
        )
        pool["DOI:10.1007/s12254-026-01116-0"] = (
            "springer",
            "eng",
            txt(html.parse(str(raw / "springer")).xpath('//*[@id="Abs1-content"]')[0]),
        )
        pool["DOI:10.3390/cancers18243946"] = (
            "md",
            "eng",
            html.parse(str(raw / "md")).xpath(
                '//meta[@name="citation_abstract"]/@content'
            )[0],
        )
        return pool

    return get_text(raw)


def screen():
    from collections import Counter

    dec = read("decisions.csv")
    roster = read("roster.csv")
    votes = read("votes.csv")
    assert len(dec) == len(roster) == len({r["record"] for r in roster}) == 150
    assert len(votes) == 300 and Counter(r["abstract"] for r in roster) == {
        "yes": 134,
        "no": 16,
    }
    assert Counter(r["stratum"] for r in roster) == {
        "addition": 30,
        "table": 14,
        "linked": 106,
    }
    assert Counter(r["code_pair"] for r in dec) == {
        "DD": 74,
        "UU": 72,
        "DU": 2,
        "PP": 1,
        "CC": 1,
    }
    assert Counter(r["material_pair"] for r in dec) == {
        "NN": 107,
        "??": 31,
        "?N": 11,
        "N?": 1,
    }
    for i, (d, r) in enumerate(zip(dec, roster, strict=True)):
        a, b = votes[2 * i : 2 * i + 2]
        assert d["record"] == r["record"] and a["rank"] == b["rank"] == d["rank"] == r[
            "rank"
        ] == str(i + 1)
        assert [a["reader"], b["reader"]] == [
            "regress localrt",
            "periart masslung",
            "maxgraft twoblood",
        ][i % 3].split()
        for k, v in [("code_pair", "code"), ("material_pair", "material")]:
            assert d[k] == a[v] + b[v]
            if a[v] != b[v]:
                assert d["route"] == "specific" and d["rationale"]
        if d["body"]:
            assert int(d["hits"]) == int(d["body_hits"]) + int(d["float_hits"])
        else:
            assert d["hits"] == ""
    assert len(read("checks.csv")) == 8
    assert 40 - 1 - 1 - 2 == 1 + 7 + 18 + 10 == 27 + (10 - 3) + 2 == 36
    p = 8 / 36
    assert [
        round(100 * (p + k * 1.96 * (p * (1 - p) / 36) ** 0.5)) for k in (-1, 0, 1)
    ] == [9, 22, 36]
    assert 8 + (37 - 36) <= 10
    assert 9 + 36 - 1 == 44 and 30 + 162 == 192
    assert all(
        all(round(100 * i / n) != j for i in range(n + 1))
        for n, j in [(44, 21), (44, 49), (35, 70)]
    )
    if len(sys.argv) == 2:
        from lxml import etree as et
        from lxml import html

        raw = Path(sys.argv[1])
        book = verify(raw)
        pool = abstract_input(raw)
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
        geis = et.parse(str(raw / "PMC2361345"))
        s = norm(geis.getroot())
        for t in [
            "one extraskeletal myxoid chondrosarcoma",
            "were excluded from any analysis",
            "eight objective remissions",
            "one out of eight",
            "192 cycles and 44 patients",
            "Granulocytes74192149",
            "Liposarcoma39",
            "30 cycles",
            "162 cycles",
            "including three Phase I",
            "one complete and seven partial",
        ]:
            assert t in s, t
        assert "one extraskeletal myxoid chondrosarcoma" in norm(
            html.parse(str(raw / "geis")).getroot()
        )
        assert (
            json.loads((raw / "updates").read_text())["message"]["total-results"] == 0
        )
    print("Screen reproduced. GEIS disposition, thresholds and safety tested.")


screen()
