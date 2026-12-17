import csv
import hashlib
import json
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


def build(p):
    return E.parse(p)


import re

rows = read("passages.csv")
assert len(rows) == len({r["pmid"] for r in rows}) == 34
assert (
    sum(bool(r["ref"]) for r in rows) == 31
    and sum(int(r["xrefs"]) > 0 for r in rows) == 30
)
assert [r["pmid"] for r in rows if r["context"].startswith("General")] == ["38294686"]
assert (max(0, 10 + 2 - 19), min(2, 10)) == (0, 2)
assert [round(100 * n / 19) for n in (2, 10, 3, 5)] == [11, 53, 16, 26]
if len(sys.argv) > 1:
    from lxml import etree as et

    raw = Path(sys.argv[1])
    verify(raw)
    assert set(
        json.loads((raw / "cites").read_text())["linksets"][0]["linksetdbs"][0]["links"]
    ) == {r["pmid"] for r in rows}
    a, b = [build(raw / s) for s in ("oa", "PMC9092704")]
    assert "from any cause" in norm(b.find("body"))
    assert len(a.findall(".//table-wrap")) == 10 and not a.findall(".//fig")
    assert not re.search(r"(?i)chondrosarcoma|\bEMC\b|nr4a3", norm(a.find("body")))
    assert json.loads((raw / "updates").read_text())["message"]["total-results"] == 0
    first, second = b.findall(".//table-wrap")[2:4]
    for n, (group, time, nt, nr, events) in enumerate(
        [
            ("All", 2.5, 252, 235, 19),
            ("Leiomyosarcoma", 2.8, 73, 71, 5),
            ("Liposarcoma", 3.2, 69, 64, 3),
            ("Synovial sarcoma", 3.7, 13, 13, 3),
        ],
        7,
    ):
        tab = a.findall(".//table-wrap")[n - 1]
        (r,) = [
            list(map(norm, x))
            for x in tab.iter("tr")
            if "Kawai et al. (2022)" in norm(x)
        ]
        assert "M-PFS" in norm(
            tab.find(".//thead")
        ) and "median progression-free survival" in norm(tab.find("table-wrap-foot"))
        tm, resp = [
            next(
                list(map(norm, x))
                for x in t.iter("tr")
                if len(x) and norm(x[0]) == group
            )
            for t in [first, second]
        ]
        assert float(tm[3].split()[0]) == float(r[6]) == time and int(tm[1]) == nt
        assert int(resp[1]) == nr and int(resp[2]) + int(resp[3]) == events
        assert int(r[4]) == (nr if n == 9 else nt)
        assert round(100 * events / nr, 0 if n == 10 else 1) == float(r[5].rstrip("%"))
    for t in rows:
        if not t["ref"]:
            continue
        root = et.parse(str(raw / t["pmcid"]))
        (ref,) = [x for x in root.iter("ref") if "1199292" in norm(x)]
        assert ref.get("id") == t["ref"]
        snippets = [
            norm(x.xpath("ancestor::p|ancestor::tr")[-1])
            for x in root.iter("xref")
            if t["ref"] in x.get("rid", "").split()
            and x.xpath("ancestor::p|ancestor::tr")
        ]
        assert len(snippets) == int(t["xrefs"])
        assert any("eribulin" in p.lower() for p in snippets) == (
            t["pmid"] == "38294686"
        )
    doc = norm(build(raw / "PMC13158947").find("body"))
    for s in [
        "extraskeletal myxoid chondrosarcoma (n=2, 11%)",
        "lung (n=10, 53%)",
        "16%",
        "26%",
    ]:
        assert s in doc
print("Verified the endpoint, accounting and linked-paragraph checks.")
