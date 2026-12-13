"""Recompute the illustrative comparison and verify claim/source links with Python 3."""

import csv
import hashlib
import html
import itertools
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
# Morioka Table 2. Months of overall survival in row order. Asterisk = censored.
# Only the first two treated observations are EMC. All others have MCS.
OS = (26.4, 10.4, 23.0, 19.2, 12.5, 24.2, 6.4, 3.4)
DIED = (True, True, False, False, True, True, True, True)
TREATED = frozenset(range(5))
ALL = frozenset(range(8))


def median(group):
    survival = 1.0
    for i in sorted(group, key=OS.__getitem__):
        if DIED[i]:
            at_risk = sum(OS[j] >= OS[i] for j in group)
            survival *= 1 - 1 / at_risk
            if survival <= 0.5:
                return OS[i]
    return None


def score(group):
    # Standard two-sample log-rank statistic with distinct death times.
    delta = variance = 0.0
    for i in sorted(ALL, key=OS.__getitem__):
        if DIED[i]:
            risk = {j for j in ALL if OS[j] >= OS[i]}
            proportion = len(risk & group) / len(risk)
            delta += (i in group) - proportion
            variance += proportion * (1 - proportion)
    return delta**2 / variance


def survival_check():
    assert len(set(OS)) == 8
    assert median(TREATED) == 26.4
    assert median(ALL - TREATED) == 6.4
    stat = score(TREATED)
    p = math.erfc(math.sqrt(stat / 2))
    # Exchangeability is hypothetical. The actual randomization may be stratified.
    values = [score(set(index)) for index in itertools.combinations(sorted(ALL), 5)]
    count = sum(x >= stat - 1e-12 for x in values)
    print("Morioka mixed subgroup. OS medians in months (treated, BSC): 26.4, 6.4")
    print(f"Log-rank chi-square(1) {stat:.6f}, two-sided asymptotic p {p:.6f}")
    print(
        f"Unrestricted label comparison {count}/{len(values)} = {count / len(values):.6f}"
    )


def table_cells(payload):
    rows = re.findall(r"<tr\b[^>]*>(.*?)</tr>", payload.decode("utf-8"), re.DOTALL)
    return [
        [
            html.unescape(re.sub(r"<[^>]+>", "", cell)).strip()
            for cell in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row, re.DOTALL)
        ]
        for row in rows
    ]


def tables(fetch):
    margin = table_cells(fetch("f17t2"))
    assert margin[0][1] == "Local recurrence-free survival (LRFS)"
    assert margin[1][2:6] == ["n", "Events", "%LRFS", "p"]
    assert margin[16][:6] == ["Surgical margins", "free", "12", "4", "58%", "0.004"]
    assert margin[17][:5] == ["", "affected", "14", "13", "7%"]
    raw = fetch("f16t")
    therapy = table_cells(raw)
    assert b"* Censored observation" in raw
    assert therapy[0][6] == "Overall survival (months)"
    assert therapy[1] == ["Trabectedin group"]
    assert therapy[7] == ["Best supportive care group"]
    obs = therapy[2:7] + therapy[8:11]
    assert [row[1] for row in obs] == ["EMCS"] * 2 + ["MCS"] * 6
    assert tuple(float(row[6].strip("*")) for row in obs) == OS
    assert tuple("*" not in row[6] for row in obs) == DIED
    assert [row[3:5] for row in obs[:2]] == [["13.0", "SD"], ["7.4", "SD"]]
    print("Both publisher Table 2 transcriptions verified")


def audit():
    sources = json.loads((HERE / "sources.json").read_text())
    with (HERE / "claims.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len({row["id"] for row in rows}) == len(rows)
    for row in rows:
        assert all(row.values())
        for key in [row["review"], *row["sources"].split()]:
            assert key in sources and len(sources[key]["sha256"]) == 64
    print(
        "Claim groups by status",
        dict(sorted(Counter(r["status"] for r in rows).items())),
    )
    if "--tables" in sys.argv:

        def online(key):
            url = sources[key]["url"]
            assert url.startswith("https://link.springer.com/article/")
            with urlopen(url, timeout=30) as result:
                return result.read()

        tables(online)
    elif len(sys.argv) > 1:
        tables(lambda k: (Path(sys.argv[1]) / k).read_bytes())
        for key, record in sources.items():
            data = (Path(sys.argv[1]) / key).read_bytes()
            assert hashlib.sha256(data).hexdigest() == record["sha256"], key
        print("All local source hashes verified")


if __name__ == "__main__":
    survival_check()
    audit()
