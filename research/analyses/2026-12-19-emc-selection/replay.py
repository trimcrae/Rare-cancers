"""Recheck the packet ledger. Optionally supply the public-file scratch root for source tests."""

import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "658f9bd09b4a271c50c3b1f8ba799d4b73a53679"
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
    assert len(ev) == len({x["id"] for x in ev}) == 251
    assert Counter(q["decision"] for q in dossiers) == {
        "Complete with limitations": 5,
        "Blocked": 6,
        "Targeted": 4,
    }
    cov = rows("coverage.csv")
    assert len(cov) == 90
    assert Counter(x["status"] for x in ev) == {
        "compatible": 131,
        "conditional": 43,
        "unresolved": 21,
        "conflict_as_printed": 56,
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
        assert int(q["new_checks"]) == int(q["checks"]) == len(ids)
        if k in before:
            assert (
                before[k]["checks"] == "0"
                and before[k]["tier"] == "Unassigned"
                and before[k]["paired"] == "Yes"
            )
            assert q["tier"] == "Tier 1"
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
    assert tasks == {"check": 134, "screen": 4, "report": 6}
    print(
        "15 report decisions, 90 coverage rows, 251 checks, 144 routed tasks, 23 earlier records retired."
    )


def files(scratch):
    result = {}
    ledger = rows("sources.csv")
    assert len(ledger) == len({q["url"] for q in ledger}) == 80
    for r in ledger:
        if r["status"] != "200":
            assert not r["sha256"] and not r["storage"]
            continue
        f = scratch / r["storage"]
        assert f.stat().st_size == int(r["size"])
        assert hashlib.sha256(f.read_bytes()).hexdigest() == r["sha256"]
        key = (int(r["item"]), r["file"])
        assert key not in result
        result[key] = f
    assert len(result) == 75
    return result


def words(e):
    return " ".join(" ".join(e.itertext()).split())


def table(tree, number):
    return [
        [words(cell) for cell in tr]
        for tr in tree.xpath("//table-wrap")[number - 1].xpath(".//tbody/tr")
    ]


def matrix(pred, truth):
    pairs = list(zip(pred, truth, strict=True))
    return tuple(
        pairs.count(k)
        for k in [(True, True), (False, True), (True, False), (False, False)]
    )


def margins(current, earlier):
    from statistics import stdev

    t = table(current, 2)
    assert len(t) == 51
    assert [r[0] for r in t] == list(map(str, range(1, 52)))
    assert t[42][5].lower() == "extraskeletal myxoid chondrosarcoma"
    assert t[42][6:] == ["Negative", "Negative", "19.00", "3.28"]
    y = [r[6] == "Positive" for r in t]
    old_rule = [float(r[8]) >= 77 for r in t]
    ratios = [float(r[9]) for r in t]
    new_rule = [v >= 1.67 for v in ratios]
    assert matrix(old_rule, y) == (1, 14, 2, 34)
    assert matrix(new_rule, y) == (14, 1, 21, 15)
    assert matrix([r[7] == "Positive" for r in t], y) == (3, 12, 4, 32)
    changes = Counter(
        (a == v, b == v) for a, b, v in zip(old_rule, new_rule, y, strict=True)
    )
    assert changes == {
        (True, True): 14,
        (False, False): 1,
        (True, False): 21,
        (False, True): 15,
    }
    assert round(stdev(ratios), 5) == 0.54501
    # Rank statistic with half weight for a tie and the in-sample Youden maximum.
    pos = [v for v, b in zip(ratios, y, strict=True) if b]
    neg = [v for v, b in zip(ratios, y, strict=True) if not b]
    assert sum((u > v) + 0.5 * (u == v) for u in pos for v in neg) == 362
    assert max(
        (round(sum(u >= z for u in pos) / 15 + sum(v < z for v in neg) / 36 - 1, 5), z)
        for z in ratios
    ) == (0.35, 1.67)
    e = table(earlier, 3)
    assert len(e) == 18
    surgeon, icg, pathology = ([r[k] == "Positive" for r in e] for k in (2, 3, 4))
    assert matrix(icg, pathology) == (2, 7, 1, 8)
    assert matrix(surgeon, pathology) == (2, 7, 2, 7)
    assert sum(u == v for u, v in zip(surgeon, icg, strict=True)) == 11
    print(
        "Margin accuracy 35/51 to 29/51. Paired changes 15 gains, 21 losses. Earlier ICG 10/18."
    )


def compare(f):
    from lxml import etree as ET
    from scipy.stats import chi2_contingency

    origin = {
        int(r["item"]): ET.parse(f[int(r["item"]), r["file"]])
        for r in rows("sources.csv")
        if r["use"] == "Original"
    }
    assert len(origin) == 11
    by_item = {int(r["item"]): r["record"] for r in rows("decisions.csv")}
    for n, t in origin.items():
        assert (
            "PMID:" + t.findtext('.//article-meta/article-id[@pub-id-type="pmid"]')
            == by_item[n]
        )
    margins(origin[11], ET.parse(f[11, "PMC9913765.xml"]))
    pet = dict(r for r in table(origin[2], 1) if len(r) == 2)
    assert pet["Extraskeletal myxoid chondrosarcoma (1)"] == "5.6"
    assert pet["Extraskeletal chondrosarcoma (1)"] == "1.9"
    gould = words(
        ET.parse(f[2, "refs.xml"]).xpath(
            '//PubmedArticle[MedlineCitation/PMID="11180735"]//Abstract'
        )[0]
    )
    assert "96.8%" in gould and "77.8%" in gould and "1 cm" in gould
    assert "specificity (96.8%)" in words(origin[2].find(".//body"))
    label = "Extraskeletal myxoid chondrosarcoma"
    for n, i, expected in [
        (3, 1, ["1", "0"]),
        (4, 2, ["1", "0 /1", "—", "0 /1", "—"]),
        (6, 1, ["1"]),
        (7, 1, ["1"]),
        (8, 1, ["1", "0.4"]),
        (9, 2, ["1", "1.1"]),
        (10, 1, ["0", "1"]),
    ]:
        assert [r[1:] for r in table(origin[n], i) if r[0] == label] == [expected], n
    assert [r[5:9] for r in table(origin[5], 1) if "EMC" in r] == [
        ["Primary", "Res", "Chemo", "80%"]
    ]
    for n, last in [(6, 2017), (7, 2018)]:
        body = words(origin[n].find(".//body"))
        assert "2652" in body and "Akita" in body and "2004 and " + str(last) in body
    counts = [int(float(r[1])) for r in table(origin[8], 1)[-5:]]
    assert sum(counts) == 237 and sum(i * v for i, v in enumerate(counts, 1)) == 427
    for yes, stat in [(21, 67.874), (61, 26.209)]:
        assert round(chi2_contingency([[90, 13], [yes, 22], [227, 14]])[0], 3) == stat
    assert sum(int(r[1]) for r in table(origin[9], 2)) == 73
    totals = dict(r for r in table(origin[9], 1) if len(r) == 2)
    assert totals["Distant metastasis"] == "38(39.7)" and totals["lung"] == "31(83.7)"
    assert round(3100 / 38, 1) == 81.6
    with ZipFile(f[9, "supp.zip"]) as z:
        assert len(z.namelist()) == 6 and all(
            k.endswith((".gif", ".jpg")) for k in z.namelist()
        )
    ulna = words(origin[12].find(".//body"))
    assert (
        "compartment syndrome" in ulna
        and "24 months" in ulna
        and "plain x-rays" in ulna
    )
    infection = ET.parse(f[3, "PMC5679626.xml"])
    assert table(infection, 2)[-1] == ["Total", "844", "27 (3.2%)"]
    parts = [
        tuple(map(int, re.search(r"(\d+)/(\d+)", " ".join(r)).groups()))
        for i in (3, 4)
        for r in table(infection, i)
    ]
    assert len(parts) == 22
    assert all(
        (a + c, b + d) == (26, 844)
        for (a, b), (c, d) in zip(parts[::2], parts[1::2], strict=True)
    )
    for n, key, count, kind in [
        (11, "NCT04719156", 110, "ESTIMATED"),
        (10, "NCT04071704", 654, "ACTUAL"),
    ]:
        reg = json.loads(f[n, key + ".json"].read_bytes())
        assert not reg["hasResults"]
        mod = reg["protocolSection"]
        assert mod["identificationModule"]["nctId"] == key
        extract = json.loads((HERE / "registry_extracts.json").read_text())[key]
        assert (
            extract["sha256"]
            == hashlib.sha256(f[n, key + ".json"].read_bytes()).hexdigest()
        )
        assert extract["hasResults"] == reg["hasResults"]
        assert all(
            mod[name] == value for name, value in extract["protocolSection"].items()
        )
        assert mod["designModule"]["enrollmentInfo"] == {"count": count, "type": kind}
    print(
        "75 public files verified. Case rows, paired classifications, denominators, access gaps and registry checks passed."
    )


if __name__ == "__main__":
    ledger()
    if len(sys.argv) > 1:
        compare(files(Path(sys.argv[1])))
