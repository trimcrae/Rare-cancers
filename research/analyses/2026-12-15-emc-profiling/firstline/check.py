"""Check marginal constraints, publication versions and search receipts."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from itertools import product
from pathlib import Path
from zipfile import ZipFile

from lxml import etree, html

BASE = Path(__file__).resolve().parent
CR = ("title", "esmo", "italian", "med", "asco2", "tumori2")


def text(x):
    return " ".join(" ".join(x.itertext()).split())


def extract(table):
    out = []
    for tr in table.xpath(".//tr")[1:]:
        row = [text(c) for c in tr]
        assert row[3:5] == ["EMC", "yes"]
        out.append([row[0], row[7], row[8], row[9]])
    return out


def bounds(rows):
    # One later line, one single agent. They can coincide.
    ids = {r[0] for r in rows}
    assert len(ids) == len(rows) == 11
    lung = {i for i, s, _, _ in rows if "lung" in s}
    alone = {i for i, s, _, _ in rows if s == "lung"}
    pr = {i for i, _, r, _ in rows if r == "PR"}
    sd = {i for i, _, r, _ in rows if r == "SD"}
    nv = {i for i, _, r, _ in rows if r == "NV"}
    assessed = ids - nv
    surgery = {i for i, _, _, m in rows if m.endswith("*")}
    assert (
        surgery == {"1", "7", "10"}
        and surgery & sd == {"10"}
        and len(surgery & pr) == 2
    )
    assert Counter(r[2] for r in rows) == Counter(PR=4, PD=3, SD=3, NV=1)
    assert len(lung) == 10 and len(alone) == 4 and len(lung & pr) == 3
    assert not pr & alone and nv == {"4"}

    def tab(g):
        return f"{len(g & pr)}/{len(g & assessed)}"

    groups = {"all": ids, "lung": lung, "lung_only": alone, "lung_plus": lung - alone}
    counts = {key: [set(), set(), set()] for key in groups}
    for later, single in product(ids, repeat=2):
        for key, selected in groups.items():
            counts[key][0].add(tab(selected))
            counts[key][1].add(tab(selected - {later}))
            counts[key][2].add(tab(selected - {later, single}))
    # Stronger assumption that both "response" sentences include one minor response in SD.
    # Additional assumptions are entirely separate from the table-only bounds above.
    minor = sd & surgery
    broad = pr | minor
    assert len(broad) == 5
    both = [
        combo
        for later, single in product(ids, broad)
        for combo in [tab(lung - {later, single})]
    ]
    assert set(both) == counts["lung"][2]
    assert counts["all"][2] == {"2/8", "3/8", "3/9", "4/8", "4/9", "4/10"}
    assert counts["lung"][2] == {"1/7", "2/7", "2/8", "3/7", "3/8", "3/9"}
    assert counts["lung_only"][2] == {"0/2", "0/3", "0/4"}
    assert (
        min(len(pr - {later, single}) for later, single in product(ids, repeat=2)) == 2
    )
    assert (
        min(
            len((pr & lung) - {later, single})
            for later, single in product(ids, repeat=2)
        )
        == 1
    )
    assert {
        tab(ids - {later, single}) for later, single in product(ids, broad)
    } == counts["all"][2] - {"4/10"}
    assert {tab(ids - {later, single}) for later, single in product(ids, pr)} == {
        "2/8",
        "3/8",
        "3/9",
    }

    assert counts["all"][1] == {"3/9", "4/9", "4/10"}
    assert counts["lung"][1] == {"2/8", "3/8", "3/9"}
    assert counts["lung_only"][1] == {"0/3", "0/4"}
    return [
        [key, *[" ".join(sorted(vals)) for vals in parts]]
        for key, parts in counts.items()
    ]


def pub(folder, key):
    result = {}
    for x in etree.parse(str(folder / key)).xpath("//PubmedArticle"):
        pmid = x.findtext("MedlineCitation/PMID")
        result[pmid] = {
            "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            "title": text(x.find(".//ArticleTitle")),
            "abstract": x.find(".//Abstract") is not None,
        }
    return result


def screen(folder):
    data = {}
    for k in CR:
        items = json.loads((folder / k).read_bytes())["message"]["items"]
        for item in items:
            name = item.get("title", [""])[0]
            if not re.search(
                "extra.?skeletal myxoid|condrosarcoma mixoide", name, re.IGNORECASE
            ):
                continue
            if not any(
                re.search(
                    "Stacchiotti|Dagrada|Sanfilippo|Casali",
                    a.get("family", ""),
                    re.IGNORECASE,
                )
                for a in item.get("author", [])
            ):
                continue
            data.setdefault(
                item["DOI"], {"title": name, "abstract": bool(item.get("abstract"))}
            )
    return data


def check_raw(folder, receipts, rows):
    def read(key):
        return json.loads((folder / key).read_bytes())

    for k, meta in receipts["retrieval"].items():
        if "sha256" in meta:
            assert (
                hashlib.sha256((folder / k).read_bytes()).hexdigest() == meta["sha256"]
            ), k
    x = etree.parse(str(folder / "full"))
    assert extract(x.xpath("//table-wrap")[1]) == rows
    assert extract(html.parse(str(folder / "table2")).xpath("//table")[0]) == rows
    for body in (
        text(x.find("body")),
        text(html.parse(str(folder / "publisher")).getroot()),
    ):
        for phrase in (
            "front-line/further line: 10/1",
            "as single agent in 1 case, in combination with ifosfamide in 10",
            "with a minor response in one of them",
            "4 patients treated with epirubicin plus ifosfamide and in one patient treated with doxorubicin as a single agent",
            "shows a response to doxorubicin as single agent",
            "6 cycles of treatment with epirubicin and ifosfamide",
            "3 patients of our series were completely resected after having a response",
            "24/12/24 months from surgery",
        ):
            assert phrase in body, phrase
    assert "Response to chemotherapy with epirubicin and ifosfamide" in text(
        html.parse(str(folder / "fig1")).getroot()
    )
    pdfs = [
        subprocess.check_output(["pdftotext", "-layout", folder / k, "-"])
        for k in ["paper", "milanopdf"]
    ]
    assert pdfs[0] == pdfs[1]
    assert b"sponse to doxorubicin as single agent" in pdfs[0].split(b"\x0c")[3]
    assert (
        b"Response to chemotherapy with epirubicin and ifosfamide"
        in pdfs[0].split(b"\x0c")[4]
    )
    assert (
        "4 partial responses (40%) to first-line anthracycline-based chemotherapy"
        in text(etree.parse(str(folder / "review")).find("body"))
    )
    assert (
        "four partial responses and a median progression-free survival of 8 months"
        in text(etree.parse(str(folder / "review2")).find("body"))
    )
    assert pub(folder, "italypuba") == receipts["pubmed"]
    assert set(receipts["pubmed"]) == {
        r["id"] for r in read("euro")["resultList"]["result"]
    }
    assert pub(folder, "citing") == receipts["citing"]
    assert screen(folder) == receipts["crossref"]
    for name in ("updates", "primarycorr2"):
        assert read(name)["message"]["total-results"] == 0
    assert (
        not read("figshare")
        and read("datacite")["meta"]["total"] == read("biostudies")["totalHits"] == 0
    )
    with ZipFile(folder / "human") as z:
        assert (
            len(etree.fromstring(z.read("xl/workbook.xml")).findall(".//{*}sheet")) == 8
        )
        strings = text(etree.fromstring(z.read("xl/sharedStrings.xml")))
    with ZipFile(folder / "doc") as z:
        strings += " " + text(etree.fromstring(z.read("word/document.xml")))
    assert not re.search(
        "anthracyclin|doxorubicin|epirubicin|ifosfamide|chemotherap|line of treatment|RECIST|lung metastas",
        strings,
        re.IGNORECASE,
    )
    print(
        "Hashes, both public PDFs, HTML, XML, supplemental text and search checks passed."
    )


if __name__ == "__main__":
    receipts = json.loads((BASE / "sources.json").read_text())
    assert (
        len(receipts["pubmed"]),
        len(receipts["citing"]),
        len(receipts["crossref"]),
    ) == (13, 19, 18)
    rows = list(csv.reader((BASE / "sites.csv").open()))[1:]
    result = bounds(rows)
    assert result == list(csv.reader((BASE / "bounds.csv").open()))[1:]
    print(
        "Checked 121 assignments. Possible first-line patient responses with lung involvement:",
        result[1][2],
    )
    if len(sys.argv) > 1:
        check_raw(Path(sys.argv[1]), receipts, rows)
