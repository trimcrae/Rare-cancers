"""Compile the bounded synthesis tables without assigning grades or inferring clinical use."""

import argparse, hashlib, re
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod, comb
from pathlib import Path
from refresh import HERE, S, rows, save, track, verify


def statistics(write):
    # Reuse every arm of the earlier multi-panel extraction, not its textual conclusions.
    data = rows(HERE.parent / "2026-12-16-emc-followup/graph/steps.csv")
    by = {}
    for r in data:
        n, ten, c = (int(r[v]) for v in ("at0", "at10", "censored_to10"))
        bounds = [
            (F(40 * (int(l) - 93), 445), F(40 * (int(h) - 91), 446))
            for l, h in zip(
                r["start_columns"].split(), r["end_columns"].split(), strict=True
            )
        ]
        assert c == 0 and n - ten == len(bounds)
        low = n - sum(l <= 6 for l, h in bounds)
        high = n - sum(h < 6 for l, h in bounds)
        by.setdefault(r["panel"], []).append([n, low, high, ten])
    panels = {k: tuple(map(sum, zip(*v))) for k, v in by.items()}
    assert panels == {
        "A": (22, 18, 19, 17),
        "B": (22, 18, 19, 17),
        "C": (23, 18, 19, 17),
    }
    n, low, high, ten = panels["C"]
    out = []
    for study, reason, size, s in [
        ("GEIS-32", "Month 10 risk table alone", n, ten),
        ("GEIS-32", "Earlier placement of uncertain step", n, low),
        ("GEIS-32", "Later placement of uncertain step", n, high),
        ("GEIS-32", "Earlier step, three unplotted as failures", 26, low),
        ("GEIS-32", "Later step, three unplotted as failures", 26, high),
        ("GEIS-52", "16 binary successes among evaluable participants", 23, 16),
        ("GEIS-52", "16 binary successes among everyone enrolled", 24, 16),
    ]:
        # All assignments to the first 20, next two and remainder.
        pairs = {
            (a, a + b)
            for a in range(21)
            for b in range(3)
            if 0 <= s - a - b <= size - 22
        }
        minima = (max(0, 20 - (size - s)), max(0, 22 - (size - s)))
        assert minima in pairs and tuple(map(min, zip(*pairs))) == minima
        assert any(a >= 13 and b >= 15 for a, b in pairs)
        out.append(
            dict(
                study=study,
                assumption=reason,
                pool=size,
                known_successes=s,
                min20=minima[0],
                min22=minima[1],
                always_clears="Yes"
                if all(a >= 13 and b >= 15 for a, b in pairs)
                else "No",
            )
        )
    assert [r["min22"] for r in out] == [16, 17, 18, 14, 15, 15, 14]
    save(HERE / "bounds.csv", out, write)
    # Independent binary outcomes at the written null. Not the observed trial p-value.
    assert (
        sum(
            comb(20, i) * comb(2, j)
            for i in range(13, 21)
            for j in range(3)
            if i + j >= 15
        )
        == sum(comb(22, j) for j in range(15, 23))
        == 280600
    )

    def km(n, seq):
        return prod(
            (F(n - i - 1, n - i) for i, s in enumerate(seq) if s == "E"), start=F(1)
        )

    assert km(23, "CEEEEEC") == F(17, 22)
    s = [x for x in product("EC", repeat=7) if F(765, 1000) <= km(23, x) < F(775, 1000)]
    assert (
        len(s) == 13
        and {x.count("E") for x in s} == {5}
        and sum(x[-1] == "C" for x in s) == 2
    )
    italian = rows(HERE.parent / "2026-12-16-emc-systematic/surgery/data.csv")
    assert len(italian) == 11 and sum(x["best"] == "PR" for x in italian) == 4
    early = [r for r in italian if int(r["months"]) <= 6]
    assert len(early) == 6 and sum(int(x["surgery"]) for x in early) == 2
    choices = [km(11, x) for x in product("EC", repeat=6) if x.count("C") >= 2]
    assert (
        len(choices) == 57 and min(choices) == F(5, 9) and km(11, "EEEECC") == F(7, 11)
    )
    a = rows(HERE.parent / "2026-12-13-emc-audit/drilon/table4.csv")
    assert [
        sum(int(r[k]) for r in a)
        for k in ("stable_ge6mo", "stable_lt6mo", "progressive")
    ] == [8, 13, 11]
    assert 40 - F(800, 32) == 15 and not any(
        round(100 * F(i, 21)) == 25 for i in range(22)
    )
    assert F(438, 10) - 71 == F(-272, 10) and F(438, 10) - 39 == F(48, 10)
    print(
        "Trial thresholds, all three panels, cohort arithmetic, surgery and control examples passed."
    )


def check_xml(folder):
    from lxml import etree as ET

    n = 0
    for r in rows(HERE / "xml.csv"):
        b = (folder / r["pmcid"]).read_bytes()
        assert hashlib.sha256(b).hexdigest() == r["sha256"]
        obj = ET.fromstring(
            b, parser=ET.XMLParser(resolve_entities=False, no_network=True)
        )
        assert r["pmcid"] in obj.xpath("//article-id/text()")
        text = " ".join("".join(obj.find(".//body").itertext()).split())
        n += 1
        hits = [
            x
            for x in re.finditer(r"(?<![\d.])58(?:[.]0)?(?![.\d])", text)
            if re.search(
                r"15[ -]?(?:yr|y|年|ans)|fifteen|82.{1,27}65|15.{1,8}year",
                text[max(0, x.start() - 192) : x.end() + 178],
                re.I,
            )
        ]
        assert len(hits) == int(r["matches"])
    assert n == 298


