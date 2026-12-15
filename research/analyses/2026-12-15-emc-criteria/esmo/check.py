"""Test possible allocations. These are conditional examples, never actual patient records."""

import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from pathlib import Path

here = Path(__file__).parent
receipts = json.loads((here / "sources.json").read_text())
assert (
    hashlib.sha256((here / "bars.csv").read_bytes()).hexdigest()
    == receipts["bars.csv"]["sha256"]
)
with (here / "bars.csv").open() as f:
    bars = [tuple(map(int, r)) for r in list(csv.reader(f))[1:]]
assert [r[0] for r in bars] == list(range(1, 50))
rank = set(range(1, 50))
emc = {r for r, _, _, _, e in bars if e}
cens = {r for r, _, _, c, _ in bars if c}
assert emc == {4, 8, 9, 14} and emc - cens == {9}


def months(r, offset):
    return (bars[r - 1][2] + offset - 36) * 25 / 961


assert min(months(r, -3) for r in emc) > 11
assert sum(months(r, -3) > 15 for r in emc) == 3
assert {r for r in rank if months(r, -3) < 15.55 and months(r, 3) >= 15.45} == {9}


# Ordered event/censor strings include tied events ordered before same-time censors.
@cache
def step(n, flags, start=F(1)):
    p = start
    crossing = None
    for i, event in enumerate(flags):
        if event:
            p *= F(n - i - 1, n - i)
            if p <= F(1, 2) and crossing is None:
                crossing = i
    return p, crossing


def pct(p):
    return int(100 * p + F(1, 2))


def history(n, subset, start=F(1)):
    order = sorted(subset, reverse=True)
    p, i = step(n, tuple(r not in cens for r in order), start)
    return p, None if i is None else order[i]


local_paths = set()
for n in range(1, 5):
    for k in range(n + 1):
        for flags in product((1, 0), repeat=k):
            if pct(step(n, flags)[0]) == 25:
                local_paths.add((n, flags))
assert local_paths == {(4, (1, 1, 1)), (4, (1, 1, 1, 0))}

# A feasibility example. Shift each endpoint outward one pixel after inspecting
# the nominal medians. Use only the 6-month point estimates and median times.
early = {r for r in rank if months(r, 1) <= 6}
late = rank - early
assert len(early) == 27 and len(early & cens) == 2


def median_key(r):
    return None if r is None else round(months(r, 1), 1)


def summary(g):
    return pct(history(len(g), g & early)[0]), median_key(history(len(g), g)[1])


assert summary(rank) == (48, 5.6)
local = Counter()
for seq in combinations(range(1, 50), 4):
    s = set(seq)
    if summary(s) == (25, 3.8) and summary(rank - s) == (50, 6.1):
        local[tuple(sorted(s & emc))] += 1
assert set(local) == {(), (4,), (8,), (9,), (14,)}
print("Local group overlap with EMC ranks", local)

# A group beginning with n=8..11 and >=4 early events cannot have PFS >=72.5%.
feasible = Counter()
for n in range(8, 12):
    for i in range(1, 4):
        for events in combinations(sorted(early - cens), i):
            for j in range(3):
                for c in combinations(sorted(early & cens), j):
                    yes = set(events + c)
                    p, _ = history(n, yes)
                    if pct(p) != 73:
                        continue
                    q, m = history(49 - n, early - yes)
                    if (pct(q), median_key(m)) == (41, 4.4):
                        feasible[n, n - len(yes), p] += 1
print("Early prior-exposure patterns", feasible)
assert feasible == {(11, 8, F(8, 11)): 1330, (11, 7, F(8, 11)): 1140}
for _, n, p in feasible:
    options = Counter()
    for s in combinations(sorted(late), n):
        _, m = history(n, s, p)
        if median_key(m) == 15.5:
            options[tuple(sorted(set(s) & emc))] += 1
    assert len(options) == 8 and all(9 in a for a in options)
    print(
        "Post-six-month group size", n, "compatible assignments", sum(options.values())
    )

