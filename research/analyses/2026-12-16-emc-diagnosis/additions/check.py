"""Reconcile report identifiers and linked notices without inferring independence."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[1]
sources = here / "sources.json"
meta = json.loads(sources.read_text())
create = "--create" in sys.argv


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def check(name, records):
    path = here / name
    if create:
        with path.open("w") as f:
            wr = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
            wr.writeheader()
            wr.writerows(records)
    assert read(path) == records, name


def parent(s):
    return root / ("2026-12-16-emc-" + s)


aliases = {}
for r in read(parent("systematic") / "inventory.csv"):
    for ref in (
        (r["doi"] + "|" + r["other_doi"] + "|pmid:" + r["pmid"] + "|" + r["pmcid"])
        .lower()
        .split("|")
    ):
        if ref and ref != "pmid:":
            aliases[ref] = r["record"]
for part in ["recurrence", "survival"]:
    for r in read(parent(part) / "additions/records.csv"):
        aliases[r["key"].lower()] = r["record"]
keys = {r["report"].lower() for f in here.parent.glob("*/checks.csv") for r in read(f)}


def identifier(r):
    out = {}
    if r["doi"]:
        out.update(doi=r["doi"], url="https://doi.org/" + r["doi"])
    if r["pubmed_url"]:
        out.update(pubmed_url=r["pubmed_url"])
    return out


def row(k, doi, pmid, pmcid, lang, year, title, flags):
    key = doi or "pmid:" + pmid
    record = "PMID:" + pmid if pmid else "DOI:" + doi
    prior = (
        aliases.get(key) or aliases.get("pmid:" + pmid) or aliases.get(pmcid.lower())
    )
    assert prior in (None, record), (key, prior, record)
    return {
        "key": key,
        "record": record,
        "pubmed_url": "https://pubmed.ncbi.nlm.nih.gov/" + pmid + "/" if pmid else "",
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "title": title,
        "language": lang,
        "year": year,
        "stratum": "prior" if prior else "candidate",
        "file": k,
        "linked": flags,
    }


def articles(raw, k):
    for e in ET.parse(raw / k).getroot():

        def field(name, elem=e):
            return elem.findtext(
                './PubmedData/ArticleIdList/ArticleId[@IdType="' + name + '"]', ""
            )

        pmid = e.findtext(".//PMID")
        title = " ".join("".join(e.find(".//Article/ArticleTitle").itertext()).split())
        flags = "|".join(
            v.get("RefType") + ":" + v.findtext("PMID", "")
            for v in e.findall(
                "./MedlineCitation/CommentsCorrectionsList/CommentsCorrections"
            )
        )
        yield row(
            k,
            field("doi").lower(),
            pmid,
            field("pmc"),
            e.findtext(".//Language", ""),
            e.findtext(".//Year", ""),
            title,
            flags,
        )


def passages(raw, citing):
    import re
    from io import BytesIO

    from lxml import etree as ETX
    from openpyxl import load_workbook

    def txt(el):
        return " ".join("".join(el.itertext()).split())

    def body(doc):
        return txt(doc.find(".//body"))

    rows = []
    for i, r in enumerate(citing, 1):
        k = r["pmcid"]
        saved = meta["items"].get(k, {}).get("status") == 200
        ref = ""
        n = ""
        range_link = ""
        if saved:
            doc = ETX.parse(str(raw / k))
            assert doc.findtext('.//article-id[@pub-id-type="pmid"]') == r["pmid"]
            target = [
                a.get("id")
                for a in doc.findall(".//ref")
                if "10.3389/fonc.2022.890040" in txt(a) or "35875111" in txt(a)
            ]
            assert len(target) == 1, (i, target)
            ref = target[0]
            n = str(
                sum(
                    ref in a.get("rid", "").split()
                    for a in doc.findall(".//body//xref")
                )
            )
            t = body(doc)
            assert not re.search(r"(?<!\d)2[,\s]?698(?!\d)", t), (k, "count")
            assert not re.search(
                r"\bEMCS?\b|extra.?skeletal myxoid|myxoid chondrosarc|nr4a3",
                t,
                re.IGNORECASE,
            )
            if n == "0":
                range_link = {4: "33–35", 25: "30–32"}[i]
                assert range_link in t
            if i == 18:
                assert ref == "B140" and n == "2"
                assert "10.1186/s13018-022-03050-3" in txt(
                    doc.find('.//ref[@id="B37"]')
                )
                assert "prophylactic lymphadenectomy despite the absence" in t
            if i == 3:
                assert ref == "R28" and "OR 2.54" in t
            if i == 19:
                assert ref == "CR12" and "11.9%" in t
        rows.append(
            {
                "rank": str(i),
                "record": r["record"],
                "pmcid": k,
                "body": "available" if saved else ("failed" if k else "no PMCID"),
                "ref": ref,
                "explicit": n,
                "range_link": range_link,
                "number_2698": "absent" if saved else "unknown",
                "note": {
                    3: "Check metastasis endpoint",
                    18: "Surgery and citation target",
                    19: "Distant rate check",
                }.get(i, ""),
            }
        )
    check("passages.csv", rows)
    nl = ETX.parse(str(raw / "nl"))
    assert "0.718" in body(nl) and "2756 patients without LNM" in body(nl)
    tab = nl.find('.//table-wrap[@id="Tab1"]')
    groups = [
        "Leiomyosarcoma",
        "Rhabdomyosarcoma",
        "Angiosarcoma",
        "Ewing sarcoma",
        "Epithelioid sarcoma",
        "Clear cell sarcoma",
    ]
    cells = {
        txt(r[0]): [int(txt(x).split()[0]) for x in r[1:4]]
        for r in tab.findall(".//tr")
        if txt(r[0]) in groups
    }
    assert set(cells) == set(groups) and tuple(
        map(sum, zip(*cells.values(), strict=True))
    ) == (3276, 2993, 283)
    assert any(
        "2756 (92.1%)" in txt(r) and "Yes" in txt(r) for r in tab.findall(".//tr")
    )
    t = txt(nl.find('.//table-wrap[@id="Tab4"]'))
    assert "n = 968" in t and "n = 260" in t and t.count("n = 244") == 2
    assert "0.718 (0.535–0.962)" in txt(nl.find('.//table-wrap[@id="Tab5"]'))
    assert (
        "2,756"
        in load_workbook(BytesIO((raw / "nlsup").read_bytes())).active["A2"].value
    )
    assert json.loads((raw / "notice").read_text())["message"]["total-results"] == 0


def replay(raw):
    for k, v in meta["items"].items():
        if "error" in v:
            continue
        b = (raw / k).read_bytes()
        assert (
            len(b) == int(v["bytes"]) and hashlib.sha256(b).hexdigest() == v["sha256"]
        )
    rows = [r for k in ["extra", "pm"] for r in articles(raw, k)]
    assert {r["pmid"] for r in rows if r["file"] == "extra"} == set(
        json.loads((raw / "search").read_text())["esearchresult"]["idlist"]
    )
    u = json.loads((raw / "u7").read_text())["message"]
    rows.append(
        row(
            "u7",
            u["DOI"],
            "",
            "",
            u["language"],
            str(u["published"]["date-parts"][0][0]),
            u["title"][0],
            "",
        )
    )
    assert json.loads((raw / "updates").read_text())["message"]["total-results"] == 0
    rows.extend(
        r for k in ("surgery", "liu") for r in articles(raw, k) if r["key"] in keys
    )
    assert {
        x.split("updates:")[-1]
        for x in meta["items"]["updates"]["url"].split("filter=")[1].split(",")
    } == {
        k
        for k in keys
        if k.startswith("10.")
        and k not in {r["key"] for r in rows if r["file"] in ("surgery", "liu")}
    }
    check("crosswalk.csv", sorted(rows, key=lambda r: r["key"]))
    linked = list(articles(raw, "liu"))
    assert [r["pmid"] for r in linked] == meta["items"]["liu"]["url"].split("&id=")[
        1
    ].split(",")
    if (raw.parent.parent / "sites/raw/citing").exists():
        cited = json.loads((raw.parent.parent / "sites/raw/citing").read_text())
        assert [r["pmid"] for r in linked] == [
            r["id"] for r in cited["citationList"]["citation"] if r["source"] == "MED"
        ]
    check("liu.csv", linked)
    passages(raw, linked)
    version = json.loads((raw / "versions").read_text())["message"]
    assert version["published-online"]["date-parts"] == [[2026, 12, 9]]
    contextual = list(articles(raw, "context"))
    contextual.append(
        row("versions", version["DOI"], "", "", "", "2026", version["title"][0], "")
    )
    check("context.csv", contextual)


if len(sys.argv) > 1:
    replay(Path(sys.argv[1]))
records = read(here / "crosswalk.csv")
cites = read(here / "liu.csv")
assert len(keys) == len(records) == len({r["record"] for r in records}) == 52
assert keys == {r["key"] for r in records}
assert len(cites) == len({r["record"] for r in cites}) == 26
extra = [r for r in records if r["stratum"] == "candidate"]
assert len(extra) == 19
check("records.csv", extra)
for r in records + cites:
    assert (
        r["key"] in aliases
        or "pmid:" + r["pmid"] in aliases
        or r["pmcid"].lower() in aliases
    ) == (r["stratum"] == "prior")
contextual = read(here / "context.csv")
assert [x["record"] for x in contextual] == [
    "PMID:33443863",
    "PMID:39332710",
    "DOI:10.3390/cancers18243946",
]
ids = {r["record"]: identifier(r) for r in records + cites + contextual}
if create:
    meta["identifiers"] = ids
    sources.write_text(
        json.dumps(meta, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    )
assert ids == meta["identifiers"]
print(
    "52 report keys, 19 additions, 26 citing records,",
    sum(x["stratum"] == "prior" for x in cites),
    "already linked",
)
print([(r["pmid"], r["linked"]) for r in records if r["linked"]])

routes = read(here / "passages.csv")
assert [r["record"] for r in routes] == [r["record"] for r in cites]
assert sum(r["number_2698"] == "absent" for r in routes) == 19
assert sum(int(r["explicit"] or 0) > 0 for r in routes) == 17
assert sum(bool(r["range_link"]) for r in routes) == 2
assert (
    3276 - 283 == 2993 and 2993 - 237 == 2756 and 968 + 260 == 1228 and 244 * 2 == 488
)
assert round(0.026, 2) == 0.03 and round(4299 / 35987 * 100, 1) == 11.9