def assemble(write, cache=None):
    pr, cat = verify(cache, write)
    statistics(write)
    decisions = rows(HERE / "reliance.csv")
    series = rows(HERE / "series.csv")
    prior = rows(S / "findings.csv")
    assert [x["finding"] for x in prior] == [x["finding"] for x in decisions]
    assert len({x["finding"] for x in decisions}) == 111
    assert Counter(r["use"] for r in decisions) == Counter(
        {
            "Comparison": 55,
            "Source only": 35,
            "Citation-linked recurrence": 7,
            "Grouped citation": 1,
            "Parallel assertion": 8,
            "Likely overlapping versions": 1,
            "Same case in two tables": 1,
            "Printed advice": 1,
            "Protocol rule": 1,
            "Protocol citation": 1,
        }
    )
    assert Counter(r["role"] for r in series) == Counter(
        Primary=12, Reconstruction=1, Related=15, Boundary=11
    )
    assert all(
        r["record"] in pr for r in rows(HERE / "notice.csv") + rows(HERE / "xml.csv")
    )
    assert len({r["record"] for r in rows(HERE / "notice.csv")}) == 30
    fp = rows(HERE / "survival.csv")
    assert len({r["record"] for r in fp}) == len(fp)
    assert all(
        pr[x["record"]]["eligibility"] == "Eligible"
        and int(pr[x["record"]]["year"]) > 2008
        for x in fp
    )
    print("Year 15", Counter(x["form"] for x in fp))
    assert len({r["record"] for r in rows(HERE / "xml.csv")}) == 298
    # Join only assigned reports via the checkpoint aliases. Existing assessments remain separate.
    ev = {}
    for p in sorted(HERE.parent.glob("2026-12-*-emc-*/evidence.csv")):
        if p.parent.name < track.BASE:
            continue
        for v in rows(p):
            if v["id"] in track.WITHDRAWN:
                continue
            k = cat.resolve(v["record"], v["report"])
            if k in pr:
                assert v["id"] not in ev
                ev[v["id"]] = dict(
                    check=v["id"],
                    record=k,
                    folder=p.parent.name,
                    **{
                        t: v[t]
                        for t in [
                            "stream",
                            "status",
                            "locator",
                            "reported",
                            "test",
                            "reader_guidance",
                            "source",
                        ]
                    },
                )
    assert len(ev) == 10002 and len({i["record"] for i in ev.values()}) == 790
    tests = {i for r in series for i in r["checks"].split()}
    assert {
        i
        for r in rows(HERE.parent / "2026-12-20-emc-landmarks/benchmarks.csv")
        for i in r["Evidence IDs"].split()
    } <= tests
    print("Series", len(series), len(tests), len({ev[i]["record"] for i in tests}))
    a = {x["finding"]: x for x in decisions}
    assert all(
        r["check"] in a[r["finding"]]["checks"].split()
        for r in rows(S / "comparisons.csv")
    )
    keys = (
        tests
        | {i for r in decisions for i in r["checks"].split()}
        | {r["check"] for r in fp}
        | {r["check_id"] for r in rows(S / "passages.csv")}
    )
    save(HERE / "support.csv", [ev[k] for k in sorted(keys)], write)
    counts = {r["record"]: r for r in rows(HERE / "reach.csv")}
    chapters = []
    for row in prior:
        f = row["finding"]
        rk = row["records"].split(" | ")
        assert all(
            counts[k]["major"] == "Yes" and counts[k]["eligibility"] == "Eligible"
            for k in rk
        )
        assert int(row["full"]) == sum(pr[k]["status"] == "Fully audited" for k in rk)
        numbers = [
            int(counts[k]["dec20_citations"])
            for k in rk
            if counts[k]["dec20_citations"] != ""
        ]
        chapters.append(
            dict(
                finding=f,
                theme=row["theme"],
                summary=row["summary"],
                evidence=row["basis"],
                interpretation=row["interpretation"],
                use=a[f]["use"],
                passage=a[f]["reason"],
                limit=a[f]["limit"],
                affected_records=row["records"],
                full_audits=row["full"],
                indexed=len(numbers),
                max_citations=max(numbers, default=""),
                checks=a[f]["checks"],
            )
        )
    save(HERE / "catalogue.csv", chapters, write)
    assert sum(int(r["full_audits"]) > 0 for r in chapters) == 77
    assert len({r["record"] for r in counts.values() if r["major"] == "Yes"}) == 85
    print("Catalogue and supporting checks", len(chapters), len(keys))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write", action="store_true")
    p.add_argument("--cache", type=Path)
    p.add_argument("--xml", type=Path)
    a = p.parse_args()
    assemble(a.write, a.cache)
    if a.xml:
        check_xml(a.xml)
