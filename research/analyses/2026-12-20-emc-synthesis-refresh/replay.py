"""Rebuild the first refresh pass from saved public responses, without network access."""

import argparse
import csv
import hashlib
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-16-emc-systematic"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def parse(cache, out):
    # Isolate the two identically named parser modules. Never write to the frozen search.
    for name, code in [
        ("search", "check.here = out; check.read(raw, create=True)"),
        ("supplement", """
data, meta = check.build(raw)
(out / 'partial.csv').write_bytes(data)
(out / 'partial.json').write_text(json.dumps(meta))
"""),
    ]:
        subprocess.run(
            [sys.executable, "-B", "-c",
             "import check, json, sys\nfrom pathlib import Path\n"
             "raw, out = map(Path, sys.argv[1:])\n" + code,
             cache / name / "raw", out],
            cwd=BASE / name, check=True,
        )


def manifest(cache, out):
    core = json.loads((out / "sources.json").read_text())
    extra = json.loads((out / "partial.json").read_text())
    old = json.loads((BASE / "supplement/sources.json").read_text())
    receipts = {}
    for log in ("search.jsonl", "supp.jsonl"):
        for line in (cache / log).read_text().splitlines():
            entry = json.loads(line)
            url = entry.pop("url")
            assert url not in receipts
            receipts[url] = entry
    pages = extra["pages"]
    assert len(core["files"]) == 40 and len(pages) == 39
    for item in [*core["files"].values(), *pages]:
        receipt = receipts.pop(item["url"])
        assert receipt["status"] == 200
        item["checked_utc"] = receipt["checked"]
    urls = {p["url"] for p in pages}
    expected = {p["url"] for p in old["pages"]}
    assert urls < expected and len(expected - urls) == 2
    pending = []
    for p in old["pages"]:
        if p["url"] in urls:
            continue
        gap = {k: p[k] for k in ("db", "q", "page", "url")}
        gap.update(receipts.pop(p["url"], {"status": "deferred"}))
        pending.append(gap)
    assert not receipts and "429" in pending[0]["status"] and pending[1]["status"] == "deferred"
    candidates = rows(out / "partial.csv")
    for pmid, doi in extra["controls_pmid_doi"].items():
        assert any(r["source"] == "OpenAlex" and (r["pmid"], r["doi"]) == (pmid, doi)
                   for r in candidates)
        assert any(r["source"] == "Crossref" and r["doi"] == doi for r in candidates)
    assert (out / "links.csv").read_bytes() == (BASE / "search/links.csv").read_bytes()
    return {"search": core, "supplement": extra, "pending": pending,
            "outputs_sha256": {n: hashlib.sha256((out / n).read_bytes()).hexdigest()
                               for n in ("records.csv", "links.csv", "partial.csv")}}


def summary(out):
    result = io.StringIO()
    writer = csv.writer(result, lineterminator="\n")
    writer.writerow(["route", "baseline", "observed", "added_keys", "unobserved_keys",
                     "added_keys_in_inventory", "changed_years", "changed_titles"])
    inventory = rows(BASE / "inventory.csv")
    for field, before, after in [
        ("route", BASE / "search/records.csv", out / "records.csv"),
        ("source", BASE / "supplement/candidates.csv", out / "partial.csv"),
    ]:
        old, new = rows(before), rows(after)
        names = {r[field] for r in old}
        assert names == {r[field] for r in new}
        for name in sorted(names):
            def keyed(data):
                selected = [r for r in data if r[field] == name]
                m = {r.get("key") or r["openalex"] or r["doi"]: r for r in selected}
                assert len(m) == len(selected)
                return m

            a, b = keyed(old), keyed(new)
            added = b.keys() - a.keys()
            absent = a.keys() - b.keys()
            assert all(name == "OpenAlex" and a[k]["locations"].startswith("oa12_1:")
                       and len(a[k]["locations"].split()) == 1 for k in absent)
            matched = set()
            for k in added:
                assert name == "PMC"
                ids = {r["record"] for r in inventory
                       if any(b[k][c] and b[k][c].lower() in r[c].lower().split("|")
                              for c in ("pmid", "pmcid", "doi"))}
                assert ids == {"PMID:" + b[k]["pmid"]}
                matched.add(k)
            same = a.keys() & b.keys()
            years = [k for k in same if a[k]["year"] != b[k]["year"]]
            titles = [k for k in same if a[k]["title"] != b[k]["title"]]
            assert all("".join(a[k]["title"].split()) == "".join(b[k]["title"].split())
                       for k in titles)
            for k in same:
                assert all(a[k][c] == b[k][c] for c in a[k]
                           if c not in {"locations", "rank", "title", "year"})
            writer.writerow([name, len(a), len(b), len(added), len(absent),
                             len(matched), len(years), len(titles)])
    return result.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp)
        parse(args.cache.resolve(), directory)
        report = manifest(args.cache, directory)
        outputs = {"sources.json": json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                   "summary.csv": summary(directory)}
        for filename, content in outputs.items():
            dest = HERE / filename
            if args.write:
                dest.write_text(content)
            assert dest.read_text() == content, filename
        print(outputs["summary.csv"], "Verified 79 responses. Two query groups remain open.")
