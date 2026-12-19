"""Recheck the packet ledger. Optionally supply the public-file scratch root for source tests."""

import csv
import hashlib
import io
import itertools
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "645bba08f3f75cdf69d1a32ddf81133a24d8ba09"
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

    assert len(dossiers) == len(checks) == 14 and former.isdisjoint(checks)
    assert len(ev) == len({r["id"] for r in ev}) == 166
    assert Counter(q["decision"] for q in dossiers) == dict(
        Excluded=1,
        Complete=1,
        Blocked=8,
        Targeted=3,
        **{"Complete with limitations": 1},
    )
    cov = rows("coverage.csv")
    assert len(cov) == 84
    assert Counter(r["status"] for r in ev) == {
        "compatible": 82,
        "conditional": 48,
        "unresolved": 17,
        "conflict_as_printed": 19,
    }
    direct = [
        q
        for q in ev
        if q["status"] == "conflict_as_printed"
        and q["stream"] in {"primary", "secondary"}
    ]
    assert len(direct) == 3 and {q["record"] for q in direct} == {"PMID:31331701"}
    assert {q["root"] for q in direct} == {
        "sites47-2301-paz-" + k for k in ("tail", "kdr", "regulator")
    }
    assert (
        next(x for x in dossiers if x["record"] == "PMID:31331701")["eligibility"]
        == "Eligible"
    )
    roster = rows("screen/roster.csv")
    screened = {q["record"] for q in rows("screen/challenge.csv")}
    assert len(roster) == len(screened) == 5 and screened.isdisjoint(before)
    assert (
        screened
        == {r["record"] for r in roster}
        == {r["record"] for r in rows("screen/decisions.csv")}
    )
    assert len(screened & checks.keys()) == 1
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
    assert tasks == {"check": 93, "screen": 5, "report": 3}
    print(
        "14 report decisions, 84 coverage rows, 166 checks, 101 routed tasks, 23 earlier records retired."
    )


def files(scratch):
    result = {}
    ledger = rows("sources.csv")
    assert len(ledger) == 96 and len({q["url"] for q in ledger}) == 96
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
    assert len(result) == 88
    return result


def words(e):
    node = e.getroot() if hasattr(e, "getroot") else e
    return " ".join(" ".join(node.itertext()).split())


def table(tree, number):
    return [
        [words(cell) for cell in tr]
        for tr in tree.xpath("//table-wrap")[number - 1].xpath(".//tbody/tr")
    ]


def logrank(sizes, order):
    """Sensitivity only. Untied visible event order, a/b indicate censoring in group 0/1."""
    import numpy as np
    from scipy.stats import chi2

    risk = np.array(sizes)
    score = np.zeros(len(risk))
    covariance = np.zeros((len(risk), len(risk)))
    for token in order:
        group = int(token) if token.isdigit() else "ab".index(token)
        if token.isdigit():
            p = risk / risk.sum()
            score -= p
            score[group] += 1
            covariance += np.diag(p) - np.outer(p, p)
        risk[group] -= 1
        assert risk.min() >= 0
    return chi2.sf(score @ np.linalg.pinv(covariance) @ score, len(sizes) - 1)


