"""Offline index checks or rebuild from hash-verified XML with optional cache argument."""

import csv
import hashlib
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = Path(sys.argv[1]) if len(sys.argv) > 1 else None
IN = HERE.parent / "inventory.csv"
if not IN.exists():
    IN = (
        HERE.parents[1]
        / "tree/research/analyses/2026-12-16-emc-systematic/inventory.csv"
    )


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def norm(s):
    return " ".join(
        re.sub(
            r"[^a-z0-9]+",
            " ",
            unicodedata.normalize("NFKC", s).lower().replace("\xad", ""),
        ).split()
    )


prefix = r"extra *(?:skelet+al|sceletal|osseous)"
myx = r"m[yi]xoid"
cs = r"chondro *sarcoma(?:s|ta)?"
pat = {
    "explicit": rf"\b(?:{prefix} +{myx} +{cs}|{myx} +{prefix} +{cs}|{prefix} +chondromyxosarcomas?|{myx} +{cs} +of +soft +(?:parts|tissues?))\b",
    "historical": rf"\b(?:{myx} +{cs}|chordoid +sarcomas?)\b",
    "pair": r"\b(?:(?:ewsr?1?|taf15|tcf12|tfg|fus) *(?:nr4a3|chn|tec|nor1)|nr4a3 *(?:ewsr?1?|taf15|tcf12|tfg|fus))\b",
    "short": r"\b(?:emcs?|esmc|emcst|nr4a3)\b",
}
patterns = {k: re.compile(v) for k, v in pat.items()}


def zones(root):
    out = defaultdict(list)

    def rec(x, z):
        t = x.tag
        if z != "R":
            if t in ("ref-list", "ref", "mixed-citation", "element-citation"):
                z = "R"
            elif z not in ("T", "F"):
                if t in ("table-wrap", "table-wrap-group", "table"):
                    z = "T"
                elif t in ("fig", "fig-group"):
                    z = "F"
                elif t in (
                    "abstract",
                    "trans-abstract",
                    "title-group",
                    "kwd-group",
                    "article-title",
                ):
                    z = "A"
                elif t in ("body", "app", "app-group"):
                    z = "B"
        a = out[z]
        if x.text:
            a.append(x.text)
        for y in x:
            rec(y, z)
            if y.tail:
                a.append(y.tail)
        if t in (
            "p",
            "td",
            "th",
            "tr",
            "title",
            "ref",
            "article-title",
            "kwd",
            "sec",
            "label",
            "table-wrap",
            "fig",
            "abstract",
            "sub-article",
        ):
            a.append(" ")

    rec(root, "X")
    return {k: norm(" ".join(v)) for k, v in out.items()}


def locate(z):
    return {
        k: "".join(i for i in "BTFARX" if p.search(z.get(i, "")))
        for k, p in patterns.items()
    }


def scope(r):
    s = r["explicit"]
    if r["access"] != "body":
        return "unknown"
    if "T" in s:
        return "table"
    if "B" in s:
        return "body"
    if "F" in s:
        return "figure"
    if s == "R":
        return "references_only"
    if s:
        return "other_zone"
    return "none"


def scan(i, p, v, r):
    t = ET.parse(p).getroot()
    a = {
        c.get("pub-id-type"): c.text or ""
        for c in t.findall("front/article-meta/article-id")
    }
    assert a["pmcid"] == i
    if r["pmid"]:
        assert a["pmid"] == r["pmid"]
    if r["doi"]:
        assert a["doi"].lower() == r["doi"] or i == "PMC6066791"
    z = zones(t)
    body = any(z.get(k) for k in "BTF")
    version = a.get("pmcid-ver", "unspecified")
    if version not in (v, "unspecified"):
        assert i in ("PMC5577945", "PMC7607515")
    return dict(
        xml_version=version, access="body" if body else "incomplete", **locate(z)
    )


def main():
    m = json.loads((HERE / "sources.json").read_bytes())
    inv = {x["pmcid"]: x for x in read(IN) if x["pmcid"]}
    assert len(inv) == len(set(inv)) == 1983
    index = read(HERE / "sources.csv")
    assert all(s["pmcid"] in inv and s["url"].startswith("https://") for s in index)
    files = {r["key"]: r for r in index if r["status"] == "200"}
    for k, r in files.items():
        assert len(r["sha256"]) == 64
        if D:
            assert digest(D / k) == r["sha256"], k
    versions = {}
    if D:
        for k, doc in m["batches"].items():
            if doc["sha256"]:
                assert digest(D / k) == doc["sha256"]
            if k.startswith("v") and k.endswith(".json"):
                for q in json.loads((D / k).read_bytes())["records"]:
                    i = q["pmcid"]
                    assert q["requested-id"] == i
                    if inv[i]["pmid"]:
                        assert str(q["pmid"]) == inv[i]["pmid"]
                    versions[i] = next(
                        s["pmcid"] for s in q["versions"] if s["current"]
                    )
        assert set(versions) == set(inv)
        for k in ("cr14694", "cr1200"):
            assert (
                json.loads((D / k).read_bytes())["message"]["DOI"].lower()
                == "10.1200/edbk_175378"
            )
    else:
        versions = m["versions"]
    assert versions == m["versions"]
    out = []
    for i, v in sorted(versions.items()):
        key = v if v in files else (i if i in files else "")
        row = {
            "pmcid": i,
            "record": inv[i]["record"],
            "current": v,
            "key": key,
            "link": f"https://pmc.ncbi.nlm.nih.gov/articles/{i}/",
        }
        if D:
            if key:
                row.update(scan(i, D / key, v, inv[i]))
            else:
                row.update(xml_version="", access="unavailable", **locate({}))
            row["signal"] = scope(row)
        out.append(row)
    p = HERE / "locations.csv"
    if "--create" in sys.argv:
        assert D
        with p.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(out)
    rows = read(p)
    assert len(rows) == len(inv)
    for x, y in zip(rows, out):
        assert all(x[k] == v for k, v in y.items()) and x["signal"] == scope(x), x
    assert inv["PMC8645513"]["pmid"] == "" and inv["PMC7827372"]["pmid"] == "33500692"
    assert Counter(x["signal"] for x in rows) == {
        "none": 575,
        "body": 521,
        "unknown": 358,
        "table": 309,
        "references_only": 193,
        "figure": 22,
        "other_zone": 5,
    }
    ix = {r["pmcid"]: r for r in rows}
    assert ix["PMC10206273"]["explicit"] == "T"
    assert ix["PMC5820899"]["explicit"] == "R" and "B" in ix["PMC5820899"]["historical"]
    assert sum(r["explicit"] == "T" for r in rows) == 159
    assert sum(r["access"] == "unavailable" for r in rows) == 341
    if D:
        limited = set()
        for k in m["batches"]:
            if not k.startswith("full"):
                continue
            root = ET.fromstring(
                (D / k).read_bytes(),
                parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True)),
            )
            for q in root.findall("article"):
                if any(
                    "does not allow" in (c.text or "") for c in q if c.tag == ET.Comment
                ):
                    limited.add(
                        q.findtext(
                            'front/article-meta/article-id[@pub-id-type="pmcid"]'
                        )
                    )
        assert limited == {r["pmcid"] for r in rows if r["access"] == "unavailable"}
    print(Counter(x["signal"] for x in rows), Counter(x["access"] for x in rows))
    print(
        "Body and table",
        sum("T" in x["explicit"] and "B" in x["explicit"] for x in rows),
    )
    print("Tags", Counter(z for x in rows for z in x["explicit"]))


if __name__ == "__main__":
    main()
