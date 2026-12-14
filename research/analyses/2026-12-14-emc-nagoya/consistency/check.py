"""Aiba Table 1 and S1 replay. Python 3.10+."""

import csv
import json
import re
import sys
from hashlib import sha256
from itertools import combinations, product
from math import comb, erfc, sqrt
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
all_ids = set(range(1, 21))
ptx = {1, 2, 3, 4, 8}
ups = {1, 2, 3, 6, 9, 10, 14, 15, 18}
vats = {1, 3, 14, 17}
rfa = {2, 5}
prior = vats | rfa
drain = {18}
pr = {1, 2, 3, 4, 5, 6, 7, 10}
cavity = {1, 2, 3, 4, 5, 8}
surface = all_ids - {1, 10}
high = set(range(2, 9))

# Name, events and n in group A, printed P, supplemental group A if available
published = [
    ("male", 3, 14, "0.848", None),
    ("UPS", 2, 8, "1.0", ups),
    ("prior", 3, 4, "0.010", prior),
    ("cavity", 5, 6, "<0.001", cavity),
    ("PR", 4, 9, "0.069", pr),
    ("surface", 4, 18, "0.389", surface),
    ("dose", 4, 7, "0.015", high),
]


def verify(cache):
    for key, s in json.loads((ROOT / "sources.json").read_text()).items():
        raw = (cache / key).read_bytes()
        assert len(raw) == s["bytes"] and sha256(raw).hexdigest() == s["sha256"]

    def text(el):
        return " ".join("".join(el.itertext()).split())

    body = ET.parse(cache / "PMC8284672").find("body")
    rows = body.find(".//table-wrap[@id='pone.0254866.t001']").findall(".//tbody/tr")
    assert len(rows) == 14
    for i, (_, a, m, p, _) in enumerate(published):
        assert [text(e) for e in rows[2 * i]][-2:] == [f"{a}/{m}", p]
        assert text(rows[2 * i + 1][-1]) == f"{5 - a}/{20 - m}"
    for needle in (
        "The chi-square test was used",
        "5/10",
        "1/10",
        "p = 0.051",
        "4/9",
        "1/11",
        "p = 0.069",
        "pre-existing cavitation (Pt No. 2)",
        "after cessation of pazopanib (Pt No. 8)",
        "none of the patients without pneumothorax",
    ):
        assert needle in text(body)

    def doc(key):
        with ZipFile(cache / key) as z:
            return ET.fromstring(z.read("word/document.xml"))

    s1 = doc("s1")
    header, *s = [
        [text(c) for c in row.findall("{*}tc")] for row in s1.findall(".//{*}tbl/{*}tr")
    ]
    assert len(header) == 14 and len(s) == 20
    assert all(int(r[0].split("*")[0]) == i for i, r in enumerate(s, 1))

    def ids(j, fn):
        return {i for i, r in enumerate(s, 1) if fn(r[j])}

    assert ids(9, bool) == ids(10, bool) == ptx
    assert [r[9].count("type") for r in s if r[9]] == [1, 2, 5, 6, 1]
    assert ids(2, lambda x: x == "UPS") == ups
    assert ids(4, lambda x: x == "VATS") == vats
    assert ids(4, lambda x: x == "RFA") == rfa
    assert ids(4, lambda x: x.startswith("Drainage")) == drain
    assert ids(4, lambda x: x != "No") == prior | drain
    assert ids(5, lambda x: int(x) == 800) == high
    assert ids(6, lambda x: int(re.search(r"\((\d+)/", x)[1]) > 0) == surface
    assert ids(7, lambda x: x == "PR") == pr
    assert ids(7, lambda x: x in ("PD", "SD")) == all_ids - pr
    assert ids(8, lambda x: x.startswith("+")) == cavity
    assert ids(8, lambda x: "preexist" in x) == {2}
    assert "lobectomy of the left lower lobe" in text(s1)
    review = text(doc("s2"))
    for needle in (
        "correct description is 5/6, 0/14",
        "19 months (No. 1)",
        "3 months (No. 2)",
        "1 weeks (No. 3)",
        "the same day (No. 4)",
        "1 week (No. 8)",
    ):
        assert needle in review
    print("Three source hashes and extracted comparisons verified.")


