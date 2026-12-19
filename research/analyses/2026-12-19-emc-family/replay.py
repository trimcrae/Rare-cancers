"""Recheck the packet ledger. Optionally supply the public-file scratch root for source tests."""

import csv
import hashlib
import io
import subprocess
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "b13816f69089e217936f6e4c99369625b5799cf5"
TRACK = "research/emc-review-progress/progress.csv"


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def old(rev):
    snapshot = subprocess.check_output(
        ["git", "show", rev + ":" + TRACK], cwd=ROOT, text=True
    )
    return {r["record"]: r for r in csv.DictReader(io.StringIO(snapshot))}


def ledger():
    before = old(BASE)
    former = {
        k
        for k, v in old("1da60c99df").items()
        if v["review_action"] == "Check available evidence"
    }
    assert len(former) == 23 and all(
        before[k]["review_action"] == "Await new evidence"
        and before[k]["available_exhausted"] == "Yes"
        for k in former
    )
    dossiers = rows("decisions.csv")
    ev = rows("evidence.csv")
    checks = {q["record"]: q for q in rows("challenge.csv")}
    assert len(dossiers) == len(checks) == 15 and former.isdisjoint(checks)
    assert len(ev) == len({x["id"] for x in ev}) == 209
    assert Counter(q["decision"] for q in dossiers) == {
        "Excluded": 1,
        "Blocked": 10,
        "Targeted": 4,
    }
    cov = rows("coverage.csv")
    assert len(cov) == 90
    assert Counter(x["status"] for x in ev) == {
        "compatible": 91,
        "conditional": 58,
        "unresolved": 20,
        "conflict_as_printed": 40,
    }
    assert all(
        x["stream"] == "mixed_context"
        for x in ev
        if x["status"] == "conflict_as_printed"
    )
    roster = rows("screen/roster.csv")
    assert {r["record"] for r in roster} == checks.keys() - before.keys()
    tasks = Counter()
    for r in roster:
        votes = [v for v in rows("screen/votes.csv") if v["rank"] == r["rank"]]
        assert len(votes) == len({v["reader"] for v in votes}) == 2
    for q in dossiers:
        k = q["record"]
        ids = {x["id"] for x in ev if x["record"] == k}
        assert int(q["new_checks"]) == len(ids)
        assert int(q["prior_checks"]) + len(ids) == int(q["checks"])
        if k in before:
            assert (
                before[k]["checks"] == q["prior_checks"]
                and before[k]["tier"] == q["prior_tier"]
                and before[k]["paired"] == "Yes"
            )

        else:
            assert q["decision"] == "Targeted" and q["tier"] == "Tier 3"
        c = [x for x in cov if x["record"] == k]
        assert {x["area"] for x in c} == {
            "figures",
            "text",
            "tables",
            "results",
            "linked sources",
            "supplements",
        }
        if q["decision"] == "Complete with limitations":
            assert q["eligibility"] == "Eligible" and all(
                x["outcome"] != "Unresolved" for x in c
            )
        ch = checks[k]
        assert ch["reader"] != ch["independent_reader"] and ch["resolution"]
        for task in ch["routed"].split(" | "):
            assert task in ids | {"screen", "report"}
            tasks["check" if task in ids else task] += 1
    assert tasks == {"check": 128, "screen": 1, "report": 2}
    print(
        "15 report decisions, 90 coverage rows, 209 checks, 131 routed tasks, 23 earlier records retired."
    )


def files(scratch):
    result = {}
    ledger = rows("sources.csv")
    assert len(ledger) == len({q["url"] for q in ledger}) == 111
    for r in ledger:
        if r["status"] not in {"200", "Cached"}:
            assert not r["sha256"] and not r["storage"]
            continue
        f = scratch / r["storage"]
        assert f.stat().st_size == int(r["size"])
        assert hashlib.sha256(f.read_bytes()).hexdigest() == r["sha256"]
        key = (int(r["item"]), r["file"])
        assert key not in result
        result[key] = f
    assert len(result) == 108
    return result


def words(e):
    return " ".join(" ".join(e.itertext()).split())


def table(tree, number):
    return [
        [words(cell) for cell in tr]
        for tr in tree.xpath("//table-wrap")[number - 1].xpath(".//tbody/tr")
    ]


