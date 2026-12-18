import csv
import hashlib
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
rows = list(csv.DictReader((here / "checks.csv").open()))
coverage = list(csv.DictReader((here / "coverage.csv").open()))
assert [x["id"] for x in rows] == [f"a34-{n:02}" for n in range(1, 23)]
assert (
    {x["report"] for x in rows} == {x["record"] for x in coverage} == {"PMID:29370992"}
)
assert len(coverage) == 6 and {x["area"] for x in coverage} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
assert {x["root"] for x in rows if x["status"] == "conflict_as_printed"} == {
    "a34-elig",
    "targets-alliance-response",
    "a34-waterfall",
    "a34-stop",
}


def probability(p):
    return sum(
        math.comb(18, i) * math.comb(20, j) * p ** (i + j) * (1 - p) ** (38 - i - j)
        for i in range(1, 19)
        for j in range(21)
        if i + j >= 4
    )


assert [round(100 * x, 2) for x in (probability(0.05), probability(0.2), 0.95**18)] == [
    11.41,
    95.07,
    39.72,
]
assert 43 - 5 == 42 - 4 == 38
assert round((43 * 52.9 + 42 * 54.1) / 85, 2) == 53.49
assert [round(w * 84 / 365.25, 1) for w in (5.3, 5.6, 51.1, 6, 6.6, 12, 40)] == [
    1.2,
    1.3,
    11.8,
    1.4,
    1.5,
    2.8,
    9.2,
]


def compare(risk, censored, changes, limits=None):
    low = high = 100.0
    for k, count in enumerate(changes):
        a, b = risk[k : k + 2]
        c = censored[k + 1] - censored[k]
        assert a - b - c == count
        if k < 4 and limits:
            # Censors first minimizes survival, last maximizes it.
            low *= b / (a - c)
            high *= (b + c) / a
    if limits:
        assert (round(low, 2), round(high, 2)) == limits


compare(
    [42, 34, 25, 19, 12, 9, 0],
    [0, 1, 2, 4, 7, 11, 15],
    [7, 8, 4, 4, -1, 5],
    (38.92, 42.26),
)
compare(
    [41, 36, 31, 25, 20, 6, 0],
    [0, 0, 1, 2, 4, 14, 20],
    [5, 4, 5, 3, 4, 0],
    (56.36, 57.61),
)
compare([42, 16, 4, 2, 1, 0], [0, 0, 4, 4, 4, 4], [26, 8, 2, 1, 1])
compare([41, 22, 10, 6, 5, 3, 0], [0, 3, 4, 5, 5, 5, 8], [16, 11, 3, 1, 2, 0])
# Hypothetical ordering only. Final censor at month 12 included in both counts.
n, c, survival = 41, 0, 100.0
for seq, risk, cumulative in [
    ("DDDDD", 36, 0),
    ("CDDDD", 31, 1),
    ("DDCDDD", 25, 2),
    ("DDDDCC", 20, 4),
]:
    for code in seq:
        if code == "D":
            survival *= (n - 1) / n
        else:
            c += 1
        n -= 1
    assert n + int(cumulative == 4) == risk and c == cumulative
assert round(survival, 2) == 54.56


def binomial_limit(count, probability):
    low, high = 0.0, 1.0
    for _ in range(70):
        p = (low + high) / 2
        cumulative = sum(
            math.comb(42, i) * p**i * (1 - p) ** (42 - i) for i in range(count + 1)
        )
        if cumulative > probability:
            low = p
        else:
            high = p
    return round(p * 100, 2)


assert [(binomial_limit(k - 1, 0.975), binomial_limit(k, 0.025)) for k in (4, 1)] == [
    (2.66, 22.62),
    (0.06, 12.57),
]

sources = json.loads((here / "sources.json").read_text())["items"]
for k, entry in sources.items():
    assert (
        entry["url"].startswith("https://")
        and entry["checked"]
        and len(entry["sha256"]) == 64
    )
    if len(sys.argv) > 1 and entry["bytes"]:
        data = (Path(sys.argv[1]) / k).read_bytes()
        assert (
            len(data) == entry["bytes"]
            and hashlib.sha256(data).hexdigest() == entry["sha256"]
        ), k

if len(sys.argv) > 1:
    import fitz

    raw = Path(sys.argv[1])
    article = ET.parse(raw / "PMC6126546")
    assert (
        "".join(article.getroot().itertext())
        .lower()
        .count("extraskeletal myxoid chondrosarcoma")
        == 2
    )
    tables = article.findall(".//table")
    baseline = []
    grade = []
    for i, tab in enumerate(tables):
        for row in tab.findall(".//tbody/tr"):
            label, *cols = ["".join(cell.itertext()) for cell in row]
            if not i and "%" not in "".join(cols):
                continue
            counts = []
            for j, cell in enumerate(cols):
                if cell in ("-", "0"):
                    counts.append(0)
                    continue
                m = re.fullmatch(r"(\d+)\s*\(([\d·.]+)%\)", cell)
                x, percent = int(m[1]), float(m[2].replace("·", "."))
                counts.append(x)
                divisor = 42 if i else [43, 42, 85][j]
                expected = round(100 * x / divisor, 1 - i)
                if expected != percent:
                    assert (
                        label.strip() == "Otherc"
                        and expected == 11.8
                        and percent == 11.7
                    )
            if i:
                grade.append(counts)
            else:
                assert sum(counts[:2]) == counts[2]
                baseline.append(counts)
    for a, b in [(0, 2), (2, 4), (4, 7), (7, 16), (16, 20)]:
        assert list(map(sum, zip(*baseline[a:b]))) == [43, 42, 85]
    assert len(grade) == 60 and [sum(g[k] for g in grade) for k in (3, 7)] == [5, 6]
    assert json.loads((raw / "cr29370992").read_text())["message"]["total-results"] == 0
    with fitz.open(raw / "els", filetype="pdf") as doc:
        assert len(doc) == 10 and sources["els"]["doi"] in doc[0].get_text()
        assert "Radiation" in doc[6].get_text() and "Accruals" in doc[9].get_text()
print("A091401 manuscript follow-up checks passed")
