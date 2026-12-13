"""Review direct citations, keeping abstract-only searches distinct."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.request import urlopen

BASE = Path(__file__).resolve().parent
SEED = "PMC7308468"
FILES = {
    "4": "4_0",
    "18": "18_0",
    "21": "21_0",
    "22": "22_1",
    "23": "cr23",
    "25": "cr25",
}
PATTERNS = {
    "pct46": r"(?<!\d)46(?:\s*[.,]\s*\d+)?\s*(?:%|per\s*cent|por cento)",
    "decimal46": r"(?<!\d)46\s*[.,]\s*[12]\d*",
    "fraction": r"\b(?:6|six)\s*(?:/|of|out of|in|de)\s*(?:13|thirteen)\b",
    "line2": r"\b(?:second|2nd|2|segunda)[\W_]*lin(?:e|ha)\b|\b2L\b",
    "control": r"\b(?:disease[\W_]+control|control[\W_]+rate|DCR|controle da doen[çc]a)\b",
}


def data(path):
    return json.loads(path.read_bytes())


def frame(folder):
    a, b, c = [data(folder / k) for k in ["chopenct", "chcites", "chcites2"]]
    assert a["meta"]["count"] == len(a["results"]) == 26
    assert b["hitCount"] == len(b["citationList"]["citation"]) == 18
    assert not c.get("next") and len(c["data"]) == 23
    records = {}
    order = {
        r["openalex"]: int(r["row"])
        for r in csv.DictReader((BASE / "screen.csv").open(encoding="utf-8"))
        if r["openalex"]
    }
    for n, p in enumerate(
        sorted(a["results"], key=lambda entry: order[entry["id"].split("/")[-1]]), 1
    ):

        def idof(key, p=p):
            return p["ids"].get(key, "").split("/")[-1]

        name = str(n)
        pmc = idof("pmcid")
        key = (
            ("PMC" + pmc + ("ht" if n == 16 else ""))
            if pmc
            else FILES.get(name, "abs" + name)
        )
        records[name] = {
            "row": name,
            "title": p["title"],
            "doi": p["doi"] or "",
            "pmid": idof("pmid"),
            "openalex": idof("openalex"),
            "europepmc": "",
            "semantic": "",
            "match": "",
            "source": key,
        }
    for j in b["citationList"]["citation"]:
        (r,) = [r for r in records.values() if r["pmid"] == j["id"]]
        r["europepmc"] = j["id"]
    for item in sorted(
        c["data"], key=lambda i: "DOI" not in i["citingPaper"]["externalIds"]
    ):
        p = item["citingPaper"]
        doi = p["externalIds"].get("DOI")
        if doi:
            (r,) = [
                r
                for r in records.values()
                if r["doi"].lower() == "https://doi.org/" + doi.lower()
            ]
            r["match"] = "DOI"
        elif p["title"].startswith("BRIEF REPORT "):
            (r,) = [
                r
                for r in records.values()
                if r["title"] == p["title"][13:].replace("’", "'")
            ]
            r["match"] = "DOI plus title only"
            r["semantic"] += "|" + p["paperId"]
            continue
        else:
            assert p["title"] == "World Journal of Clinical Cases"
            r = records["?"] = dict.fromkeys(records["1"], "")
            r.update(row="?", title=p["title"], match="unresolved")
        assert not r["semantic"]
        r["semantic"] = p["paperId"]
    return records


def extract(path):
    from lxml import etree, html

    k = path.name
    if k.endswith("ht"):
        return html.parse(str(path)).xpath("//article")[0].text_content()
    if k.startswith("PMC"):
        x = etree.parse(
            str(path), etree.XMLParser(resolve_entities=False, no_network=True)
        )
        assert k == SEED or any(
            "chiusole" in "".join(r.itertext()).lower() for r in x.xpath("//ref")
        )
        return " ".join(" ".join(i.itertext()) for i in x.xpath("//abstract|//body"))
    if k.startswith("abs"):
        t = data(path)["resultList"]["result"][0]["abstractText"]
        return html.fromstring("<div>" + t + "</div>").text_content()
    if k.startswith("cr"):
        return re.sub("<[^>]+>", " ", data(path)["message"]["abstract"])
    return subprocess.check_output(["pdftotext", str(path), "-"]).decode()


def screen(folder, key, show):
    t = " ".join(extract(folder / key).split())
    if key.startswith("PMC") or "_" in key:
        assert len(t) > 5000 and (
            key == SEED
            or "chiusole" in t.lower()
            or not key.endswith("ht")
            and key.startswith("PMC")
        )
    else:
        assert len(t) > 80
    row = {"chars": len(t)}
    for name, pattern in PATTERNS.items():
        hits = list(re.finditer(pattern, t, re.IGNORECASE))
        row[name] = len(hits)
        if show:
            for m in hits:
                print(key, name, t[max(0, m.start() - 72) : m.end() + 85])
    return row


def run(folder, show, expected, indexes):
    rows = frame(folder) if indexes else {r["row"]: r.copy() for r in expected}
    for r in rows.values():
        k = r["source"]
        r["access"] = (
            "unresolved"
            if not k
            else "abstract"
            if k.startswith(("abs", "cr"))
            else "article"
        )
        if k:
            if k.startswith("abs"):
                assert data(folder / k)["resultList"]["result"][0]["id"] == r["pmid"]
            if k.startswith("cr"):
                assert (
                    r["doi"]
                    == "https://doi.org/" + data(folder / k)["message"]["DOI"].lower()
                )
            r.update(screen(folder, k, show))
    return list(rows.values()), screen(folder, SEED, show)


def check(rows, positive):
    assert {r["row"] for r in rows if r["access"] == "abstract"} == {
        r["row"] for r in csv.DictReader((BASE / "access.csv").open(encoding="utf-8"))
    }
    assert len(rows) == 27 and len({r["openalex"] for r in rows}) == 27
    assert sum(bool(r["europepmc"]) for r in rows) == 18
    assert len({s for r in rows for s in r["semantic"].split("|") if s}) == 23
    assert (
        sum(r["match"].startswith("DOI") for r in rows) == 21
        and sum(r["match"] == "DOI plus title only" for r in rows) == 1
    )
    assert int(positive["decimal46"]) >= 3
    for tag, target in [("article", 15), ("abstract", 11)]:
        part = [r for r in rows if r["access"] == tag]
        assert len(part) == target
        print(tag, len(part), {key: sum(int(r[key]) for r in part) for key in PATTERNS})
    assert [r["source"] for r in rows if r["source"] and int(r["pct46"])] == ["4_0"]
    assert not any(
        int(r[k]) for r in rows if r["source"] for k in ("decimal46", "fraction")
    )
    print("Seed positive control", positive)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--show", action="store_true")
    parser.add_argument(
        "--indexes", action="store_true", help="Also recheck direct citation indexes"
    )
    opts = parser.parse_args()
    sources = data(BASE / "sources.json")
    expected = list(csv.DictReader((BASE / "screen.csv").open(encoding="utf-8")))
    check(expected, sources["seed_counts"])
    if not opts.cache:
        if opts.fetch or opts.show or opts.indexes:
            parser.error("Specify --cache DIR")
        return
    folder = opts.cache
    folder.mkdir(parents=True, exist_ok=True)
    for k, v in sources["files"].items():
        if k in ("chopenct", "chcites", "chcites2") and not opts.indexes:
            continue
        path = folder / k
        if opts.fetch and not path.exists():
            with urlopen(v["url"], timeout=40) as f:
                path.write_bytes(f.read())
        if hashlib.sha256(path.read_bytes()).hexdigest() != v["sha256"]:
            print("Changed source", k)
    rows, positive = run(folder, opts.show, expected, opts.indexes)
    assert positive == sources["seed_counts"]
    for r, e in zip(rows, expected, strict=True):
        assert all(str(r.get(k, "")) == v for k, v in e.items()), r["row"]
    print(
        "Frame and screening counts agree."
        if opts.indexes
        else "Frozen frame screening counts agree."
    )


if __name__ == "__main__":
    main()
