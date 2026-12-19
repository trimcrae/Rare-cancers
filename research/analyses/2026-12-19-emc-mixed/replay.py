"""Check packet 42 decisions, selected arithmetic and optional local source receipts."""

import csv
import hashlib
import io
import json
import math
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PRIOR = "51b72bf499768700d6bdd5eab56fff5cef6bf7db"
TRACK = "research/emc-review-progress/progress.csv"


def rows(file):
    with (HERE / file).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def previous(rev):
    body = subprocess.check_output(
        ["git", "show", rev + ":" + TRACK], cwd=ROOT, text=True
    )
    return {x["record"]: x for x in csv.DictReader(io.StringIO(body))}


def interval_one_in_five():
    # Invert the two binomial tails. Illustration only for five selected patients.
    lo = 1 - 0.975**0.2
    left, right = 0.0, 1.0
    for _ in range(64):
        x = (left + right) / 2
        if (1 - x) ** 5 + 5 * x * (1 - x) ** 4 > 0.025:
            left = x
        else:
            right = x
    return round(lo * 100, 2), round(right * 100, 2)


def km(n):
    # Exhaust every ordered sequence of failures and censorings up to a landmark.
    # A tied set of d failures telescopes into d steps before tied censors.
    possible = {Fraction(1)}
    for risk in range(n, 0, -1):
        possible |= {s * Fraction(risk - 1, risk) for s in possible}
    return possible


def check_numbers():
    assert interval_one_in_five() == (0.51, 71.64)
    assert 71 + 72 + 9 == 152 and 566 + 993 + 378 == 1937
    assert 140 + 12 == 152 and 23 + 12 == 35
    assert 615 - 404 > 197
    assert round(100 * (1 - math.sqrt(0.025)), 1) == 84.2

    # Rene Table 3. Compare Pearson to N−1, preserving the row order.
    def wound(a, b, n):
        stat = n * (26 * a - 22 * b) ** 2 / (22 * 26 * (a + b) * (48 - a - b))
        return round(math.erfc(math.sqrt(stat / 2)), 3)

    pairs = [(10, 14), (10, 10), (5, 5), (3, 1), (4, 3), (4, 6)]
    shown = [0.566, 0.628, 0.769, 0.223, 0.878, 0.630]
    assert [wound(a, b, 47) == q for (a, b), q in zip(pairs, shown, strict=True)] == [
        True
    ] * 3 + [False] * 3
    assert wound(4, 4, 48) == 0.796
    assert 93 + 17 == 110 and 110 + 24 == 134 and round(100 * 3 / 110, 1) == 2.7
    assert 68 + 5 == 51 + 22 == 73 and 54 + 73 == 127 and 100 + 115 == 215
    assert 197 + 1 + 3 == 201
    assert [k for k in range(113) if round(100 * k / 112, 1) == 2.7] == [3]
    assert 34 + 26 + 16 + 10 + 9 + 3 + 4 + 4 + 2 + 2 + 2 == 112
    assert 35 + 26 + 17 + 10 + 9 + 10 == 107
    assert 49 + 63 == 112 and 100 * 49 / 112 == 43.75
    # Intermediate grade, n = 6. Test at each printed precision.
    curve = km(6)
    assert 83.3 in {round(float(100 * s), 1) for s in curve}
    assert 76.2 not in {round(float(100 * s), 1) for s in curve}
    assert 71 not in {round(100 * s) for s in curve}
    # Dose >64 vs <=64 Gy, DeLaney abstract. Preserve LC, DFS, OS order.
    high = [85, 52.1, 67.8]
    low = [66.1, 41.8, 62.9]
    assert [round(x - y, 1) for x, y in zip(high, low, strict=True)] == [
        18.9,
        10.3,
        4.9,
    ]
    assert round(high[0] - high[2], 1) == 17.2
    assert (round(100 * 36 / 319, 1), round(100 * 41 / 319, 1)) == (11.3, 12.9)
    assert 279 + 40 == 319
    assert 180 / 100 == 1.8 and 200 / 100 == 2 and 5400 / 100 < 180
    # Dice using the union would give 2 minus the usual score for every pair.
    assert all(2 - x > 1 for x in (0.92, 0.94))
    # Conservative conditional bound for a two-sided paired t test, df=7.
    # If two differences are at least 52, equalizing the remaining six minimizes SS.
    mean = 21.45
    ss = (2 + 4 / 6) * (52 - mean) ** 2
    t = mean * math.sqrt(8 * 7 / ss)

    # t=sqrt(7)*tan(theta) makes the t7 density proportional to cos(theta)^6.
    def area(theta):
        a = theta
        for n in (2, 4, 6):
            a = ((n - 1) * a + math.sin(theta) * math.cos(theta) ** (n - 1)) / n
        return a

    bound = 1 - area(math.atan(t / math.sqrt(7))) / area(math.pi / 2)
    assert round(bound, 5) == 0.01470 and bound / 2 < 0.008 < bound


