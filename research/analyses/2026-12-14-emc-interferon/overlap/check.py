"""Verify the arithmetic, or give a directory of captured article and index files."""

import csv
import hashlib
import json
import re
import sys
from itertools import combinations_with_replacement
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())


def bound(n, a, b):
    return range(max(0, a + b - n), min(a, b) + 1)


def arithmetic():
    # Only cap the number of common people, never infer identities.
    by_sex = min(6, 9) + min(4, 2)
    by_outcome = min(7, 3) + 3
    assert (by_sex, by_outcome) == (8, 6)
    assert 11 + 10 - by_sex == 13 and 11 + 10 - by_outcome == 15
    assert list(bound(10, 7, 9)) == [6, 7]
    assert list(bound(10, 7, 6)) == [3, 4, 5, 6]
    assert 7 + 10 - min(7, 10, by_outcome) == 11
    # With exact range and median and ten observations, force the extremes.
    totals = [
        sum(s)
        for s in combinations_with_replacement(range(2, 7), 10)
        if s[0] == 2 and s[-1] == 6 and median(s) == 4
    ]
    assert (min(totals), max(totals)) == (34, 46)
    assert 14 + 9 == 23 < min(totals)
    print(
        "Maximum overlap by sex 8, under ordered follow-up 6. Conditional cycles 34–46."
    )


def rebuild(raw):
    import pymupdf
    from lxml import html

    def norm(x):
        return " ".join("".join(x.itertext()).split())

    def obj(k):
        return json.loads((raw / k).read_text())

    for k, r in sources.items():
        if "sha256" in r:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k
    studies = {
        a.findtext("MedlineCitation/PMID"): a
        for k in ("met0", "met75", "met150", "extra")
        for a in ET.parse(raw / k).findall("PubmedArticle")
    }

    def cites(i):
        oc = set(
            re.findall(r"pmid:(\d+)", " ".join(r["citing"] for r in obj("oc" + i)))
        )
        ep = {
            r["id"]
            for r in obj("ep" + i)["citationList"]["citation"]
            if r["source"] == "MED"
        }
        return oc, ep

    s1, s2 = cites("1")
    p1, p2 = cites("2")
    names = set(obj("af2")["esearchresult"]["idlist"])
    assert set(studies) == s1 | s2 | p1 | p2 | names
    rows = []
    for pid, a in sorted(studies.items()):
        pmc = a.findtext('PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]')
        typ = ""
        hits = []
        if pmc:
            if pmc in sources and "sha256" in sources[pmc]:
                typ = "xml"
                d = ET.parse(raw / pmc)
                pars = [
                    norm(p)
                    for path in (".//body//p", ".//abstract//p", ".//table")
                    for p in d.findall(path)
                ]
            else:
                typ = "html"
                d = html.fromstring((raw / (pmc + "html")).read_bytes())
                pars = [norm(p) for p in d.xpath("//article//p|//article//table")]
            if not pars:
                assert pmc == "PMC1857890"
                typ = "unavailable"
            for word, pat in [
                ("Saleh", r"\bSaleh\b"),
                ("Patel", r"\bPatel\b"),
                ("IFN", r"interferon"),
                ("MDACC", r"Anderson Cancer Center"),
                ("months", r"(70|72)\s*months"),
            ]:
                if any(re.search(pat, p, re.IGNORECASE) for p in pars):
                    hits.append(word)
        rows.append(
            [
                pid,
                *[str(int(pid in s)) for s in (s1, s2, p1, p2, names)],
                str(
                    int(
                        a.find("./MedlineCitation/Article/Abstract/AbstractText")
                        is not None
                    )
                ),
                pmc or "",
                typ,
                " ".join(hits),
            ]
        )
    a, b = [studies[pid] for pid in ("1451062", "7900708")]
    assert all("Anderson Cancer Center" in i.findtext(".//Affiliation") for i in (a, b))
    assert not {x.text for x in a.findall(".//Author/LastName")} & {
        x.text for x in b.findall(".//Author/LastName")
    }
    assert "Lung metastases developed in all patients but one" in a.findtext(
        ".//AbstractText"
    )
    assert "only patient without known metastases" in a.findtext(".//AbstractText")
    assert "One patient is currently on beta-interferon" in b.findtext(
        ".//AbstractText"
    )
    pub = html.fromstring((raw / "saved").read_bytes())
    abstract = max((norm(p) for p in pub.xpath("//p")), key=len)
    assert abstract.replace("β-", "beta-").replace("–", "-") == b.findtext(
        ".//AbstractText"
    )
    assert "all 10 patients in his study developed lung metastases" in norm(
        ET.parse(raw / "PMC4492482").find("body")
    )
    assert (
        ET.parse(raw / "PMC4492482").findtext(
            './/ref[@id="b9-amjcaserep-16-406"]//pub-id[@pub-id-type="pmid"]'
        )
        == "1451062"
    )
    for k, anchors in {
        "pmc1": [
            (3, "new pulmonary nodule"),
            (5, "all 10 patients"),
            (9, "Saleh G, Evans HL"),
        ],
        "wang": [
            (2, "from 1991 to 2007"),
            (3, "4 58/M Right gluteal Lung metastases Wedge resection Positive 90"),
            (3, "14 36/M Left thigh Lung metastases Wedge resection Positive 80"),
        ],
    }.items():
        with pymupdf.open(stream=(raw / k).read_bytes(), filetype="pdf") as doc:
            for page, phrase in anchors:
                assert phrase in " ".join(doc[page - 1].get_text().split()), phrase
    tab = ET.parse(raw / "PMC2779719").find('.//table-wrap[@id="T5"]')
    assert [[norm(v) for v in tr.findall("td")][1:] for tr in tab.findall(".//tr")][
        3:5
    ] == [["0", "0", "0", "7"], ["0", "0", "14", "9"]]
    assert "23/10" in norm(tab)
    assert "23/10" in norm(
        html.fromstring((raw / "PMC3029822html").read_bytes()).xpath(
            "//article//table"
        )[0]
    )
    return rows


def main():
    arithmetic()
    fields = [
        "pmid",
        "saleh_oc",
        "saleh_europe",
        "patel_oc",
        "patel_europe",
        "team",
        "abstract",
        "pmcid",
        "format",
        "text_flags",
    ]
    path = here / "screen.csv"
    if len(sys.argv) > 1:
        rows = rebuild(Path(sys.argv[1]))
        if "--build" in sys.argv:
            with path.open("w", newline="") as f:
                csv.writer(f, lineterminator="\n").writerows([fields, *rows])
    with path.open() as f:
        headers, *saved = csv.reader(f)
    assert headers == fields
    if len(sys.argv) > 1:
        assert rows == saved
    assert len(saved) == len({r[0] for r in saved}) == 168
    assert [sum(r[i] == "1" for r in saved) for i in range(1, 7)] == [
        91,
        75,
        59,
        53,
        34,
        153,
    ]
    assert [sum(r[8] == t for r in saved) for t in ("xml", "html")] == [42, 10]
    saleh, patel = [{r[0] for r in saved if "1" in r[i : i + 2]} for i in (1, 3)]
    assert (len(saleh), len(patel), len(saleh & patel)) == (99, 64, 27)
    print("168 records, 52 PMC texts, 27 shared citation candidates.")


if __name__ == "__main__":
    main()
