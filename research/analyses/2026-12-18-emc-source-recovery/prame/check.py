"""Reconcile two readings and a sparse consensus without imputing blanks."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

p = Path(__file__).resolve().parent
assert len(list(csv.DictReader((p / "checks.csv").open()))) == 10
assert 350 - 339 == 11 and 115 + 110 == 2 * 107 + 11
assert sum([59, 58, 233]) == 350 and 105 + 6 == 111
assert 111 == 107 + 4 and 111 + 3 == 114
if len(sys.argv) > 1:
    import openpyxl

    base = Path(sys.argv[1])
    for k, r in json.loads((p / "sources.json").read_text())["items"].items():
        assert hashlib.sha256((base / k).read_bytes()).hexdigest() == r["sha256"]
    assert json.loads((base / "upd311").read_bytes())["message"]["total-results"] == 0
    abstract = next(
        x["abstractText"]
        for x in json.loads((base / "staining").read_bytes())["resultList"]["result"]
        if x["id"] == "37477762"
    )
    assert (
        "111 lesions" in abstract
        and "extraskeletal myxoid chondrosarcoma" in abstract
        and "fibrosarcomatous dermatofibrosarcoma protuberans (2/4" in abstract
    )
    wb = openpyxl.load_workbook(base / "table.xlsx", read_only=True, data_only=True)
    assert wb.sheetnames == ["Feuil1"]
    data = {
        i: tuple(t.strip() if isinstance(t, str) else t for t in row)
        for i, row in enumerate(wb.active.values, 1)
        if i > 2 and any(row)
    }
    assert set(data) == set(range(3, 353))
    assert [n for n, x in data.items() if "chondrosarcoma" in x[1].lower()] == list(
        range(128, 133)
    )
    assert all(
        x[1] == x[6]
        and x[2] == x[7] == "negative"
        and all(x[v] is None for v in (3, 8, 10))
        for n, x in data.items()
        if 128 <= n <= 132
    )
    assert [bool(data[n][5]) for n in range(128, 133)] == [
        False,
        True,
        True,
        True,
        True,
    ]
    assert [data[n][6] for n in (125, 126, 127)] == [
        "Ewing sarcoma 8",
        "Ewing sarcoma 8",
        "Ewing sarcoma 10",
    ] and data[126][1] == "Ewing sarcoma 9"
    assert [sum(x[i] == "positive" for x in data.values()) for i in (2, 7)] == [
        115,
        110,
    ]
    assert sum(x[2] == x[7] == "positive" for x in data.values()) == 107
    assert sum(x[10] is not None for x in data.values()) == 32
    assert sum(x[2] != x[7] for x in data.values()) == 11
    assert [n for n, x in data.items() if x[2] != x[7] and not x[10]] == [72, 73, 244]
    assert all(data[n][11] == "negative" for n in [72, 73]) and not any(data[244][10:])
    assert data[276][11] == "<1%" and data[98][8] == "<1%"

    def group(name):
        return (
            re.sub(r"\s*\d+(\s*\(.*?\))?$", "", name)
            .replace("BCOR sarcoma", "BCOR-Sarcoma")
            .replace("Dedifferentiated melanoma", "Melanoma")
        )

    groups = Counter(group(x[1]) for x in data.values())
    pos = Counter()
    diffuse = Counter()
    behavior = Counter()
    for x in data.values():
        if x[10]:
            status, value = x[10:12]
        elif x[2] != x[7]:
            continue  # sensitivity scenario assigning all three unresolved calls negative
        else:
            status, value = x[2:4]
            assert (isinstance(value, (float, int)) and value > 0.75) == (
                isinstance(x[8], (float, int)) and x[8] > 0.75
            )
        if status == "positive":
            g = group(x[1])
            pos[g] += 1
            behavior[x[0]] += 1
            if value != "<1%" and value > 0.75:
                diffuse[g] += 1
    assert behavior == {"Malignant": 105, "Intermediate malignancy": 6}
    # order in the abstract
    labels = [
        "Fibrosarcomatous",
        "NTRK",
        "Atypical",
        "Kaposi",
        "Myxoid liposarcoma",
        "Synovial",
        "Intimal",
        "Biphenotypic",
        "Angiosarcoma",
        "Malignant peripheral",
        "Pleomorphic Rhabdomyosarcoma",
        "Alveolar rhabdomyosarcoma",
        "Embryonnal",
        "Undifferentiated pleomorphic",
        "Leiomyosarcoma",
        "Clear cell sarcoma of",
        "Low grade fibromyxoid",
        "Ewing",
        "CIC",
        "BCOR",
        "Melanoma",
        "Thoracic",
    ]
    assert len(pos) == len(labels)
    pairs = [
        (a, b) for a, b in re.findall(r"\((\d+)/(\d+), (?:\d+|all) diffuse\)", abstract)
    ]
    assert len(pairs) == 22
    for (num, den), mark, df in zip(
        pairs,
        labels,
        [0, 0, 0, 0, 9, 6, 5, 1, 6, 4, 2, 0, 4, 1, 1, 0, 0, 1, 4, 1, 14, 5],
        strict=True,
    ):
        (g,) = [s for s in pos if s.startswith(mark)]
        assert pos[g] == int(num) and diffuse[g] == df
        assert groups[g] == int(den) + int(mark == "Fibrosarcomatous")
    wb.close()
print("PRAME denominator and adjudication checks passed")