def tests(a, m, k=5, n=20):
    # k event-positive people overall. The first group of m includes a with events.
    assert 0 <= a <= m < n and 0 <= k - a <= n - m and m > 0
    x2 = n * (n * a - k * m) ** 2 / (m * (n - m) * k * (n - k))
    weights = [comb(m, i) * comb(n - m, k - i) for i in range(k + 1)]
    assert sum(weights) == comb(n, k)
    return erfc(sqrt(x2 / 2)), sum(w for w in weights if w <= weights[a]) / sum(weights)


results = [
    ["outcome", "definition", "A", "B", "printed_P", "Pearson", "Fisher_two_sided"]
]


def report(name, a, m, k=5, p="", n=20):
    pearson, fisher = tests(a, m, k, n)
    results.append(
        [
            "cavity" if name.startswith("cav_vs") else "PTX",
            name,
            f"{a}/{m}",
            f"{k - a}/{n - m}",
            p,
            f"{pearson:.6f}",
            f"{fisher:.6f}",
        ]
    )
    return pearson


def count(name, group, outcome=ptx, cohort=all_ids):
    return report(
        name,
        len(group & outcome & cohort),
        len(group & cohort),
        len(outcome & cohort),
        n=len(cohort),
    )


for name, a, m, p, g in published:
    val = report("T1_" + name, a, m, p=p)
    matches = (
        val < 0.001
        if p.startswith("<")
        else round(val, len(p.split(".")[1])) == float(p)
    )
    assert matches == (name != "male")
    if g is not None:
        count("S1_" + name, g)
assert all(
    round(tests(a, m)[0], 3) != 0.848
    for m in range(1, 20)
    for a in range(max(0, m - 15), min(m, 5) + 1)
)
assert round(report("cav_vs_PR_text", 5, 10, 6, "0.051"), 3) == 0.051
report("cav_vs_PR_if_nine", 5, 9, 6)
report("PTX_vs_PR_if_ten", 4, 10)
count("cav_vs_PR_S1", pr, cavity)
count("cav_vs_PR_no_baseline_flag", pr, cavity - {2})
count("cav_vs_PR_drop_person_2", pr, cavity, all_ids - {2})
count("VATS", vats)
count("RFA", rfa)
count("VATS_or_lobectomy", vats | {2})
count("prior_incl_drain", prior | drain)
count("cavity_strictly_earlier", cavity - {4})
count("earlier_new", cavity - {2, 4})
count("earlier_new_timing_certain", cavity - {2, 4, 8})
# Absolute group-size discrepancies lower-bound membership changes.
solutions = [
    (h, r, i)
    for h, r, i in product(
        ups & ptx, all_ids - pr - ptx, combinations(sorted(prior - ptx), 2)
    )
]
assert len(solutions) == 99
for h, r, i in solutions:
    for idx, alternative in ((1, ups - {h}), (2, prior - set(i)), (4, pr | {r})):
        assert published[idx][1:3] == (len(ptx & alternative), len(alternative))
assert cavity - ptx == {5}
assert prior - ptx == {5, 14, 17}
assert sum(len({h, r, *i}) == 3 for h, r, i in solutions) == 12
assert 8 in ptx & cavity and 8 not in pr
assert len(all_ids - pr - ptx) == 11 and all_ids - pr - ptx == all_ids - pr - cavity
if __name__ == "__main__":
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    with (ROOT / "comparisons.csv").open() as f:
        assert list(csv.reader(f)) == results
    print(
        "All",
        len(results) - 1,
        "comparisons reproduced. 99 minimum-change assignments, 12 involving three people.",
    )