def trial(pdf):
    import numpy as np
    from PIL import Image

    z = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True)
    panel = z.split("Supplementary Figures")[1].split("Supplementary figure 2")[0]
    rows = re.findall(r"(\d+)\s*\((\d+)\)", panel)
    assert len(rows) == 35
    arr = np.array(rows, int).reshape(7, 5, 2)
    # Consecutive exits are events or censorings, no delayed entry assumed.
    risk = arr[:, :, 0]
    cens = arr[:, 1:, 1]
    events = risk[:, :-1] - risk[:, 1:] - cens
    assert events.tolist() == [
        [0, 0, 0, 0],
        [3, 6, 1, 0],
        [2, 0, 0, 0],
        [0, 2, 1, 0],
        [5, 4, 0, 0],
        [4, 6, 0, 1],
        [2, 0, 1, 0],
    ]
    assert [
        risk[sl].sum(axis=0).tolist() for sl in (slice(3), slice(3, 5), slice(5, 7))
    ] == [[22, 17, 8, 2, 1]] * 2 + [[23, 17, 8, 2, 1]]
    assert list(cens[[1, 4, 5], -1]) == [1, 1, 0]
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            [
                "pdfimages",
                "-f",
                "6",
                "-l",
                "6",
                "-png",
                str(pdf),
                str(Path(tmp) / "curve"),
            ],
            check=True,
        )
        im = np.array(Image.open(Path(tmp) / "curve-020.png").convert("RGB"), int)
    assert im.shape == (504, 629, 3)
    # Independently read axes in original image. Mask the green curve and tick.
    green = (im[:, :, 1] - im[:, :, 0] > 60) & (im[:, :, 1] - im[:, :, 2] > 40)
    ys, xs = np.nonzero(green)
    assert np.all(green[232:237, 427:538].any(axis=0))
    assert abs((425 - np.median(ys[(xs >= 427) & (xs <= 537)])) / 396 - 0.48125) < 0.006
    ticks = np.where(green[229:240, 427:538].sum(axis=0) > 4)[0] + 427
    assert len(ticks) > 0 and 31 < (ticks.mean() - 92.5) * 40 / 445 < 32
    # The displayed panels permit this order. Exact times, ties and tests are unknown.
    pa = logrank([4, 16, 2], "2211111111aaa1b1")
    pb = logrank([12, 10], "1111111100aaa1a0")
    order = "00110000000aaa0a1"
    pc = logrank([20, 3], order)
    assert pa < 0.001 and pb < 0.001 and round(pc, 3) == 0.085
    assert pc == logrank([20, 3], order + "aaaa0")
    print(
        "PFS risk counts, censor mark near month 31 and flat tail verified. Illustrative P values",
        pa,
        pb,
        pc,
    )

    def expression(part):
        lines = [v.split() for v in part.splitlines() if "E-" in v or "E+" in v]
        d = {k: (float(fc), float(p), float(adj)) for k, _, fc, p, adj in lines}
        assert len(lines) == len(d) == 200 and all(
            0 <= p <= f <= 1 for _, p, f in d.values()
        )
        return d

    a = expression(z.split("2-1 Top")[1].split("2-2:")[0])
    b = expression(z.split("2-7 Top")[1].split("Supplementary Table 3:")[0])
    common = a.keys() & b.keys()
    assert len(common) == 65 and all(a[k][0] * b[k][0] > 0 for k in common)
    assert sum(max(a[k][-1], b[k][-1]) < 0.05 for k in common) == 12
    assert [
        (sum(v[0] > 0 for v in d.values()), sum(v[-1] < 0.05 for v in d.values()))
        for d in [a, b]
    ] == [(156, 75), (142, 24)]
    g = z.split("2-4:")[1].split("2-5:")[0]
    marks = [line for line in g.splitlines() if " x" in line and "E" in line]
    assert (
        len(marks),
        sum(line[59] == "x" for line in marks),
        sum("x" in line[65:] for line in marks),
    ) == (52, 46, 37)
    assert re.search(r"KDR\s+2\.1\s+5\.74E-02", g)
    # Fig 2C is a separate visual transcription. Allow for rounding intervals.
    assert (
        0.0574 - 0.00005 > 0.056 + 0.0005
        and round((119 + 15 + 49 + 52 + 40) / (13 + 34 + 28 + 20 + 36), 1) == 2.1
    )
    regs = z.split("2-6: Top 10 IPA predicted upstream regulators")[1].split("2-7 Top")[
        0
    ]
    scores = re.findall(r"Activated\s+([\d.]+)", regs)
    assert (
        len(scores) == 20
        and scores[0] == "4.9"
        and scores[9:11] == ["2.8", "2.8"]
        and scores[-1] == "2.5"
    )
    print(
        "Expression lists, annotations, KDR precision and 20 regulator rows verified."
    )


