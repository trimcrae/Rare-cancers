"""Replay Green and selected linked comparisons, optionally against cached sources."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from math import isclose, sqrt
from pathlib import Path
from statistics import mean, median
from xml.etree import ElementTree as ET

from scipy.stats import binomtest, t

folder = Path(__file__).resolve().parent
receipts = json.loads((folder / "sources.json").read_text())
green = "10.1186/s12957-015-0515-8"
meta = "10.1016/j.radonc.2025.111034"
davis = "10.1016/j.radonc.2004.12.020"
tur = "pmid:19234652"
pmids = {green: "25884933", meta: "40618897", davis: "15948265", tur: "19234652"}


def read(name):
    with (folder / (name + ".csv")).open() as f:
        rows = list(csv.DictReader(f))
    assert all(all(r.values()) and None not in r for r in rows)
    return rows


def validate():
    rows = read("checks")
    assert list(rows[0]) == [
        "id",
        "report",
        "stream",
        "domain",
        "locator",
        "reported",
        "test",
        "status",
        "reader_guidance",
        "root",
    ]
    assert [r["id"] for r in rows] == [f"periart-{i:02}" for i in range(1, 50)]
    assert Counter(r["report"] for r in rows) == {green: 38, meta: 6, tur: 4, davis: 1}
    assert {r["status"] for r in rows} == {
        "compatible",
        "conditional",
        "conflict_as_printed",
        "unresolved",
    }
    assert all(r["root"].startswith("periart-") for r in rows)
    assert all((r["stream"] == "downstream") == (r["report"] == meta) for r in rows)
    cov = read("coverage")
    assert list(cov[0]) == ["record", "area", "locator", "assessment", "outcome"]
    assert all(r["outcome"] in ("Checked", "Unresolved", "Not applicable") for r in cov)
    assert {r["record"] for r in cov} == {"PMID:" + x for x in pmids.values()}
    assert {r["area"] for r in cov if r["record"] == "PMID:25884933"} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    p = read("passages")
    assert [r["direction"] for r in p] == [f"ref {i}" for i in range(1, 19)] + [
        "citing"
    ] * 3
    ids = receipts["identifiers"]
    assert {r["source"] for r in p if r["source"].isdigit()} == set(ids) - {"25884933"}
    for doi, pid in pmids.items():
        assert ids[pid].get("doi", "pmid:" + pid) == doi
    for item in receipts["items"].values():
        assert item["url"].startswith("https://") and item["checked"].startswith(
            "2026-12-16"
        )
        assert "error" in item or (len(item["sha256"]) == 64 and item["bytes"] > 0)
    print("Verified 49 checks, coverage, 18 references and 3 citing records")


def split(upper, lower, total):
    # Integer tenths. Allow a half unit each on the subgroup and total sides,
    # even allowing opposite rounding of exact ties to favor compatibility.
    return {
        (u, l)
        for u in range(1, 7)
        for l in range(1, 12)
        if u + l <= 16 and abs(u * upper + l * lower - (u + l) * total) <= u + l
    }


def main_numbers():
    assert 25 - 2 - 4 == 19 and 19 - 2 == 17 and round(893 / 17, 1) == 52.5
    assert [round(100 * k / 17, 1) for k in (3, 1, 15, 16)] == [17.6, 5.9, 88.2, 94.1]
    assert [round(100 * x, 1) for x in binomtest(3, 17).proportion_ci()] == [3.8, 43.4]
    assert round((17 * 8 - 11 * 7.56) / 6, 2) == 8.81
    delta = 7.56 - 5.24
    assert isclose(delta, 2.32) and round(delta / 7.56 * 100, 1) == 30.7
    assert (
        isclose(5.75 - 5.24, 0.51)
        and round(delta * sqrt(11) / t.isf(0.017 / 2, 10), 2) == 2.69
    )
    assert 11 + 11 - 17 == 5
    # Feasibility witnesses only, not reconstructed follow-up observations.
    for extra in ([], [32]):
        months = [19] + [27] * 8 + [36] * 5 + [38, 59] + extra
        assert (mean(months), median(months), min(months), max(months)) == (
            32,
            27,
            19,
            59,
        )
    a = split(861, 772, 809)
    b = split(985, 855, 891)
    times = split(134, 183, 167)
    assert times == split(234, 283, 267)
    assert a == {(5, 7)} and b == {(3, 8)} and not (a | b) & times
    assert {(u, l) for u, l in times if u + l == 16} == {(5, 11)}
    print(
        "Possible upper/lower denominators after rounding",
        a,
        b,
        "time-compatible",
        sorted(times),
    )
    assert (
        isclose(97.5 - 97.2, 0.3)
        and round(11 / 73 * 100, 1) == 15.1
        and round(11 / 71 * 100, 1) == 15.5
    )
    # Table 1, Turcotte. Order is negative/high, positive/high, positive/low, amputation.
    n = [4, 6, 5, 3]
    lung = [2, 1, 1, 3]
    prevalent = [0, 0, 1, 0]
    new = [k - b for k, b in zip(lung, prevalent, strict=True)]
    assert (
        sum(n) == 18
        and sum(new) == 6
        and new[1] == 1
        and sum(new[:3]) / sum(n[:3]) == 0.2
    )
    assert round(5 / 15 * 100, 1) == 33.3 and round(5 / 17 * 100, 1) == 29.4
    assert round(31 / 88 * 100) == round(33 / 95 * 100) == 35
    assert 4 + 2 + 1 == 7 and 7 / 25 == 0.28


# Visual transcription, Foppele Figure 2. Pairs are events and denominator.
forest = [(33, 95), (7, 25), (7, 30), (5, 67), (1, 10), (8, 90), (2, 17), (20, 79)]


def pooled(trial=(33, 95), green_events=2):
    data = forest.copy()
    data[0] = trial
    if green_events is None:
        del data[6]
    else:
        data[6] = (green_events, 17)
    p = [y / n for y, n in data]
    v = [x * (1 - x) / n for x, (_, n) in zip(p, data, strict=True)]

    def estimate(w):
        return sum(a * b for a, b in zip(w, p, strict=True)) / sum(w)

    w = [1 / x for x in v]
    fixed = estimate(w)
    q = sum(a * (x - fixed) ** 2 for a, x in zip(w, p, strict=True))
    df = len(p) - 1
    tau2 = max(0, (q - df) / (sum(w) - sum(a * a for a in w) / sum(w)))
    rand = [1 / (a + tau2) for a in v]
    m = estimate(rand)
    h = 1.96 / sqrt(sum(rand))
    count = sum(n for _, n in data)
    if data == forest:
        assert count == 413
        assert [round(x, 2) for x in [fixed, m, m - h, m + h]] == [
            0.15,
            0.18,
            0.10,
            0.27,
        ]
        assert round(tau2, 4) == 0.0099 and round(100 * (1 - df / q), 1) == 79.5
        assert [round(a / sum(rand) * 100, 1) for a in rand] == [
            14.0,
            9.6,
            10.9,
            15.7,
            9.1,
            15.9,
            10.8,
            14.0,
        ]
        assert [round(a / sum(w) * 100, 1) for a in w] == [
            12.0,
            3.6,
            4.8,
            27.8,
            3.2,
            31.9,
            4.7,
            12.0,
        ]
    print(
        f"O’Sullivan {trial}, Green {green_events}, n={count}, random estimate {100 * m:.2f}% ({100 * (m - h):.2f} to {100 * (m + h):.2f})"
    )
    return round(m * 100, 2)


def check_sources(raw):
    for key, item in receipts["items"].items():
        if "sha256" in item:
            data = (raw / key).read_bytes()
            assert (
                len(data) == item["bytes"]
                and hashlib.sha256(data).hexdigest() == item["sha256"]
            ), key

    def text(node):
        return " ".join("".join(node.itertext()).split())

    def getjson(key):
        return json.loads((raw / key).read_text())

    a = ET.parse(raw / "PMC4369357")
    assert green in [text(x) for x in a.findall(".//article-id")]
    assert not a.findall(".//supplementary-material") and len(a.findall(".//fig")) == 1
    assert len(ET.parse(raw / "contents").findall(".//{*}Key")) == 5
    assert len(a.findall(".//ref")) == 18

    def table(j):
        return [
            [text(c) for c in r]
            for r in a.findall(f'.//table-wrap[@id="Tab{j}"]//tbody/tr')
        ]

    wounds, patients, scores = map(table, [1, 2, 3])
    assert len(patients) == 17 and sum(int(r[1]) for r in patients) == 893
    assert Counter(r[0] for r in patients) == {"M": 10, "F": 7}
    assert Counter(r[4] for r in patients) == {
        "T2bN0M0": 15,
        "T1bN0M0": 1,
        "T1aN0M0": 1,
    }
    assert [
        i for i, r in enumerate(patients, 1) if re.search("wrist|elbow|shoulder", r[3])
    ] == [3, 6, 12, 13, 15, 16]
    emc = [
        i
        for i, r in enumerate(patients, 1)
        if r[2] == "Extraskeletal myxoid chondrosarcoma"
    ]
    assert emc == [6, 9]
    assert [patients[i - 1][3:] for i in emc] == [
        ["Left wrist/forearm", "T1bN0M0", "0.5 mm", "Negative", ""],
        ["Left knee", "T2bN0M0", "0.5 mm", "Negative", ""],
    ]
    assert sum(r[2] == "Myxoid liposarcoma" for r in patients) == 6
    assert [r[2] for r in patients if r[6] == "Positive"] == ["Synovial sarcoma"]
    assert sum(r[5:7] == ["0.5 mm", "Negative"] for r in patients) == 4
    assert [
        (i, w[-1])
        for w in wounds
        for i, r in enumerate(patients, 1)
        if [x.lower() for x in w[:4]] == [x.lower() for x in r[:4]]
    ] == [(3, "5 weeks"), (7, "4 months"), (12, "1 week")]
    nec = [int(r[-1][:-1]) for r in patients if r[-1]]
    assert (
        len(nec),
        sum(x >= 50 for x in nec),
        sum(x > 90 for x in nec),
        nec.count(100),
        nec.count(0),
    ) == (11, 10, 7, 4, 1)
    assert [[float(x.split()[0]) for x in r[1:]] for r in scores] == [
        [86.1, 13.4, 98.5, 23.4],
        [77.2, 18.3, 85.5, 28.3],
        [80.9, 16.7, 89.1, 26.7],
    ]
    assert "(97.5 to 100)" in scores[0][3] and "(47 to 100)" in scores[0][1]
    for x in [
        "47 to 97.2",
        "7.56 to 5.24",
        "0.017",
        "4 months to heal",
        "One wound complication was classified as major",
        "pulmonary metastatic disease",
        "median follow-up of 27 months",
        "mean follow-up of 32 months",
    ]:
        assert x in text(a.getroot()), x
    records = ET.parse(raw / "refxml")
    guideline = ET.parse(raw / "PMC2903951")
    assert guideline.findtext(".//article-meta/volume") == "2010"
    assert guideline.findtext(".//article-meta/elocation-id") == "506182"
    assert a.findall(".//ref")[7].findtext(".//volume") == "13"

    def article(pid):
        return next(
            r
            for r in records.findall("./PubmedArticle")
            if r.findtext("MedlineCitation/PMID") == pid
        )

    def abstract(pid):
        return text(article(pid).find(".//Abstract"))

    assert all(
        x in abstract("12103287")
        for x in ["94 patients", "31 (35%) of 88", "16 (17%) of 94"]
    )

    def simplified(node):
        return re.sub(r"[^a-z0-9]", "", text(node).lower())

    mismatches = []
    for i, ref in enumerate(a.findall(".//ref"), 1):
        pid = ref.findtext('.//pub-id[@pub-id-type="pmid"]')
        if not pid:
            assert i in (2, 5)
            continue
        indexed = article(pid)
        if simplified(ref.find(".//article-title")) != simplified(
            indexed.find(".//ArticleTitle")
        ):
            mismatches.append((i, "title"))
        if ref.findtext(".//volume") != indexed.findtext(".//JournalIssue/Volume"):
            mismatches.append((i, "volume"))
    assert mismatches == [(7, "title"), (8, "volume")]
    assert "11 of 73 (15.5%)" in abstract("15948265")
    assert "randomization to" in text(article("15948265").find(".//ArticleTitle"))
    assert "5 experienced lung metastases (20%)" in abstract("19234652")
    assert not article("25884933").findall(".//CommentsCorrections")
    assert all(
        getjson(k)["message"]["total-results"] == 0
        for k in ["updates", "updatesmeta", "updatesdavis"]
    )
    assert all(
        any(r.get("DOI") == green for r in getjson(k)["message"]["reference"])
        for k in ("crosslimb", "crossmeta")
    )
    assert len(getjson("oc")) == len(getjson("sem")["citations"]) == 3
    assert getjson("overlap_pm")["esearchresult"]["idlist"] == ["25884933"]
    assert (
        getjson("vortexct")["studies"][0]["protocolSection"]["identificationModule"][
            "nctId"
        ]
        == "NCT00423618"
    )
    assert (raw / "metapdf").read_bytes().startswith(b"%PDF")
    assert (
        "6 patients in whom pulmonary metastases developed postoperatively"
        in (raw / "text13").read_text()
    )
    assert "Joint stiffness appears" in (raw / "hand").read_text()
    print(
        "Cached downloads verified. Images and forest inputs require visual confirmation."
    )


if __name__ == "__main__":
    validate()
    main_numbers()
    assert [
        pooled(),
        pooled((31, 88)),
        pooled((31, 88), 1),
        pooled((31, 88), None),
    ] == [18.4, 18.42, 17.53, 19.28]
    if len(sys.argv) > 1:
        check_sources(Path(sys.argv[1]))
