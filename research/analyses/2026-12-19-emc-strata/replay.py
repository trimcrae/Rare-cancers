"""Verify the source ledger and selected calculations. Never execute source code from a paper."""

import csv
import hashlib
import io
import json
import math
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import openpyxl
from lxml import etree as ET
from scipy.stats import binomtest, chi2_contingency, fisher_exact

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "b4815a8c88879cd34ada3cd27dd344e2b29b99f6"
TRACK = "research/emc-review-progress/progress.csv"


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ledger():
    old = subprocess.check_output(
        ["git", "show", BASE + ":" + TRACK], cwd=ROOT, text=True
    )
    before = {q["record"]: q for q in csv.DictReader(io.StringIO(old))}
    dossiers = rows("decisions.csv")
    ev = rows("evidence.csv")
    assert len(ev) == len({x["id"] for x in ev}) == 269
    check = {q["record"]: q for q in rows("challenge.csv")}
    cov = rows("coverage.csv")
    routed = [x for q in check.values() for x in q["routed"].split(" | ")]
    assert len(routed) == 154 and all(
        x == "report" or x in {y["id"] for y in ev} for x in routed
    )
    assert len(dossiers) == len(check) == 12 and len(cov) == 72
    assert Counter(q["decision"] for q in dossiers) == {
        "Complete with limitations": 6,
        "Blocked": 4,
        "Targeted": 2,
    }
    for q in dossiers:
        k = q["record"]
        assert before[k]["paired"] == "Yes" and before[k]["tier"] == q["prior_tier"]
        assert int(q["prior_checks"]) == int(before[k]["checks"])
        assert int(q["new_checks"]) == sum(x["record"] == k for x in ev)
        assert int(q["checks"]) == int(q["prior_checks"]) + int(q["new_checks"])
        assert {x["area"] for x in cov if x["record"] == k} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "results",
            "linked sources",
        }
        if q["decision"] == "Complete with limitations":
            assert q["eligibility"] == "Eligible" and not any(
                x["outcome"] == "Unresolved" and x["record"] == k for x in cov
            )
        assert check[k]["resolution"]
    assert {
        (q["record"], q["root"])
        for q in ev
        if q["status"] == "conflict_as_printed"
        and q["stream"] in {"primary", "secondary"}
    } == {("PMID:35484289", "st43-21-models-release")}
    return dossiers


def files(scratch):
    paths = {}
    bad = []
    for r in rows("sources.csv"):
        if r["status"] != "200":
            assert not r["sha256"] and not r["storage"]
            bad.append(r["file"])
            continue
        f = scratch / r["storage"]
        assert f.stat().st_size == int(r["size"])
        assert hashlib.sha256(f.read_bytes()).hexdigest() == r["sha256"], r["file"]
        key = (int(r["item"]), r["file"])
        assert key not in paths
        paths[key] = f
    assert set(bad) == {"article.html", "boye.html"} and len(paths) == 135
    return paths


def words(node):
    return " ".join(" ".join(node.itertext()).split())


def docx(path):
    with ZipFile(path) as z:
        tree = ET.fromstring(z.read("word/document.xml"))
    return [words(t) for t in tree.xpath('//*[local-name()="tr"]')]


def populations(f):
    for n, snippet in {
        0: "1 2 3",
        1: "15 12 20 11 58 0,220",
        7: "4.5 1.2/1.2",
        9: "2 (1.4)",
        11: "3",
        14: "4 (1.4) 2 (1.0) 2 (4.5)",
        15: "9 (3.0) 3 (2.0) [33.3] 6 (3.8) 0.510",
        18: "15 (2.3) 10 (1.8)",
    }.items():
        path = next(
            p for (item, name), p in f.items() if item == n and name.startswith("PMC")
        )
        article = ET.parse(path)
        assert any(
            snippet in words(r)
            and "extraskeletal myxoid chondrosarcoma" in words(r).lower()
            for r in article.xpath("//table-wrap//tr")
        )
    assert 4 + 38 + 90 == 12 + 75 + 45 == 132 > 185 - 8 - 47 == 130
    assert round(58 / 264.71, 2) == round(58 / 264, 2) == 0.22
    assert chi2_contingency([[28, 7], [36, 94]], correction=False).pvalue > 1e-8
    assert chi2_contingency([[29, 7], [36, 95]], correction=False).pvalue < 1e-8
    jp = docx(f[10, "41598_2022_21500_MOESM1_ESM.docx"])
    assert any("12 5 (42%) 5 (42%) 5 (42%) 1 (8%)" in x and "9231/3" in x for x in jp)
    assert any("12 4 (33%)" in x and "9231/3" in x for x in jp)
    oslo = docx(f[18, "mmc2.docx"])
    assert any("144 months 67 % 53 %" in x for x in oslo)
    assert any("chondrosarcoma 1 (3.1) 1 (3.8) 2 (3.4)" in x for x in oslo)
    labels = next(x for x in oslo if "chondro sarcoma" in x)
    a, b, both_or_either = map(int, re.findall(r"(\d+) \([\d.]+\)", labels)[6::10])
    common = a + b - both_or_either
    assert (common, a - common, b - common, 10 - both_or_either) == (1, 1, 1, 7)
    assert 39 + 165 + 30 == 24 + 162 + 48 == 234
    assert 19 + 95 != 122
    for n, name, count in [(23, "transdx", 178), (24, "trans", 510)]:
        reg = json.loads(f[n, name].read_bytes())
        assert (
            not reg["hasResults"]
            and reg["protocolSection"]["designModule"]["enrollmentInfo"]["count"]
            == count
        )


