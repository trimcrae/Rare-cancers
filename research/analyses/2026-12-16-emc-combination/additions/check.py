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


def validate():
    from collections import defaultdict

    extra = read("records.csv")
    tr = read("discovery.csv")
    assert len(extra) == len({r["record"] for r in extra}) == 78
    assert len(tr) == 157 and len({r["record"] for r in tr}) == 156
    assert {r["record"] for r in extra} <= {r["record"] for r in tr}
    assert all(r["title"] and int(r["year"]) <= 2026 for r in extra)
    assert all(r["identifier"] == r["record"] for r in tr)
    assert {"DOI:10.12688/f1000research.24808.1", "PMID:33796273"} <= {
        r["record"] for r in tr
    }
    if len(sys.argv) == 2:
        raw = Path(sys.argv[1])
        verify(raw)
        groups = defaultdict(list)
        for r in tr:
            groups[r["file"]].append(r)
        for name, rows in groups.items():
            section, key = name.split("/")
            path = raw.parents[1] / section / "raw" / key
            if key.startswith("pm") or key == "meta0":
                meta = list(pmdata(path))
                for a, r in zip(meta, rows, strict=True):
                    assert all(r[k] == a[k] for k in ["title", "year", "doi"])
                    assert "PMID:" + a["pmid"] == r["record"]
                    if key == "pm3":
                        for article in E.parse(path).findall("PubmedArticle"):
                            if article.findtext(".//PMID") in {"42505381", "42947038"}:
                                assert norm(article.find(".//ArticleDate")) in [
                                    "20260715",
                                    "20261027",
                                ]
            else:
                j = json.loads(path.read_text())
                (r,) = rows
                if key == "lip3":
                    assert (
                        j["title"] == r["title"]
                        and str(j["year"]) == r["year"]
                        and j["externalIds"]["CorpusId"] == 215777347
                    )
                elif key == "openalex":
                    assert j["id"].endswith(r["record"]) and j["title"] == r["title"]
                else:
                    j = j["message"]
                    assert (
                        j["DOI"].lower() == r["doi"]
                        and j["title"][0] == r["title"]
                        and str(j["issued"]["date-parts"][0][0]) == r["year"]
                    )
    print("Candidate identities, distinct versions and discovery returns verified.")


validate()
