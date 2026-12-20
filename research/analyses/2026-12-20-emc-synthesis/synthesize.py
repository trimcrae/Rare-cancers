"""Reproduce the Dec 20 synthesis from the accompanying tracker revision. No AI grades assigned here."""

import argparse
import csv
import hashlib
import io
import json
import math
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
H = HERE.parents[1] / "emc-review-progress"
BASE = HERE.parent / "2026-12-16-emc-systematic"
PRIOR = HERE.parent / "2026-12-13-emc-audit"
sys.path.insert(0, str(H))
import impact
import track

THEMES = dict(
    T="Time and events",
    P="Population, unit or endpoint",
    D="Diagnostic identity",
    A="Assays and biological models",
    R="Treatment and safety",
    S="Statistics and uncertainty",
)


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(filename, records, write):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(records[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(records)
    target = HERE / filename
    if write:
        target.write_text(buf.getvalue())
    assert target.read_text() == buf.getvalue(), filename


def clinical():
    counts = rows(PRIOR / "drilon/table4.csv")
    assert [
        sum(int(x[k]) for x in counts)
        for k in ("stable_ge6mo", "stable_lt6mo", "progressive")
    ] == [8, 13, 11]
    assert all(round(n / 21 * 100) != 25 for n in range(22))
    assert 40 - 100 * 8 / 32 == 15
    # Six exits, five still at risk. Censoring gives credit up to the withdrawal.
    people = rows(BASE / "surgery/data.csv")
    assert Counter(r["best"] for r in people) == {"PR": 4, "SD": 3, "PD": 3, "NV": 1}
    early = [r for r in people if int(r["months"]) <= 6]
    assert len(early) == 6 and sum(int(r["surgery"]) for r in early) == 2
    lower = min(
        math.prod(Fraction(10 - i, 11 - i) for i in range(6) if mask >> i & 1)
        for mask in range(64)
        if mask.bit_count() <= 4
    )
    assert lower == Fraction(5, 9) and float(lower) > 0.55
    # A minimum of 15 positives among 22 guarantees at least 13 among the first 20.
    both = sum(
        math.comb(20, i) * math.comb(2, j)
        for i in range(13, 21)
        for j in range(3)
        if i + j >= 15
    )
    assert both == sum(math.comb(22, i) for i in range(15, 23)) == 280600
    assert round(both / 2**22 * 100, 2) == 6.69
    assert all(16 - (23 - n) >= gate for n, gate in [(20, 13), (22, 15)])
    assert [round(43.8 - v, 1) for v in (71, 39)] == [-27.2, 4.8]
    assert 42 - 5 == 34 + 3 and 23 + 10 + 1 == 34
    print(
        "Clinical checks passed. Conditional bounds are not replacement observations."
    )


def capture(cache):
    # Raw response blobs are retained locally only. The preceding pass holds the first 39 pages.
    manifest = json.loads((HERE / "sources.json").read_text())

    def body(name):
        raw = (cache / (name + ".json")).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == manifest[name]["sha256"]
        return json.loads(raw)

    for name in manifest:
        if name not in ("continuation", "supplement_csv_sha256"):
            body(name)
    assert (
        body("trialtrial")["results"] == {} and not body("trialregistry")["hasResults"]
    )
    for r in rows(HERE / "reach.csv"):
        if r["work"]:
            found = [x for x in body(r["request"])["results"] if x["id"] == r["work"]]
            assert (
                len(found) == 1
                and str(found[0]["cited_by_count"]) == r["cited_by_count"]
            )
    sys.path.insert(0, str(BASE / "supplement"))
    import check

    data, meta = check.build(cache / "combined")
    assert len(meta["pages"]) == 41
    assert hashlib.sha256(data).hexdigest() == manifest["supplement_csv_sha256"]
    prev = json.loads(
        (HERE.parent / "2026-12-20-emc-synthesis-refresh/sources.json").read_text()
    )
    assert {p["url"] for p in prev["pending"]} == {
        p["url"] for p in manifest["continuation"]
    }
    pages = prev["supplement"]["pages"] + manifest["continuation"]
    assert {(p["url"], p["sha256"]) for p in pages} == {
        (p["url"], p["sha256"]) for p in meta["pages"]
    }

    def keyed(records):
        return {(r["source"], r["openalex"] or r["doi"]): r for r in records}

    old = keyed(rows(BASE / "supplement/candidates.csv"))
    new = keyed(csv.DictReader(io.StringIO(data.decode())))
    assert old.keys() == new.keys() and len(new) == 1301
    assert sum(old[k]["title"] != new[k]["title"] for k in new) == 3
    for k in new:
        assert "".join(old[k]["title"].split()) == "".join(new[k]["title"].split())
        assert all(
            old[k][f] == new[k][f] for f in new[k] if f not in ("locations", "title")
        )
    print(
        "Verified both resumed groups, search identifiers, trial responses and citation counts."
    )


def assemble(write):
    cat = track.Catalogue()
    data, _ = track.collect(H, catalogue=cat)
    assert data == rows(H / "progress.csv")
    main = [r for r in data if r["tier"] in ("Tier 1", "Tier 2")]
    assert impact.counts(main, "major_roots") == (111, 77, 85, 59)
    assert (
        len(main) == 792 and sum(x["available_exhausted"] == "Yes" for x in main) == 770
    )
    records = {r["record"]: r for r in main if r["major_roots"]}
    reach = {r["record"]: r for r in rows(HERE / "reach.csv")}
    assert reach.keys() == records.keys()
    assert len({r["work"] for r in reach.values() if r["work"]}) == 77
    assert sum(int(r["cited_by_count"] or 0) >= 100 for r in reach.values()) == 4
    assert sum(0 < int(r["citation_rank"] or 0) <= 100 for r in records.values()) == 14
    decisions = impact.decisions(H / "impact.csv")
    for key in ("ma-sun", "masslung-sun"):
        d = decisions[key]
        assert (d["grade"], d["first_grade"], d["second_grade"]) == (
            "Not major",
            "Not major",
            "Major",
        )
    themes = {r["finding"]: r for r in rows(HERE / "themes.csv")}
    groups = defaultdict(list)
    support = []
    for row in cat.impacts:
        if row["headline"] == "Yes":
            groups[row["finding"]].append(row)
            support.append(
                {
                    c: row[c]
                    for c in (
                        "finding",
                        "root",
                        "record",
                        "check",
                        "stream",
                        "basis",
                        "reported",
                        "test",
                        "guidance",
                        "source",
                        "locator",
                        "second_reason",
                    )
                }
            )
    assert groups.keys() == themes.keys() and len(groups) == 111
    assert len(support) == len({x["check"] for x in support}) == 157
    out = []
    for key, group in sorted(groups.items()):
        names = sorted({x["record"] for x in group})
        assert set(names) == {
            k for k, r in records.items() if key in r["major_roots"].split("|")
        }
        basis = {x["basis"] for x in group}
        label = (
            "Both"
            if len(basis) > 1
            else (
                "Printed conflict" if "conflict_as_printed" in basis else "Conditional"
            )
        )
        out.append(
            dict(
                finding=key,
                theme=THEMES[themes[key]["theme"]],
                summary=themes[key]["reader_question"],
                basis=label,
                reports=len(names),
                full=sum(records[k]["status"] == "Fully audited" for k in names),
                interpretation=(
                    "One recurrence in the radiation group involved a patient irradiated before surgery. Pooling timing reproduces the counts but cannot support a postoperative comparison."
                    if key == "zhu-rt"
                    else decisions[key]["reason"]
                ),
                records=" | ".join(names),
                checks=" | ".join(r["check"] for r in group),
            )
        )
    rep = []
    for k in sorted(records, key=lambda k: (-int(reach[k]["cited_by_count"] or -1), k)):
        r = records[k]
        rep.append(
            dict(
                record=k,
                title=r["title"],
                citations=reach[k]["cited_by_count"],
                rank_dec18=r["citation_rank"],
                year=r["year"],
                tier=r["tier"],
                coverage=r["status"],
                finding_count=len(r["major_roots"].split("|")),
                findings=r["major_roots"].replace("|", " | "),
                source=r["source"],
                openalex=reach[k]["work"],
            )
        )
    ids = {r["check_id"]: r for r in rows(HERE / "trace.csv")}
    used = {}
    for p in sorted(HERE.parent.glob("2026-12-*-emc-*/evidence.csv")):
        for r in rows(p):
            if r["id"] in ids:
                assert r["id"] not in used and r["id"] not in track.WITHDRAWN
                assert cat.records[cat.resolve(r["record"], r["report"])]["tier"] in (
                    "Tier 1",
                    "Tier 2",
                )
                used[r["id"]] = r
    assert used.keys() == ids.keys()
    traces = []
    for k, x in ids.items():
        assert x["finding"] in groups
        r = used[k]
        traces.append(
            dict(
                x,
                record=r["record"],
                source=r["source"],
                locator=r["locator"],
                reported=r["reported"],
                comparison=r["test"],
            )
        )
    for f, a in [
        ("findings", out),
        ("comparisons", support),
        ("reports", rep),
        ("passages", traces),
    ]:
        save(f + ".csv", a, write)
    print("Themes", Counter(x["theme"] for x in out))
    print("Evidence", Counter(x["basis"] for x in out))
    print(
        "Streams",
        Counter(tuple(sorted({r["stream"] for r in v})) for v in groups.values()),
    )
    print(
        "Findings, comparisons, reports, passages",
        len(out),
        len(support),
        len(rep),
        len(traces),
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--cache", type=Path)
    args = ap.parse_args()
    clinical()
    if args.cache:
        capture(args.cache)
    assemble(args.write)