def spreadsheets(f):
    def sheet(n):
        path = next(
            p for (item, name), p in f.items() if item == n and name.endswith(".xlsx")
        )
        w = openpyxl.load_workbook(
            io.BytesIO(path.read_bytes()), read_only=True, data_only=True
        )
        data = list(w.active.values)[1:]
        w.close()
        return data

    referrals = [x for x in sheet(11) if x[8]]
    assert len(referrals) == 142 and len({x[3] for x in referrals}) == 141
    assert sum(r[6] in {"大腿", "上腕"} for r in referrals) == 82
    assert Counter(r[7] for r in referrals) == {
        "大腿": 82,
        "上腕": 13,
        "体幹": 26,
        "下腿": 14,
        "前腕": 7,
    }
    emc = [x for x in referrals if "extraskeletal myxoid" in x[8].lower()]
    assert len(emc) == len({x[3] for x in emc}) == 3
    assert Counter(x[17] for x in emc) == {"手術": 2, "BSC": 1}
    assert sorted((x[16] - x[13]).days for x in emc) == [-5, 0, 34]
    assert [
        round(fisher_exact([[56, 42 - i], [17, 27 - j]]).pvalue, 4)
        for i, j in [(0, 0), (1, 0), (0, 1)]
    ] == [0.0473, 0.0455, 0.0676]
    op = sheet(15)
    selected = [r for r in op if "extraskeletal myxoid" in r[4].lower()]
    assert len(op) == 305 and sum(r[1] == "Unplanned" for r in op) == 148
    assert Counter((r[1], r[8]) for r in selected) == {
        ("Planned", 1): 6,
        ("Unplanned", 0): 3,
    }
    assert all(r[7].lower() == "re-excision" for r in selected if r[1] == "Unplanned")
    assert round(binomtest(3, 9, 148 / 305).pvalue, 3) == 0.510
    # Refit the published mixed model without writing any source rows.
    scans = [r for r in op if r[8] == 1]
    assert len(scans) == 195
    x = np.array(
        [[1, r[10], r[5] == "U/E", r[5] == "L/E", r[11], r[13], r[16]] for r in scans],
        dtype=float,
    )
    y = np.array([r[1] == "Unplanned" for r in scans])
    beta = np.zeros(7)
    for _ in range(20):
        pr = 1 / (1 + np.exp(-x @ beta))
        beta += np.linalg.solve((x.T * (pr * (1 - pr))) @ x, x.T @ (y - pr))
    assert np.allclose(np.exp(beta[[1, 4]]), [0.87255, 3.48015], atol=1e-5)


def static_checks(f):
    def source(n, name):
        return f[n, name].read_text()

    for n in [14, 21]:
        tree = json.loads(source(n, "tree.json"))
        assert not tree["truncated"]
        for e in tree["tree"]:
            name = e["path"].replace("Myxoid_model_EN3/", "").replace("/", "-")
            path = f.get((n, "code-" + name))
            if path:
                b = path.read_bytes()
                assert (
                    hashlib.sha1(
                        b"blob " + str(len(b)).encode() + b"\0" + b
                    ).hexdigest()
                    == e["sha"]
                )
    main = source(14, "code-main.py").splitlines()
    assert "train_uid_location" in main[756] and "test_uid_location" in main[611]
    assert "return loss(log_h, events, duration)" in source(14, "code-losses-losses.py")
    for lib in ("pycox.py", "pycox022.py"):
        assert (
            "def forward(self, log_h: Tensor, durations: Tensor, events: Tensor)"
            in source(14, lib).split("class CoxPHLoss(")[1]
        )
    assert 58 * 128 * 32 * 27 > 4194304
    assert math.floor(287 - (48 * 0.88 + 127 * 0.22 + 112 * 0.25)) < 201
    for name in ["Training", "Finetune"]:
        assert "validation_split=0.2" in source(21, "code-" + name + "_EN3.py")
    assert "Dense(256" in source(21, "code-Training_EN3.py")
    graph = json.loads(source(21, "code-model.json"))
    shapes = [w["shape"] for m in graph["weightsManifest"] for w in m["weights"]]
    assert [1536, 128] in shapes and [128, 5] in shapes
    assert (
        sum(4 * math.prod(s) for s in shapes)
        == sum(e["size"] for e in tree["tree"] if e["path"].endswith(".bin"))
        == 43400708
    )
    assert "Softmax" not in {x["op"] for x in graph["modelTopology"]["node"]}
    assert source(21, "code-predict.js").count("tf.softmax(") == 1
    assert [round(a / b, 4) for a, b in [(42, 50), (1611, 1620), (1609, 1620)]] == [
        0.84,
        0.9944,
        0.9932,
    ]


if __name__ == "__main__":
    dossier = ledger()
    print("Verified packet records, routes, roots and decisions", len(dossier))
    if len(sys.argv) > 1:
        f = files(Path(sys.argv[1]))
        populations(f)
        spreadsheets(f)
        static_checks(f)
        print("Verified source bytes and selected calculations", len(f))