if len(sys.argv) > 1:
    import pymupdf
    from lxml import etree, html

    raw = Path(sys.argv[1])
    for k, row in receipts.items():
        if "sha256" in row:
            assert (
                hashlib.sha256((raw / k).read_bytes()).hexdigest() == row["sha256"]
            ), k

    # Re-read the plotted positions using the earlier centerline rule on every bar.
    with pymupdf.open(raw / "PMC7674086.pdf") as doc:
        pic = pymupdf.Pixmap(doc, doc[5].get_images()[1][0])
        assert (pic.width, pic.height) == (1033, 649)
        for _, y, x, arrow, is_emc in bars:
            color = pic.pixel(40, y)
            assert is_emc == (color == pic.pixel(779, 455))

            def matches(z, y=y, color=color):
                return (
                    max(abs(v - w) for v, w in zip(pic.pixel(z, y), color, strict=True))
                    < 12
                )

            assert x == next(
                z for z in range(739 if y > 425 else 994, 39, -1) if matches(z)
            )
            assert arrow == all(pic.pixel(z, y)[0] < 110 for z in range(x + 4, x + 14))
        # Check ink at the star position as an anchor for the separate visual read.
        assert max(pic.pixel(642, 124)) < 10 and min(pic.pixel(635, 124)) > 240

    def clean(s):
        return " ".join(s.split())

    def pdf(k):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(raw / k), "-"], text=True
        )

    def text(t):
        return clean(" ".join(t.itertext()))

    def page(k):
        return text(html.fromstring((raw / k).read_bytes()))

    x = etree.parse(raw / "PMC7674086")
    t1, t2, t3 = [text(v) for v in x.findall(".//table-wrap")]
    assert "Locally advanced 0 4 (8) Metastatic 16 (100) 48 (92)" in t1
    assert "Extraskeletal myxoid chondrosarcoma 0 4 (7)" in t1
    assert (
        "Previous antiangiogenic lines, n (%) 0 14 (88) 41 (79) 1 2 (12) 10 (19) 2 0 1 (2)"
        in t1
    )
    assert (
        "Metastatic 6.1 (2.6 to 9.6) 50" in t3
        and "Locally advanced 3.8 (1.3 to 6.2) 25" in t3
    )
    assert "No 4.4 (2.6 to 6.2) 41" in t3 and "Yes 15.5 (4.3 to 26.7) 73" in t3
    assert "Kaplan-Meier method" in text(x.getroot())
    assert "efficacy population in phase II is represented as bars (n=49)" in text(
        x.find('.//fig[@id="F3"]')
    )
    protocol = pdf("italy1")
    assert protocol == pdf("contract_8.pdf")
    v = clean(protocol.split("\f")[1])
    for phrase in [
        "February 5th 2018",
        "previous antiangiogenic agents are allowed",
        "March 21st 2018",
        "Patients have previously received anthracyclines",
        "myxoid chondrosarcoma",
    ]:
        assert phrase in v, phrase
    assert "Precedenti trattamenti con agenti anti-angiogenetici" in clean(
        pdf("italy0").split("\f")[8]
    )
    assert "Previous antiangiogenic agent" in page("edsp")
    assert "received at least anthracyclines" in page("edsp")
    assert "extraskeletal myxoid chondrosarcomas" in page("it")
    s = clean(pdf("supp.pdf").split("\f")[8])
    assert "45 of 52" in s and "11 of 52 patients (21%)" in s
    abstract = clean(json.loads((raw / "ss").read_text())["abstract"])
    for phrase in ["Pretreated progressing pts", "ECM in 4 (8%)", "19 PR (61.3%)"]:
        assert phrase in abstract
    assert "5,9 meses" in page("ducks1")
    assert "5.9 months" in page("ducks4")
print("Bounds and conditional checks passed")
