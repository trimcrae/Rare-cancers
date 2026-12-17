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


from collections import Counter


def build(p):
    return E.parse(p)


import subprocess
from datetime import datetime
from urllib.parse import unquote

rows = read("discovery.csv")
adds = read("records.csv")
assert Counter(r["action"] for r in rows) == {"new": 294, "linked": 152, "alias": 5}
assert len(adds) == len({r["record"] for r in adds}) == 299
assert [r["record"] for r in rows if r["action"] != "linked"] == [
    r["record"] for r in adds
]
assert {r["record"] for r in adds} == set(
    json.loads((here / "sources.json").read_text())["identifiers"]
)
assert sum(r["year"] == "2026" for r in rows if r["action"] == "new") == 56
assert [r["record"] for r in adds if not r["year"]] == ["CiNii:1040282256770672384"]
texts = {}
for row in rows:
    name, key = row["file"].split("/")
    receipt = json.loads((here.parent / name / "sources.json").read_text())["items"][
        key
    ]
    assert receipt["sha256"] and receipt["url"].startswith("http")
    if len(sys.argv) == 1:
        continue
    base = Path(sys.argv[1]).parent.parent
    f = base / name / "raw" / key
    if f not in texts:
        b = f.read_bytes()
        assert hashlib.sha256(b).hexdigest() == receipt["sha256"]
        s = (
            subprocess.check_output(["pdftotext", str(f), "-"]).decode()
            if b.startswith(b"%PDF")
            else b.decode(errors="replace")
        )
        texts[f] = unquote(s).lower().replace(chr(92) + "/", "/")
    s = texts[f]
    needle = row["identifier"].split(":")[-1].lower()

    if key == "polpdf":
        assert needle in receipt["url"] and row["title"].lower() in s
    else:
        assert needle in s or row["doi"] and row["doi"].lower() in s, (
            row["file"],
            needle,
        )
if len(sys.argv) > 1:
    arts = {
        x.findtext(".//PMID"): x
        for v in [*list((base / "screen/raw").glob("abs*")), base / "review/raw/errpm"]
        for x in E.parse(v).iter("PubmedArticle")
    }
    for r in rows:
        if r["year"] != "2026" or r["action"] != "new":
            continue
        a = r["identifier"].split(":")[-1]
        if a in arts:
            item = arts[a]
            d = norm(item.find(".//ArticleDate"))
            if not d:
                u = item.find(".//PubDate")
                d = (
                    u.findtext("Year")
                    + datetime.strptime(u.findtext("Month"), "%b").strftime("%m")
                    + u.findtext("Day", "31").zfill(2)
                )
                if a == "43150761":
                    dt = item.find('.//PubMedPubDate[@PubStatus="pmc-release"]')
                    d = "".join(
                        dt.findtext(k).zfill(2) for k in ("Year", "Month", "Day")
                    )
        else:
            n, k = r["file"].split("/")
            t = json.loads((base / n / "raw" / k).read_bytes())
            m = t.get("message", t)
            y = next(
                x
                for x in m.get("items", m.get("results", [m]))
                if (x.get("DOI") or x.get("doi") or "")
                .lower()
                .removeprefix("https://doi.org/")
                == r["doi"]
                and r["doi"]
                or x.get("id", "").endswith(a)
            )
            d = (
                y["publication_date"].replace("-", "")
                if "publication_date" in y
                else "".join(str(i).zfill(2) for i in y["published"]["date-parts"][0])
            )
        assert len(d) == 8 and d <= "20261215", (a, d)
print("451 discovery links, 294 new candidates and five alias records")
