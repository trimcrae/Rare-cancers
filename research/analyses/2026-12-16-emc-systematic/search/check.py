"""Extract fields and correction links. Hash raw results if available."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from xml.etree import ElementTree as ET

from blind import items
from fetch import query

here = Path(__file__).resolve().parent


def write(name, rows, create=False):
    if create:
        with (here / name).open("w") as out:
            w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    else:
        assert rows == list(csv.DictReader((here / name).open())), name


def hits(tag, i, ref, pmid, pmcid, doi, year, title, language="", abstract=""):
    return {
        "route": tag,
        "rank": str(i),
        "key": ref,
        "pmid": pmid or "",
        "pmcid": pmcid or "",
        "doi": (doi or "").lower(),
        "year": (year or "")[:4],
        "title": " ".join((title or "").split()),
        "language": language,
        "abstract": abstract,
    }


def read(raw, create=False):
    def load(f):
        return json.loads((raw / f).read_bytes())

    files = {i.name[:-8]: load(i.name) for i in sorted(raw.glob("*.receipt"))}
    for k, v in files.items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"]
    assert parse_qs(urlparse(files["pubmed.json"]["url"]).query)["term"] == [
        query(True)
    ]
    rows = []
    links = []
    j = load("pubmed.json")["esearchresult"]
    ids = j["idlist"]
    xml = [x for f in sorted(raw.glob("pm*.xml")) for x in ET.parse(f).getroot()]
    assert len(xml) == len(ids) == int(j["count"])
    for n, ((pmid, title, abstract), x) in enumerate(zip(items(raw), xml), 1):
        assert pmid == ids[n - 1]
        aid = {
            e.attrib["IdType"]: e.text
            for e in x.findall("PubmedData/ArticleIdList/ArticleId")
        }
        dt = x.findtext(".//PubDate/Year") or x.findtext(".//PubDate/MedlineDate")
        lang = "|".join(e.text for e in x.findall(".//Article/Language") if e.text)
        rows.append(
            hits(
                "PubMed",
                n,
                pmid,
                pmid,
                aid.get("pmc"),
                aid.get("doi"),
                dt,
                title,
                lang,
                "yes" if abstract else "no",
            )
        )
        for c in x.findall(".//CommentsCorrections"):
            links.append(
                {
                    "parent": pmid,
                    "relation": c.attrib["RefType"],
                    "target": c.findtext("PMID") or "",
                    "source": c.findtext("RefSource") or "",
                }
            )
    p = load("pmc.json")["esearchresult"]
    i = 0
    for path in sorted(raw.glob("pmc????.json")):
        r = load(path.name)["result"]
        for key in r["uids"]:
            assert key == p["idlist"][i]
            i += 1
            data = r[key]
            aid = {e["idtype"]: e["value"] for e in data["articleids"]}
            assert aid["pmcid"] == "PMC" + key
            rows.append(
                hits(
                    "PMC",
                    i,
                    aid["pmcid"],
                    aid.get("pmid"),
                    aid["pmcid"],
                    aid.get("doi"),
                    data.get("pubdate"),
                    data.get("title"),
                )
            )
    assert i == int(p["count"])
    for prefix in ["abstract", "anywhere"]:
        cursor = "*"
        i = 0
        for path in sorted(raw.glob(prefix + "*.json")):
            ep = load(path.name)
            assert ep["request"]["cursorMark"] == cursor
            if prefix == "abstract":
                assert ep["request"]["queryString"] == query(False)
            cursor = ep.get("nextCursorMark")
            for r in ep["resultList"]["result"]:
                i += 1
                ref = r["source"] + ":" + r["id"]
                rows.append(
                    hits(
                        "EPMC-" + prefix,
                        i,
                        ref,
                        r.get("pmid"),
                        r.get("pmcid"),
                        r.get("doi"),
                        r.get("pubYear"),
                        r.get("title"),
                    )
                )
        assert i == ep["hitCount"]
    meta = {
        "files": files,
        "translation": j["querytranslation"],
        "warnings": j.get("warninglist"),
        "pmc_translation": p["querytranslation"],
        "pmc_warnings": p.get("warninglist"),
        "counts": Counter(r["route"] for r in rows),
    }
    if create:
        (here / "sources.json").write_text(
            json.dumps(meta, indent=2, ensure_ascii=False) + "\n"
        )
    assert meta == json.loads((here / "sources.json").read_text())
    write("records.csv", rows, create)
    write("links.csv", links, create)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        read(Path(sys.argv[1]), sys.argv[2:] == ["--create"])
    rows = list(csv.DictReader((here / "records.csv").open()))
    links = list(csv.DictReader((here / "links.csv").open()))
    counts = json.loads((here / "sources.json").read_text())["counts"]
    for route, total in counts.items():
        sub = [r for r in rows if r["route"] == route]
        assert [int(r["rank"]) for r in sub] == list(range(1, total + 1))
        assert len({r["key"] for r in sub}) == total
    assert len(rows) == sum(counts.values())
    assert Counter(r["relation"] for r in links) == {
        "CommentIn": 13,
        "ErratumIn": 6,
        "CommentOn": 5,
        "ErratumFor": 3,
    }
    print(
        counts,
        Counter(r["abstract"] for r in rows if r["route"] == "PubMed"),
        len(links),
        "PubMed links",
    )
