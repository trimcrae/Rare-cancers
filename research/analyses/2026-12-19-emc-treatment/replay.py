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

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "2385fa8a12e7f659ebfe571730668f804534bb63"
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

    assert len(dossiers) == len(checks) == 13 and former.isdisjoint(checks)
    assert len(ev) == len({e["id"] for e in ev}) == 144
    assert Counter(q["decision"] for q in dossiers) == {
        "Complete with limitations": 2,
        "Blocked": 5,
        "Targeted": 5,
        "Excluded": 1,
    }
    cov = rows("coverage.csv")
    assert len(cov) == 78
    assert Counter(r["status"] for r in ev) == {
        "compatible": 55,
        "conditional": 45,
        "unresolved": 21,
        "conflict_as_printed": 23,
    }
    direct = [
        q
        for q in ev
        if q["status"] == "conflict_as_printed"
        and q["stream"] in {"primary", "secondary"}
    ]
    assert [(q["root"], q["record"]) for q in direct] == [
        ("tx48-3003-giner-nra43", "ABS:PMC9379246:OFP-04-002")
    ]
    assert {q["record"] for q in dossiers if q["eligibility"] == "Eligible"} >= {
        r["record"] for r in direct
    }
    roster = rows("screen/roster.csv")
    screened = {q["record"] for q in rows("screen/challenge.csv")}
    assert len(roster) == len(screened) == 6 and screened.isdisjoint(before)
    assert (
        screened
        == {r["record"] for r in roster}
        == {r["record"] for r in rows("screen/decisions.csv")}
        == {r["record"] for r in rows("meetings.csv")}
    )
    assert screened <= checks.keys()
    assert not {r["container"] for r in rows("meetings.csv")} & checks.keys()
    tasks = Counter(screen=len(screened - checks.keys()))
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
            assert k in screened
        c = [x for x in cov if x["record"] == k]
        assert {x["area"] for x in c} == {
            "figures",
            "text",
            "tables",
            "results",
            "linked sources",
            "supplements",
        }
        if q["decision"] in {"Complete", "Complete with limitations"}:
            assert q["eligibility"] == "Eligible" and all(
                x["outcome"] != "Unresolved" for x in c
            )
        ch = checks[k]
        assert ch["reader"] != ch["independent_reader"] and ch["resolution"]
        for task in ch["routed"].split(" | "):
            assert task in ids | {"screen", "report"}
            tasks["check" if task in ids else task] += 1
    assert tasks == {"check": 95, "screen": 6, "report": 4}
    print(
        "13 report decisions, 78 coverage rows, 144 checks, 105 routed tasks, 23 earlier records retired."
    )


def files(scratch):
    result = {}
    ledger = rows("sources.csv")
    assert len(ledger) == 98 and len({q["url"] for q in ledger}) == 98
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
    assert len(result) == 98
    return result


def words(e):
    node = e.getroot() if hasattr(e, "getroot") else e
    return " ".join(" ".join(node.itertext()).split())


def table(tree, number):
    return [
        [words(cell) for cell in tr]
        for tr in tree.xpath("//table-wrap")[number - 1].xpath(".//tbody/tr")
    ]


