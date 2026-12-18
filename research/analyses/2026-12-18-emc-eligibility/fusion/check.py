"""Run offline. Optional raw directory replay requires openpyxl."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
data = json.loads((base / "sources.json").read_text())
items = data["items"]
ids = ["43094271", "40676318"]
assert set(data["identifiers"]) == set(ids)
assert (base / "plan.txt").read_text().splitlines()[-2:] == ids


def load(name, header, n):
    with (base / name).open() as f:
        csvfile = csv.DictReader(f)
        assert csvfile.fieldnames == header.split()
        rows = list(csvfile)
    assert len(rows) == n and all(None not in r and all(r.values()) for r in rows)
    return rows


checks = load(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
    24,
)
coverage = load("coverage.csv", "record area locator assessment outcome", 13)
for n, row in enumerate(checks, 1):
    assert row["root"] == row["id"] == f"f27-{n:02}"
    assert row["report"] == "pmid:" + ids[int(n > 19)]
for pmid in ids:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + pmid} == {
        "text",
        "results",
        "tables",
        "figures",
        "supplements",
        "linked sources",
    }
for k, v in items.items():
    assert v["url"].startswith("https://") and v["status"] == 200
    assert len(v["sha256"]) == 64 and v["bytes"] > 0
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        b = (raw / k).read_bytes()
        assert len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"], k
assert 24 / 78 < 1 / 3 < 30 / 85
assert 2984 - 600 - 149 == 2235 and 789 - 269 - 117 == 403
assert 177 + 37 + 11 + 3 == 228 == 237 - 9
assert round(100 * 110 / 2310, 1) == 4.8
if len(sys.argv) > 1:
    import openpyxl

    def sheets(name):
        with (raw / name).open("rb") as f:
            wb = openpyxl.load_workbook(f, data_only=True, read_only=True)
            return [
                [[str(x).strip() if x is not None else "" for x in r] for r in t.values]
                for t in wb
            ]

    t1, t2, t3, t4, t5 = sheets("GCC-65-e70200-s001.xlsx")
    a = [r for r in t1[10:] if r[3]]
    b = [r for r in t2[11:] if r[1]]
    c = [r for r in t4[10:] if r[3]]
    assert len(a) == 2235 and len({r[1] for r in a}) == 228
    assert len(b) == 403 and {r[3] for r in a} == {r[1] for r in b}
    assert [r for r in a if r[2] == "EMCS"] == t1[326:331]
    assert [r[15] for r in t1[326:331]] == ["/", "N", "N", "/", "YY"]
    assert [r for r in a if "NR4A3" in r[3]] == [t1[330]]
    assert t1[330][1:6] == ["44", "EMCS", "TFG--NR4A3", "3:100744931:+", "9:99828041:+"]
    for row, count, exact in zip(t1[326:330], [64, 77, 143, 59], [63, 71, 75, 50]):
        occurrences = [r for r in a if r[3] == row[3]]
        assert len(occurrences) == count and all(r[15] != "YY" for r in occurrences)
        assert sum(r[4:6] == row[4:6] for r in occurrences) == exact
    assert t2[367][1:3] == ["TFG--NR4A3", "1"] and t2[367][8] == "38"
    assert t4[195][13:16] == ["true"] * 3
    assert t5[11][1:4] == ["TFG::NR4A3", "Extraskeletal myxoid chondrosarcoma", "1"]
    assert (
        len(c) == 1256
        and len({r[3] for r in c}) == 348
        and len({r[1] for r in c}) == 225
    )
    assert Counter(r[4] for r in c) == {"YY": 100, "Y": 103, "N": 1053}
    assert Counter(r[13:16].count("true") for r in c if r[4] == "YY") == {
        1: 44,
        2: 14,
        3: 42,
    }
    assert [sum(r[j] == "Y" for r in a) for j in range(28, 32)] == [118, 34, 114, 632]
    assert (
        sum(r[19] == "Y" for r in a) == 1069 and sum(r[13] == "FP" for r in a) == 1199
    )
    names = {r[3] for r in a if "Y" in r[28:32]}
    assert (
        len(names) == 81
        and len(names - {r[3] for r in a if r[15] in ("YY", "Y")}) == 48
    )
    assert names - {r[1] for r in b if "Y" in r[22:26]} == {"RIPK1--SERPINB9"}
    pairs = {r[1].replace("::", "--"): int(r[3]) for r in t5[5:22]}
    cases = {r[1] for r in a if r[3] in pairs}
    assert len(pairs) == 17 and sum(pairs.values()) == len(cases) == 28
    assert set(pairs) - {r[3] for r in a} == {"TP53--ITGA11", "SENP3--TSC2"}
    other = [r for r in a if r[1] in cases and r[3] not in pairs]
    assert len(other) == 350 and {r[1] for r in other if "Y" in r[28:32]} == cases
    assert Counter(r[15] for r in other) == {"YY": 4, "Y": 14, "N": 170, "/": 162}
    counts = sorted(Counter(r[1] for r in other).values())
    assert [counts[j] for j in (0, 13, 14, 27)] == [2, 10, 12, 29]
    hits = []
    for i in range(2, 14):
        tabs = sheets("esm" + str(i))
        if i == 2:
            assert len({r[0] for r in tabs[0][1:]}) == 2200
            assert tabs[0][941][:8] == [
                "2186",
                "M",
                "64",
                "FFPE",
                "Soft tissue",
                "Solid",
                "Molecular only",
                "",
            ]
            assert tabs[0][938][7] == "Myxoid chondrosarcoma" and not tabs[0][938][9]
        for j, tab in enumerate(tabs, 1):
            hits.extend(
                (i, j, k) for k, r in enumerate(tab, 1) if "NR4A3" in " ".join(r)
            )
    assert hits == [(2, 1, 942), (3, 2, 511)]
print(len(checks), len(coverage), len(items))