def audit():
    before = previous(PRIOR)
    active = {
        k
        for k, r in previous("1da60c99df").items()
        if r["review_action"] == "Check available evidence"
    }
    assert len(active) == 23
    assert all(before[k]["review_action"] == "Await new evidence" for k in active)
    records = {r["record"]: r for r in rows("decisions.csv")}
    new = set(records) - before.keys()
    assert new == {"PMID:23497372", "PMID:22677371"}
    assert len(records) == 12 and not active.intersection(records)
    assert all(
        before[k]["tier"] == "Unassigned"
        and before[k]["paired"] == "Yes"
        and before[k]["text_on_hand"] == "Yes"
        and before[k]["checks"] == "0"
        for k in records.keys() - new
    )
    assert Counter(d["decision"] for d in records.values()) == {
        "Complete with limitations": 7,
        "Blocked": 3,
        "Targeted": 2,
    }
    checks = rows("evidence.csv")
    ids = {e["id"] for e in checks}
    assert len(checks) == len(ids) == 218
    assert Counter(e["record"] for e in checks) == {
        k: int(d["checks"]) for k, d in records.items()
    }
    assert all(all(e.values()) for e in checks)
    assert {
        e["root"]
        for e in checks
        if e["stream"] in ("primary", "secondary")
        and e["status"] == "conflict_as_printed"
        and records[e["record"]]["eligibility"] == "Eligible"
    } == {"mix42-09-dice-definition"}
    challenges = rows("challenge.csv")
    assert {x["record"] for x in challenges} == records.keys()
    assert all(
        x["reader"] != x["independent_reader"] and x["resolution"] for x in challenges
    )
    tasks = [t for r in challenges for t in r["routed"].split(" | ")]
    assert len(tasks) == 135 and tasks.count("screen") == 2
    assert {e["id"] for e in checks if e["status"] != "compatible"} <= set(tasks)
    assert sum(e["id"] in tasks and e["status"] == "compatible" for e in checks) == 11
    for k in records:
        areas = [x["area"] for x in rows("coverage.csv") if x["record"] == k]
        assert len(areas) == 6 and set(areas) == {
            "figures",
            "tables",
            "text",
            "supplements",
            "results",
            "linked sources",
        }
    assert {x["record"] for x in rows("screen/roster.csv")} == new
    assert {
        x["record"] for x in rows("sources.csv") if x["use"] == "Original"
    } == records.keys()
    check_numbers()


def cache(scratch):
    # Optional local verification. Includes failure receipts, never treats them as evidence.
    from PIL import Image

    roster = {r["record"]: r for r in rows("screen/roster.csv")}
    sources = rows("sources.csv")
    linked = json.loads((HERE / "linked_sources.json").read_text())
    fetched = {r["sha256"]: r["url"] for r in sources if r["status"] == "200"}
    for key, row in linked.items():
        assert row["pmid"] == key and row["title"]
        assert fetched[row["sha256"]] == row["url"]
    assert len(sources) == len({r["url"] for r in sources})
    verified = 0
    for r in sources:
        if not r["sha256"]:
            assert r["status"] == "404"
            continue
        file = {
            "pool": scratch / "emc-source-pool/objects" / r["sha256"],
            "archive": scratch / "emc-systematic/bodies/raw" / r["file"],
            "hyport": scratch / "emc-1217-0932/hyport/raw" / r["file"],
        }[r["storage"]]
        data = file.read_bytes()
        assert (
            len(data) == int(r["size"])
            and hashlib.sha256(data).hexdigest() == r["sha256"]
        )
        verified += 1
        if r["use"] == "Original":
            doc = ET.fromstring(data)
            meta = doc.find("front/article-meta")
            assert (
                "PMID:" + meta.findtext("article-id[@pub-id-type='pmid']")
                == r["record"]
            )
            assert doc.find("body") is not None and not doc.findall(
                ".//related-article"
            )
            if r["record"] in roster:
                entry = roster[r["record"]]

                def norm(node):
                    return " ".join(" ".join(node.itertext()).split())

                title = norm(meta.find("title-group/article-title"))
                block = f"{entry['rank']}. {title}\n{norm(meta.find('abstract'))}\n"
                assert (
                    title == entry["title"]
                    and hashlib.sha256(block.encode()).hexdigest() == entry["digest"]
                )
        if r["file"] == "fonc-15-1585884-g006.jpg":
            with Image.open(file) as fig:
                assert fig.size[0] >= 750
                # Panel B. Red curve near 36 months vs y~60 expected for 90.11%.
                xcols = range(508, 513)

                def red(x, y):
                    rr, g, b = fig.getpixel((x, y))
                    return rr - max(g, b) > 60

                assert all(any(red(x, y) for y in range(79, 89)) for x in xcols)
                assert not any(red(x, y) for x in xcols for y in range(55, 66))
    print("Matched local response digests", verified)


if __name__ == "__main__":
    audit()
    if len(sys.argv) > 1:
        cache(Path(sys.argv[1]))
    print("Verified decisions, coverage, routed checks and arithmetic for packet 42")