def compare(scratch):
    from math import sqrt
    from statistics import variance

    from lxml import etree
    from openpyxl import load_workbook
    from scipy.stats import chi2, f

    raw = files(scratch)
    targets = rows("decisions.csv")
    display_counts = [
        (0, 3, 0),
        (3, 3, 0),
        (5, 0, 0),
        (4, 2, 0),
        (2, 2, 1),
        (1, 7, 2),
        (0, 1, 3),
        (4, 4, 0),
        (4, 3, 1),
        (2, 4, 1),
        (5, 2, 1),
        (5, 4, 0),
        (3, 3, 5),
        (5, 2, 0),
        (0, 0, 0),
    ]
    trees = {}
    for r, d in zip(targets, display_counts, strict=True):
        i = int(r["item"])
        (src,) = [
            x
            for x in rows("sources.csv")
            if x["record"] == r["record"] and x["use"] == "Original"
        ]
        t = etree.parse(
            raw[i, src["file"]],
            etree.XMLParser(resolve_entities=False, no_network=True),
        )
        trees[i] = t
        ids = {
            x.get("pub-id-type"): x.text
            for x in t.xpath("/article/front/article-meta/article-id")
        }
        assert "PMID:" + ids["pmid"] == r["record"]
        assert (
            tuple(
                len(t.xpath("//" + x))
                for x in ("fig", "table-wrap", "supplementary-material")
            )
            == d
        )
    for (i, name), path in raw.items():
        if name.endswith((".docx", ".xlsx")):
            with ZipFile(path) as z:
                assert z.testzip() is None

    def body(n):
        return words(trees[n].find(".//body"))

    emc = "extraskeletal myxoid chondrosarcoma"
    assert emc in words(trees[0].xpath("//table-wrap")[0]).lower()
    assert 131 + 27 + 6 == 164 and 131 + 27 * 2 + 6 * 3 == 203 and 77 + 96 - 164 == 9
    assert [emc.title(), "9231/3", "3"] in table(trees[1], 1)
    for line in table(trees[1], 2)[-3:]:
        o, e = int(line[3]), float(line[4])
        assert round(o / e, 2) == float(line[5])
        lo = chi2.ppf(0.05, 2 * o) / (2 * e)
        hi = chi2.ppf(0.95, 2 * (o + 1)) / (2 * e)
        assert f"{lo:.2f}, {hi:.2f}" == line[6]
    assert (
        "extraskeletal chondrosarcoma" in body(3).lower() and emc not in body(3).lower()
    )
    assert round(59.4 * 1.12, 3) == 66.528
    a, b = table(trees[13], 1)[1], table(trees[13], 2)[3]
    assert a[0] == "2" and a[3:] == [
        "extraskeletal myxoid",
        "buttock",
        "−",
        "−",
        "−",
        "+",
    ]
    assert b[0] == "11" and b[3:] == ["extraskeletal myxoid", "thigh", "+", "+", "lung"]
    assert "1.446, p = 0.30" in body(13)
    assert round(f.sf(1.446, 9, 90), 5) == 0.18068
    assert len(trees[13].xpath("//graphic")) == 21
    r = table(trees[49], 1)[13]
    assert r[0].lower() == emc and r[1:] == ["5", "2", "—", "1", "—", "1", "1"]
    assert any(x[1].lower() == emc and x[-1] == "No" for x in table(trees[425], 1))
    assert emc in words(trees[993].xpath("//table-wrap")[0]).lower()
    ref = trees[993].xpath("//ref")
    assert all("8616759" in words(ref[i]) for i in (4, 11))
    assert "median PFS of 19 months" in body(1039)
    trial = etree.parse(raw[1039, "refs"]).xpath(
        "//PubmedArticle[MedlineCitation/PMID='31331701']"
    )[0]
    assert trial.xpath(".//CommentsCorrections[@RefType='ErratumIn']/PMID/text()") == [
        "31579002"
    ]
    assert 4 + 16 + 2 == 22 and round(400 / 22, 1) == 18.2
    assert "71.1" in words(trees[1148].xpath("//table-wrap")[2])
    assert not any(round(100 * j / 46, 1) == 71.1 for j in range(47))
    # Directly use the supplement's second feature block and the printed thresholds.
    wb = load_workbook(
        io.BytesIO(raw[1296, "pone.0267569.s001.xlsx"].read_bytes()), read_only=True
    )
    head, *data = list(wb.active.values)
    wb.close()
    data = [x for x in data if x[0] is not None]
    assert len(data) == 39 and [x[5] for x in data] == [1] * 12 + [2] * 27
    assert data[12][0] == 13 and data[12][3].lower() == emc
    assert data[12][24] <= 0.5 and data[12][39] >= 2.7 and data[12][41] <= 0.14
    assert "0.890" in body(1296) and "0.773" in body(1296)
    for j, scale, cut, correct in [(753, 3, 15157, (22, 7)), (757, 4, 13799, (20, 8))]:
        assert head[j] == f"WavEnLL_s-{scale}" and data[12][j] >= cut
        a, b = [x[j] for x in data[:12]], [x[j] for x in data[12:]]
        m = [[float(x > y) + 0.5 * (x == y) for y in a] for x in b]
        assert sum(map(sum, m)) == 238 and sum(map(sum, m[1:])) == 226
        assert (sum(x >= cut for x in b), sum(y < cut for y in a)) == correct
        auc = 238 / (27 * 12)
        se = sqrt(
            variance(sum(x) / 12 for x in m) / 27
            + variance(sum(x) / 27 for x in zip(*m)) / 12
        )
        line = table(trees[1296], 4)[7 - scale]
        assert (
            line[0].endswith(head[j])
            and line[1]
            == f"{auc:.3f} ({auc - 1.959964 * se:.3f}–{auc + 1.959964 * se:.3f})"
        )
        print(head[j], line[1], "correctly classified malignant and benign", correct)
    r = table(trees[1396], 1)[3]
    assert (
        r[0] == "4"
        and r[1].lower() == emc
        and r[2].replace(" ", "") == r[3] == "EWSR1-NR4A3"
    )
    assert "2 " + emc + "s" in body(1416).lower()
    e, r = table(trees[1416], 1)[10:12]
    assert "51,1" in e[2] and "4.7" in r[2] and "4.1" in r[3]
    assert "40.8 kPa, with 50% sensitivity and 79% specificity" in body(
        1416
    ) and "46% sensitivity and 84% specificity" in body(1416)
    # With these benign upper quartiles at least 20 of 82 exceed each cutoff.
    assert [i for i in range(83) if round(100 * i / 82) in (79, 84)] == [65, 69]
    assert (
        82 - 20 < 65
        and [i for i in range(55) if round(100 * i / 54) == 46] == [25]
        and 25 < 54 / 2
    )
    assert "34315971" in words(trees[1500].xpath("//ref")[21])
    assert "76.1 (54/71) 68.5 (37/54) 72.8 (91/125)" in body(1500)
    # Manual transcriptions of Fig 3 diagonals by class and displayed fold AUCs.
    assert (
        sum([10, 10, 10, 12, 12]) == 54
        and sum([8, 5, 10, 8, 6]) == 37
        and 54 + 37 == 91
    )
    legends = [
        [859, 610, 825, 792, 753],
        [827, 656, 825, 792, 787],
        [821, 649, 812, 826, 827],
        [808, 662, 851, 819, 773],
        [801, 630, 851, 868, 867],
    ]
    assert [sum(a) / 5000 for a in legends] == [0.7678, 0.7774, 0.7870, 0.7826, 0.8034]
    weights = [156, 154, 154, 144, 150]
    assert [
        round(
            sum(x * w for x, w in zip(a, weights, strict=True)) / sum(weights) / 1000, 3
        )
        for a in legends
    ] == [0.768, 0.777, 0.786, 0.782, 0.802]
    components = [
        [763, 636, 773, 799, 867],
        [837, 477, 909, 892, 623],
        [756, 597, 769, 806, 840],
        [696, 627, 799, 812, 740],
        [750, 643, 812, 812, 750],
    ]
    assert [sum(a) / 5000 for a in components] == [
        0.7676,
        0.7476,
        0.7536,
        0.7348,
        0.7534,
    ]
    assert "0.774" in body(1500)
    assert "Cases 2, 5, and 7" in body(2100) and "10.1007/s00428-025-04177-4" in body(
        2100
    )
    row = table(trees[1985], 2)[-7:]
    assert row[0][1].lower() == emc and "ZC3H7Bex12::BCORex7" in row[0][-1]
    assert all("ZC3H7Bex10::BCORex6" in row[i - 1][-1] for i in [2, 4, 5, 7])
    assert "ZC3H7A" in row[5][-1]
    print(
        "Verified source bytes, direct identities, display inventories, selected counts, estimates and correction scope."
    )


if __name__ == "__main__":
    ledger()
    if len(sys.argv) > 1:
        compare(Path(sys.argv[1]))