def originals(scratch):
    from lxml import etree as ET

    paths = files(scratch)
    trees = {
        i: ET.parse(paths[i, k])
        for i, k in [
            (6, "PMC3193646"),
            (21, "PMC4977830"),
            (27, "PMC5837964"),
            (34, "PMC6473235"),
            (48, "PMC7590144"),
            (84, "PMC10820391"),
        ]
    }
    assert len(trees[6].xpath("//graphic")) == 20
    assert "four years" in words(trees[6]).lower() or "4 years" in words(trees[6])
    assert "seven patients achieved prolonged disease stabilization" in words(trees[27])
    jones = ET.parse(paths[27, "PMC5574947"])
    cohort = table(jones, 2)
    assert len(cohort) == 10 and len(jones.xpath("//table-wrap-foot")) == 2
    prolonged = {
        i
        for i, row in enumerate(cohort, 1)
        if row[3] == "Stable disease"
        and (float(row[4].lstrip(">")) > 6 or row[4] == ">6")
    }
    any_p = {i for i, row in enumerate(cohort, 1) if "Pazopanib" in row[1]}
    single = {i for i, row in enumerate(cohort, 1) if row[1] == "Pazopanib"}
    assert prolonged == {1, 5, 6, 7, 8, 9, 10} and prolonged - any_p == {5}
    assert cohort[4][1] == "Ramucirumab" and cohort[9][1] == "Pazopanib + sirolimus"
    assert (
        len(any_p),
        len(any_p & prolonged),
        len(single),
        len(single & prolonged),
    ) == (8, 6, 7, 5)
    katz = [r for r in table(trees[21], 1) if r[0].isdigit()]
    assert len(katz) == 9 and katz[-1][3:6] == ["47", "1", "0"]
    assert katz[-1][7:9] == ["SD", "PR"] and katz[2][9] == "800"
    assert [sum(r[7] in {"PR", "SD"} for r in katz[:m]) for m in (8, 9)] == [4, 5]
    study = json.loads(paths[27, "NCT02066285"].read_text())
    assert study["protocolSection"]["designModule"]["enrollmentInfo"] == {
        "count": 96,
        "type": "ACTUAL",
    }
    assert (
        36 + 34 + 26 == 96
        and round(400 / 22, 1) == 18.2
        and 4 + 16 + 2 == 12 + 10 == 22
    )
    assert "40 nM" in words(trees[48]) and "40 µM C968" in words(trees[48])
    assert all(
        "phase III study of mesenchymal chondrosarcoma" in words(trees[i])
        for i in [48, 84]
    )
    morioka = ET.parse(paths[48, "PMC4946242"])
    assert "phase 2 study" in words(morioka.find(".//article-title"))
    assert [r[3:6] for r in table(morioka, 2) if len(r) > 5 and r[1] == "EMCS"] == [
        ["13.0", "SD", "−1"],
        ["7.4", "SD", "−27"],
    ]
    seto = table(trees[34], 3)[:-1]
    by_type = {r[0]: [int(x.split()[0]) if x else 0 for x in r[1:]] for r in seto}
    assert len(by_type) == 23 and by_type["Chondrosarcoma"] == [0, 0, 3, 5, 8]
    assert [sum(v) for v in zip(*by_type.values(), strict=True)] == [1, 12, 34, 76, 123]
    downstream = next(
        r for r in table(ET.parse(paths[34, "PMC12955024"]), 4) if "Seto" in r[0]
    )
    assert by_type["UPS"][1] == 3 and "UPS" not in " ".join(downstream)
    assert all(str(round(n * 100 / 123, 1)) in downstream for n in (13, 47))
    assert round(4600 / 65, 1) == 70.8
    print(
        "Mixed-series rows, regimen counts, registry denominator, units and downstream treatment comparisons verified."
    )

    sources = {
        r["file"]: paths[int(r["item"]), r["file"]]
        for r in rows("sources.csv")
        if r["use"] == "Proceedings"
    }
    roster = {r["record"]: r for r in rows("screen/roster.csv")}
    used = set()
    body = {}
    for x in rows("meetings.csv"):
        v = x["file"]
        f = sources[v]
        assert hashlib.sha256(f.read_bytes()).hexdigest() == x["sha256"]
        ps = ET.parse(f).xpath("//body//p")
        i, j = int(x["start"]), int(x["end_exclusive"])
        parent = ps[i].getparent()
        assert parent[parent.index(ps[i]) : parent.index(ps[j])] == ps[i:j]
        assert not any(
            z.xpath(".//graphic|.//table|.//fig|.//supplementary-material")
            for z in ps[i:j]
        )
        assert words(ps[j]) == x["next_code"]
        new = {(v, u) for u in range(i, j)}
        assert not used & new
        used.update(new)
        parts = [words(t) for t in ps[i:j]]
        r = roster[x["record"]]
        assert parts[0] == x["code"] and parts[1] == r["title"]
        ab = "\n".join(parts[4:])
        assert (
            hashlib.sha256(f"{r['rank']}. {r['title']}\n{ab}\n".encode()).hexdigest()
            == r["digest"]
        )
        body[int(x["item"])] = ab
    assert (
        "gluteal" in body[3001] and "2,5 cm" in body[3001] and "grade 2" in body[3002]
    )
    assert "TAF-15-NR4A3" in body[3003] and "TAF15-NRA43" in body[3003]
    rates = [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)%", body[3003])]
    assert rates == [
        round(100 * x / 31, 1) for x in (31, 31, 30, 28, 28, 26, 25, 21, 18, 7, 7, 12)
    ]
    assert round(1516 / 29, 2) == 52.28 and round((1516 + 22 + 23) / 31) == 50
    assert (
        "8/10" in body[3004] and "only 4 cases" in body[3004] and "7/11" in body[3004]
    )
    assert 4 / 8 == 0.5 and 4 / 10 == 0.4 and 7 + 1 + 1 + 1 < 11
    assert "70%" in body[3005] and "13 extraskeletal" in body[3005]
    assert not any(69.5 <= 100 * k / 13 < 70.5 for k in range(14))
    groups = [
        (int(a), int(b), float(c.replace(",", ".")))
        for a, b, c in re.findall(r"(\d+)/(\d+) \(([\d,]+)%\)", body[3006])
    ]
    assert len(groups) == 6 and sum(k for k, _, _ in groups) == 11
    assert [
        (k, n, round(k * 100 / n, 1))
        for k, n, r in groups
        if round(k * 100 / n, 1) != r
    ] == [(2, 116, 1.7), (1, 34, 2.9), (1, 33, 3.0)]
    print(
        "98 file digests, 6 disjoint meeting texts and screen digests, marker rates and subgroup counts verified."
    )


if __name__ == "__main__":
    ledger()
    if len(sys.argv) == 2:
        originals(Path(sys.argv[1]))
