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
BASE = "32661b3a2ecf9bf1fe97384488b20514b1367b76"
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
    assert len(dossiers) == len(checks) == 19 and former.isdisjoint(checks)
    assert len(ev) == len({x["id"] for x in ev}) == 236
    assert Counter(q["decision"] for q in dossiers) == {
        "Excluded": 2,
        "Complete": 1,
        "Complete with limitations": 2,
        "Blocked": 8,
        "Targeted": 6,
    }
    cov = rows("coverage.csv")
    assert len(cov) == 114
    assert Counter(x["status"] for x in ev) == {
        "compatible": 118,
        "conditional": 51,
        "unresolved": 39,
        "conflict_as_printed": 28,
    }
    direct = [
        x
        for x in ev
        if x["status"] == "conflict_as_printed"
        and x["stream"] in {"primary", "secondary"}
    ]
    assert [(x["record"], x["root"]) for x in direct] == [
        ("PMID:37265425", "res46-1491-model-affinity")
    ]
    assert (
        next(q for q in dossiers if q["record"] == direct[0]["record"])["eligibility"]
        == "Eligible"
    )
    for item in [6, 109, 120]:
        roots = {x["root"] for x in ev if x["id"].startswith(f"res46-{item:02}-")}
        if item == 6:
            assert {"thorax-horizon", "thorax-unit", "thorax-last"} <= roots
        if item == 109:
            assert "revisitsurg-10" in roots
        if item == 120:
            assert "liu-spinal-site" in roots
    assert {x["root"] for x in ev if x["record"] == "PMID:38037319"} == {
        x["root"] for x in ev if x["record"] == "PMID:39026440"
    }
    roster = rows("screen/roster.csv")
    screened = {q["record"] for q in rows("screen/challenge.csv")}
    assert len(roster) == len(screened) == 11 and screened.isdisjoint(before)
    assert (
        screened
        == {r["record"] for r in roster}
        == {r["record"] for r in rows("screen/decisions.csv")}
    )
    assert len(screened & checks.keys()) == 2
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
            if task == "extra":
                assert q["item"] == "2407"
                continue
            assert task in ids | {"screen", "report"}
            tasks["check" if task in ids else task] += 1
    assert tasks == {"check": 130, "screen": 11, "report": 5}
    print(
        "19 report decisions, 114 coverage rows, 236 checks, 146 routed tasks, 23 earlier records retired."
    )


def files(scratch):
    result = {}
    ledger = rows("sources.csv")
    assert len(ledger) == 110 and len({q["url"] for q in ledger}) == 109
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
    assert len(result) == 110
    return result


def words(e):
    return " ".join(" ".join(e.itertext()).split())


def table(tree, number):
    return [
        [words(cell) for cell in tr]
        for tr in tree.xpath("//table-wrap")[number - 1].xpath(".//tbody/tr")
    ]


def lung_figure(pdf):
    """Recheck the native bitmap, not an estimated count of events."""
    import tempfile

    import numpy as np
    from PIL import Image

    with tempfile.TemporaryDirectory() as name:
        stem = Path(name) / "fig"
        subprocess.run(["pdfimages", "-png", str(pdf), str(stem)], check=True)
        with Image.open(Path(name) / "fig-000.png") as src:
            img = np.array(src.convert("RGB"), int)
    assert img.shape == (1147, 1328, 3)
    green = img[:, :, 1] - img[:, :, [0, 2]].max(axis=2)
    for cutoff in [25, 30, 35]:
        columns = (green > cutoff).sum(axis=0) >= 9
        changes = np.diff(np.r_[0, columns, 0])
        spans = list(
            zip(
                np.flatnonzero(changes == 1),
                np.flatnonzero(changes == -1) - 1,
                strict=True,
            )
        )
        assert len(spans) == 29
        assert all(pair in spans for pair in [(308, 318), (535, 541), (658, 665)])
    estimates = [
        (971 - np.median(np.flatnonzero(green[:, x] > 30))) / (971 - 108)
        for x in [655, 670, 885, 900]
    ]
    assert all(0.29 < p < 0.37 for p in estimates[:2]) and all(
        0.16 < p < 0.24 for p in estimates[2:]
    )
    print(
        "Figure 1 approximate bracketing levels around months 60 and 90",
        [float(round(x, 3)) for x in estimates],
    )


