"""Verify offline, verify raw snapshots with ../raw, or replay fresh inputs via DIR --build."""

import csv
import hashlib
import html
import io
import json
import pathlib
import re
import sys
import unicodedata
from collections import Counter, defaultdict

import fetch

ROOT = pathlib.Path(__file__).resolve().parent
CONTROLS = {
    "4261659": "10.1016/s0046-8177(72)80042-x",
    "18951519": "10.1002/cncr.23978",
    "31331701": "10.1016/s1470-2045(19)30319-5",
    "40885991": "10.1186/s13018-025-06245-6",
    "41055792": "10.1007/s00432-025-06316-5",
}


def match(title):
    s = "".join(
        x
        for x in unicodedata.normalize("NFKD", title.casefold())
        if not unicodedata.combining(x)
    )
    if "nr4a3" in s and re.search(
        "sarcom|rearrang|ews|taf15|tcf12|tfg|fusion|emc|myoepithe", s
    ):
        return True
    if re.search(
        "chordoid.*sarcom|sarcom.*chordoid|[黏粘]液.*[软軟]骨肉[瘤腫]|점액.*연골육종",
        title.casefold(),
    ):
        return True
    if re.search("m[yιi]x[oö]|mikso|миксо", s) and re.search(
        "ondr|хондр|soft parts|extraskeletal", s
    ):
        return True
    return bool(
        re.search(r"extra.?skelet|extra.?osse|extra.?squelet|extra.?esquelet", s)
        and "ondr" in s
        and not re.search("mesenchym|mesenquim", s)
    )


def clean(text):
    return " ".join(html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", "", text or "")).split())


def article(db, item):
    if db == "oa":
        ids = item["ids"]
        pmid = ids.get("pmid", "").strip("/").split("/")[-1]
        pmcid = ids.get("pmcid", "").strip("/").split("/")[-1].removeprefix("PMC")
        return (
            (item["doi"] or "").removeprefix("https://doi.org/").lower(),
            pmid,
            ("PMC" + pmcid) if pmcid else "",
            clean(item["title"]),
            str(item["publication_year"]),
            "OpenAlex",
            item["id"].split("/")[-1],
        )
    t = " / ".join(item.get("title", []))
    return (
        item["DOI"].lower(),
        "",
        "",
        clean(t),
        str(item["published"]["date-parts"][0][0]),
        "Crossref",
        "",
    )


def build(cache):
    rows = {}
    refs = defaultdict(list)
    pages = []
    for f in sorted(cache.glob("*.meta")):
        m = json.loads(f.read_text())
        pages.append(m)
        if "error" in m:
            continue
        raw = (cache / m["file"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == m["sha256"]
        db = m["db"]
        n, hits = fetch.unpack(db, raw)
        assert (n, len(hits)) == (m["total"], m["rows"])
        m["matched"] = 0
        for pos, item in enumerate(hits, 1):
            r = article(db, item)
            if not match(r[3]) and not (db == "oa" and m["q"] != fetch.GROUPS[8]):
                continue
            m["matched"] += 1
            key = (db, r[6] or r[0])
            if key in rows:
                assert rows[key] == r, (key, rows[key], r)
            rows[key] = r
            refs[key].append(f"{f.stem}:{pos}")
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(
        ["doi", "pmid", "pmcid", "title", "year", "source", "openalex", "locations"]
    )
    for k, r in sorted(rows.items()):
        writer.writerow([*r, " ".join(refs[k])])
    b = out.getvalue().encode()
    return b, {
        "controls_pmid_doi": CONTROLS,
        "pages": pages,
        "csv_sha256": hashlib.sha256(b).hexdigest(),
    }


def main():
    dst = ROOT / "candidates.csv"
    config = ROOT / "sources.json"
    if len(sys.argv) > 1:
        data, meta = build(pathlib.Path(sys.argv[1]))
        if sys.argv[2:] == ["--build"]:
            dst.write_bytes(data)
            config.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
        assert data == dst.read_bytes() and meta == json.loads(config.read_text())
    manifest = json.loads(config.read_text())
    assert manifest["controls_pmid_doi"] == CONTROLS
    assert manifest["csv_sha256"] == hashlib.sha256(dst.read_bytes()).hexdigest()
    pages = manifest["pages"]
    for m in pages:
        assert m["url"] == fetch.request(m["db"], m["q"], m["page"])
    for db, qs in [("oa", fetch.GROUPS), ("cr", [fetch.BASE] + fetch.ALT)]:
        for q in qs:
            entries = [x for x in pages if x["db"] == db and x["q"] == q]
            assert entries and sorted(x["page"] for x in entries) == list(
                range(1, 1 + len(entries))
            )
            if not any("error" in x for x in entries):
                assert sum(x["rows"] for x in entries) == (
                    entries[0]["total"]
                    if db == "oa"
                    else min(entries[0]["total"], 1000 if q == fetch.BASE else 200)
                )
    records = list(csv.DictReader(dst.read_text().splitlines()))
    assert len({(r["source"], r["openalex"] or r["doi"]) for r in records}) == len(
        records
    )
    occ = Counter()
    for r in records:
        assert r["title"] and 1800 <= int(r["year"]) <= int(fetch.UNTIL[:4]), r
        assert not r["pmid"] or r["pmid"].isdigit(), r
        assert not r["pmcid"] or re.fullmatch("PMC[0-9]+", r["pmcid"]), r
        if r["source"] == "Crossref":
            assert match(r["title"]) and r["doi"]
        for z in r["locations"].split():
            occ[z.split(":")[0]] += 1
    for m in pages:
        if "file" in m:
            assert occ[pathlib.Path(m["file"]).stem] == m["matched"]
    for pmid, doi in CONTROLS.items():
        assert any(r["pmid"] == pmid and r["doi"] == doi for r in records)
        assert any(r["source"] == "Crossref" and r["doi"] == doi for r in records)
    for db in ["OpenAlex", "Crossref"]:
        cur = [r for r in records if r["source"] == db]
        print(
            db,
            len(cur),
            "no DOI",
            sum(not r["doi"] for r in cur),
            "no PMID",
            sum(not r["pmid"] for r in cur),
        )
    print("Total", len(records), "controls", len(CONTROLS), "checked")


if __name__ == "__main__":
    main()