def clinical(cache):
    import numpy as np
    from lxml import etree as et
    from scipy.stats import pearsonr, rankdata, spearmanr

    def article(n):
        return et.parse(
            str(
                next(
                    cache[int(r["item"]), r["file"]]
                    for r in rows("sources.csv")
                    if r["use"] == "Original" and int(r["item"]) == n
                )
            )
        )

    for (_, name), f in cache.items():
        if name.endswith((".docx", ".pptx")):
            with ZipFile(f) as archive:
                assert archive.testzip() is None
    t = table(article(2252), 2)
    a = np.array([[float(k) if k != "NA" else np.nan for k in r[1:]] for r in t]).T
    grade, size, fdg, ratio, hif, caix, plod, _mt = a
    assert a.shape == (8, 5) and np.isnan(fdg[3]) and np.isnan(plod[4])
    for m, value in [(hif, 0.080), (caix, 0.816), (plod, 0.251), (fdg, 0.994)]:
        ok = np.isfinite(m)
        assert ok.sum() == 4 and round(pearsonr(m[ok], ratio[ok]).statistic, 3) == value
    assert np.allclose(
        np.nanmean(a[4:], axis=1), [109.485, 30.90, 39.0225, 105.19], atol=0.005
    )
    assert round(pearsonr(size[:4], plod[:4]).pvalue, 4) == 0.0038
    rho, p = spearmanr(grade, ratio)
    permutations = set(itertools.permutations(grade))
    extreme = sum(
        abs(np.corrcoef(rankdata(x), rankdata(ratio))[0, 1]) >= abs(rho) - 1e-10
        for x in permutations
    )
    assert 0.040 < p < 0.041 and (extreme, len(permutations)) == (2, 20)
    rec = json.loads(cache[2252, "registry.json"].read_text())
    protocol = rec["protocolSection"]
    assert (
        not rec["hasResults"]
        and protocol["identificationModule"]["nctId"] == "NCT03730077"
    )
    assert protocol["designModule"]["phases"] == ["PHASE1"] and protocol[
        "designModule"
    ]["enrollmentInfo"] == {"count": 5, "type": "ACTUAL"}
    dates = protocol["statusModule"]
    assert (
        dates["studyFirstPostDateStruct"]["date"] == "2018-11-05"
        and dates["startDateStruct"]["date"] == "2019-02-01"
    )
    cited = article(2095).xpath('//ref[@id="jso70194-bib-0038"]')[0]
    record = json.loads((HERE / "linked_sources.json").read_text(encoding="utf-8"))[
        "23391538"
    ]
    assert record["title"] == words(cited.find(".//article-title"))
    assert all(record[x.get("pub-id-type")] == x.text for x in cited.xpath(".//pub-id"))
    assert (
        record["parent"]["sha256"]
        == hashlib.sha256(cache[2095, "PMC12989194"].read_bytes()).hexdigest()
    )
    series = table(article(2095), 2)
    assert len(series) == 31
    for author, total in [("Arikawa", 35), ("Tsukushi", 25)]:
        hist = next(q[3] for q in series if q[0].startswith(author))
        assert "Extraskeletal myxoid chondrosarcoma 1" in hist
        assert sum(map(int, re.findall(r" (\d+) \(", hist))) == total
    cd = article(361)
    legend = words(cd.xpath("//fig/caption")[1])
    assert "low expression levels of CD155 mRNA was significantly reduced" in legend
    assert "Low expression 19 88.4" in words(cd) and "High expression 24 55.9" in words(
        cd
    )
    # Every possible positive KM product at n=6. Tied deaths telescope.
    from fractions import Fraction

    levels = {Fraction(1)}
    for r in range(2, 7):
        levels |= {v * Fraction(r - 1, r) for v in levels}
    possible = {round(100 * float(v), 1) for v in levels}
    assert 66.7 in possible and possible.isdisjoint({67.4, 54.8})
    for j, pct in enumerate([66.7, 67.4, 54.8], 2):
        assert any(q[:3] == ["Superficial", "6", str(pct)] for q in table(cd, j))
    assert "Myxoid chondrosarcoma 1" in words(article(4))
    assert (
        "It is unclear whether this was an extraskeletal myxoid chondrosarcoma or a chondrosarcoma of bone"
        in words(article(576))
    )
    assert (
        "usefulness of brachytherapy in controlling metastatic extra-skeletal myxoid"
        in words(article(1487))
    )
    assert "only modest benefit" in words(article(1259))
    assert (
        "17% of extra-skeletal myxoid" in words(article(1250))
        and round(100 * 4 / 24) == 17
    )
    print(
        "PET pairs, 2/20 permutation check, surgery rows, CD155 estimates and clinical citations verified."
    )


if __name__ == "__main__":
    ledger()
    if len(sys.argv) > 1:
        sources = files(Path(sys.argv[1]))
        trial(sources[1259, "PAZsup"])
        clinical(sources)