def logrank(risk, sequence):
    """Illustrative untied event order from appendix Fig 1. Uppercase event, lowercase censor."""
    import numpy as np
    from scipy.stats import chi2

    r = np.array(risk, dtype=float)
    v = np.zeros((len(r), len(r)))
    score = np.zeros_like(r)
    for letter in sequence:
        i = ord(letter.upper()) - ord("A")
        assert r[i] > 0
        proportions = r / r.sum()
        if letter.isupper():
            v += np.diag(proportions) - np.outer(proportions, proportions)
            score[i] += 1
            score -= proportions
        r[i] -= 1
    stat = score @ np.linalg.pinv(v) @ score
    return stat, chi2.sf(stat, len(r) - 1)


def compare(scratch):
    import json
    import re
    from itertools import product
    from statistics import mean, median

    from lxml import etree as et
    from scipy.stats import chi2

    raw = files(scratch)
    reports = {int(x["item"]): x["record"] for x in rows("decisions.csv")}
    xml = {}
    for x in rows("sources.csv"):
        n = int(x["item"])
        file = raw[n, x["file"]]
        if x["use"] == "Original":
            xml[n] = et.parse(file)
            assert (
                "PMID:"
                + xml[n].findtext('.//article-meta/article-id[@pub-id-type="pmid"]')
                == reports[n]
            )
            assert words(xml[n].find(".//body"))
        if x["file"].lower().endswith((".docx", ".xlsm")):
            with ZipFile(file) as z:
                assert z.testzip() is None
        if x["file"].lower().endswith((".jpg", ".jpeg")):
            assert file.read_bytes()[:2] == b"\xff\xd8"
        if x["file"].lower().endswith((".pdf", "pdf")) or x["file"] == "PAZsup":
            assert file.read_bytes().startswith(b"%PDF")
    assert len(xml) == 15
    lung_figure(raw[6, "2954738pdf"])
    # Distinct reports of skeletal spread, and a different diagnosis in the third citation.
    assert [
        e.findtext('.//pub-id[@pub-id-type="pmid"]')
        for e in xml[485].xpath("//ref")[14:17]
    ] == ["10982652", "17437101", "16041184"]
    found = {
        e.findtext("MedlineCitation/PMID"): words(e.find(".//Abstract")).lower()
        for e in et.parse(raw[581, "refs.xml"]).xpath("//PubmedArticle[.//Abstract]")
    }
    for pmid in ["10982652", "17437101"]:
        assert "myxoid" in found[pmid] and (
            "skeletal" in found[pmid] or "bone" in found[pmid]
        )
    assert "clear cell" in found["16041184"]
    assert et.HTML(raw[581, "pmc.html"].read_bytes()).xpath(
        '//meta[@name="citation_pmid"]/@content'
    ) == ["24981001"]
    assert (24 + 19 + 10, 17 + 17 + 14 + 9 + 9 + 8 + 5 + 5, 38 + 95) == (53, 84, 133)
    # Recover the published legend order. Visual modality checks remain manual.
    assert all(
        words(e).startswith(s)
        for e, s in zip(
            xml[120].xpath("//fig/caption"),
            [
                "Three-dimensional CT",
                "Unenhanced MRI",
                "Microscopic examination",
                "The 5-year",
            ],
            strict=True,
        )
    )
    assert len([k for k in raw if k[0] == 120 and k[1].endswith(".jpg")]) == 4
    assert raw[120, "pdf11969337"].read_bytes().startswith(b"%PDF")
    # Table 1 of the thigh series and conditional Table 2 reconstruction.
    t = table(xml[1586], 1)
    for label in ["Enneking", "AJCC"]:
        i = next(j for j, row in enumerate(t) if row[0].startswith(label))
        assert [sum(int(row[j]) for row in t[i + 1 : i + 6]) for j in range(1, 6)] == [
            29,
            12,
            28,
            13,
            41,
        ]
        assert t[i + 6][1:] == ["29", "12", "28", "13", "41"]
    assert any("0.734" in r for r in table(xml[1586], 2))
    sizes = (16, 13, 7, 2, 3)
    for events in (13, 28):
        p = events / sum(sizes)
        solutions = []
        for a in product(*(range(x + 1) for x in sizes)):
            if sum(a) != events:
                continue
            stat = sum((x - n * p) ** 2 / (n * p * (1 - p)) for x, n in zip(a, sizes))
            if round(chi2.sf(stat, 4), 3) == 0.734:
                solutions.append(a)
        assert solutions == ([(5, 5, 2, 1, 0)] if events == 13 else [(11, 8, 5, 1, 3)])

    # Shared recommendation, 17 tables and the ordered identifiers, including missing entries.
    def guideline(n):
        doc = xml[n]
        texts = [
            words(p)
            for p in doc.xpath("//body//p")
            if "extraskeletal myxoid" in words(p).lower()
        ]
        refs = [
            tuple(
                r.findtext(f'.//pub-id[@pub-id-type="{key}"]')
                for key in ["pmid", "doi"]
            )
            for r in doc.xpath("//ref")
        ]
        assert (
            len(texts) == 1
            and len(refs) == 244
            and len(doc.xpath("//table-wrap")) == 17
        )
        assert refs[23][0] == "35705558" and refs[183][0] == "32208957"
        assert any(
            "~65 in chondrosarcoma" in words(r)
            for r in doc.xpath("//table-wrap")[16].xpath(".//tr")
        )
        return re.sub("[^a-z0-9]", "", texts[0].lower()), refs

    assert guideline(1577) == guideline(1716)
    # DR5 binding Kd in pM and cytotoxic EC50 ratios from Fig 2, different endpoints.
    assert "within four-fold" in words(xml[1491].find(".//body"))
    assert [round(5620 / a, 1) for a in (64, 41)] == [87.8, 137.1]
    assert 160 / 41 < 4 and [
        round(1798 / 311, 2),
        round(311 / 3.3, 1),
        round(3.3 / 0.52, 2),
    ] == [5.78, 94.2, 6.35]
    assert any(
        "Extraskeletal myxoid" in r[0] and r[1:] == ["1 (4.3)", "0", "1 (3.0)"]
        for r in table(xml[1491], 1)
    )
    assert "GMI, 0.03" in words(xml[1491].xpath("//fig")[3])
    g = [
        0.23,
        0.26,
        0.37,
        0.54,
        0.63,
        0.70,
        0.76,
        0.82,
        0.84,
        0.87,
        1,
        1.13,
        1.17,
        1.27,
        1.47,
        1.77,
        2.44,
        2.57,
        3.93,
        4.68,
        5.56,
        9.87,
    ]
    assert (median(g), median(g + [0.03])) == (1.065, 1)
    assert [round(mean(q), 3) for q in [g, g + [0.03]]] == [1.949, 1.866]
    assert [sum(x > b for x in g + [0.03]) for b in [1, 1.33, 1.5]] == [11, 8, 7]
    before = json.loads(raw[2410, "NCT03715933"].read_bytes())
    current = json.loads(raw[1491, "NCT03715933.json"].read_bytes())
    for d in [before, current]:
        assert (
            d["protocolSection"]["identificationModule"]["nctId"] == "NCT03715933"
            and not d["hasResults"]
        )
        del d["derivedSection"]["miscInfoModule"]["versionHolder"]
    assert current == before
    assert "reCAPTCHA" in et.HTML(raw[2410, "history"].read_bytes()).findtext(
        ".//title"
    )
    assert (
        "extraskeletal myxoid"
        in json.loads(raw[1491, "NCT04950075"].read_bytes())["protocolSection"][
            "eligibilityModule"
        ]["eligibilityCriteria"]
    )
    # Last observations after the final event are all censors and cannot change the test.
    a = logrank([4, 16, 2], "CCBBBBBBBBaaaBbB")
    b = [
        logrank([4, 18], "B" * (2 + i) + "aaa" + "B" * (9 - i) + "bB")[1]
        for i in (7, 8, 9)
    ]
    c = logrank([12, 10], "BBBBBBBBAAaaaBaA")
    assert round(a[0], 3) == 29.565 and a[1] < 0.001
    assert [round(z, 5) for z in b] == [0.08049, 0.06576, 0.05260]
    assert round(c[0], 3) == 13.735 and c[1] < 0.001
    print(
        "110 files verified. Illustrative PFS tests by response, regrouping sensitivity and shrinkage",
        a,
        b,
        c,
    )


if __name__ == "__main__":
    ledger()
    if len(sys.argv) > 1:
        compare(Path(sys.argv[1]))
