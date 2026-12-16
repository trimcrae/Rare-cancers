"""Check derived counts, then optionally compare to a pinned archive. Python 3.10+."""

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET


def compact(node):
    return " ".join("".join(node.itertext()).split())


def extract(raw):
    """Reduce the two source tables to the measures used in this check."""
    foot = ET.parse(raw / "PMC3253054")
    grade = ET.parse(raw / "PMC2987713")
    rows = [
        [compact(c) for c in r]
        for r in foot.findall(".//table-wrap[@id='T1']//tbody/tr")
    ]
    assert [int(r[0]) for r in rows] == list(range(1, 15))
    assert all(len(r) == 16 for r in rows)
    assert rows[12][3:5] == ["ESMCS", "4"] and rows[12][6:9] == ["I-B", "1", "B"]
    assert rows[12][9:] == ["wide", "Yes", "No", "Yes", "12", "AWD", "PT"]
    assert rows[7][3] == "CSSP"
    ages = [int(r[1]) for r in rows]
    a = {
        "age_sum_min_max": [sum(ages), min(ages), max(ages)],
        "male_count": sum(r[2] == "M" for r in rows),
        "months_in_case_order": [int(r[13]) for r in rows],
    }
    for label, col, value in [
        ("planned", 15, "PT"),
        ("rt", 12, "Yes"),
        ("chemotherapy", 11, "Yes"),
        ("wide", 9, "wide"),
        ("additional", 9, "ad"),
        ("amputation", 9, "amp"),
        ("no_operation", 9, "no op"),
        ("limb_preservation", 10, "Yes"),
        ("DOD", 14, "DOD"),
        ("DOC", 14, "DOC"),
        ("AWD", 14, "AWD"),
        ("SS", 3, "SS"),
        ("CCS", 3, "CCS"),
        ("RMS", 3, "RMS"),
        ("small", 8, "S"),
        ("grade3", 7, "3"),
    ]:
        a[label] = [int(r[0]) for r in rows if r[col] == value]
    a["plantar_n_small"] = [
        sum(r[4] in "24" for r in rows),
        sum(r[4] in "24" and r[8] == "S" for r in rows),
    ]
    a["dorsal_n_small"] = [
        sum(r[4] == "3" for r in rows),
        sum(r[4] == "3" and r[8] == "S" for r in rows),
    ]

    def table(k):
        return [
            [compact(c) for c in r]
            for r in grade.findall(f".//table-wrap[@id='T{k}']//tr")
        ]

    t1, t4, t5, t6 = map(table, [1, 4, 5, 6])
    assert "Extraskeletal myxoid" in t1[14][0] and t1[14][1] == "1"
    assert "Extraskeletal myxoid" in t5[10][0] and t5[10][1:] == ["1", "2", "3"]
    assert "Myxoid chondrosarcoma" in table(2)[0][0]
    b = {
        "histologies": [int(r[1]) for r in t1[1:] if r[1].isdigit()],
        "discordant_by_row": [int(r[1]) for r in t5[1:]],
        "discordant_FNCLCC1": sum(int(r[1]) for r in t5[1:] if r[2] == "1"),
    }
    assert all(r[3] == "3" and r[2] in ("1", "2") for r in t5[1:])
    for k, t in [("combined", t6[2:5]), ("total", t4[2:5]), ("localized", t4[9:12])]:
        b[k] = [int(n) for r in t for n in re.findall(r"n=(\d+)", " ".join(r))]
    for name in ("POG", "FNCLCC"):
        b[name] = [
            int(re.search(rf"(\d+) {name}-G{j}", compact(grade.find("body")))[1])
            for j in (1, 2, 3)
        ]
    return {"foot": a, "grades": b}


def survival(t, cases, events):
    probability = 1.0
    for m in sorted({t[i] for i in cases & events if t[i] <= 60}):
        risk = sum(t[i] >= m for i in cases)
        deaths = sum(t[i] == m for i in cases & events)
        probability *= 1 - deaths / risk
    return 100 * probability


def test_cases(a):
    ids = set(range(1, 15))
    times = dict(enumerate(a["months_in_case_order"], 1))
    planned = set(a["planned"])
    unplanned = ids - planned
    assert (len(planned), len(unplanned), a["male_count"]) == (9, 5, 10)
    assert a["age_sum_min_max"] == [501, 2, 67] and round(501 / 14, 1) == 35.8
    assert (sum(times.values()) / 14, min(times.values()), max(times.values())) == (
        56.5,
        6,
        170,
    )
    assert (len(a["SS"]), len(a["CCS"]), len(a["RMS"])) == (4, 2, 2)
    rt, chemo = map(set, [a["rt"], a["chemotherapy"]])
    assert rt == {1, 4, 12, 13} and len(chemo) == 5 and rt & chemo == {4}
    assert 4 in set(a["RMS"]) & set(a["grade3"])
    assert [len(rt - excluded) for excluded in (chemo, set(a["no_operation"]))] == [
        3,
        3,
    ]
    assert len(ids - set(a["grade3"]) - chemo - set(a["no_operation"])) == 7
    assert sorted(
        a["wide"] + a["additional"] + a["amputation"] + a["no_operation"]
    ) == sorted(ids)
    assert len(a["wide"] + a["additional"]) == 7 and len(a["amputation"]) == 6
    assert set(a["limb_preservation"]) == ids - set(a["amputation"])
    assert a["no_operation"] == [4] and 4 in planned
    assert a["plantar_n_small"] == [9, 4] and a["dorsal_n_small"] == [3, 0]
    small = set(a["small"])
    assert [len(x & small) for x in [planned, unplanned]] == [1, 4]
    # Exact two-sided test by probability ordering, conditioning on the two margins.
    weights = [math.comb(5, i) * math.comb(9, 5 - i) for i in range(6)]
    p = sum(w for w in weights if w <= weights[4]) / sum(weights)
    assert p < 0.05
    print(f"Small tumors, planned 1/9 vs unplanned 4/5. Fisher two-sided p={p:.5f}")
    died = set(a["DOD"])
    other = set(a["DOC"])
    assert died == {1, 2, 4, 9} and other == {8} and 13 in a["AWD"]
    assert sum(times[i] for i in died | other) / 5 == 13.8
    assert min(times[i] for i in died | other) == 6
    assert (37.5 + 4 * 10.5) / 5 > 13.85  # conservative rounding bounds
    groups = [ids, planned, unplanned]
    for events, expected in [
        (died, [66.8, 65.6, 60.0]),
        (died | other, [61.2, 58.3, 60.0]),
    ]:
        result = [survival(times, g, events) for g in groups]
        print("Conditional 60-month KM, all/PT/UT, deaths", sorted(events), result)
        assert [round(n, 1) for n in result] == expected
    latest = set(range(10, 15))
    assert not (latest & (died | other)) and sum(times[i] >= 60 for i in latest) == 3
    assert survival(times, latest, died) == 100


def test_grades(b):
    assert sum(b["histologies"]) == sum(b["combined"]) == 130
    assert sum(b["discordant_by_row"]) == b["combined"][1] == 44
    assert b["discordant_FNCLCC1"] == 3
    for j, name in enumerate(["POG", "FNCLCC"]):
        local = b["localized"][j::2]
        metastatic = b[name]
        combined = [x + y for x, y in zip(local, metastatic)]
        printed = b["total"][j::2]
        assert sum(local) == 102 and sum(metastatic) == 28 and sum(printed) == 132
        assert combined[-1] == sum(b["combined"][1 + j :])
        print(name, "Table 4a", printed, "Table 4b + metastatic", combined)


def archive(raw, data):
    for path, entry in json.loads(Path("sources.json").read_text()).items():
        if "sha256" in entry:
            contents = (raw / path).read_bytes()
            assert hashlib.sha256(contents).hexdigest() == entry["sha256"], path
    assert extract(raw) == data
    for key in ("PMC3253054", "PMC2987713"):
        assert (
            json.loads((raw / (key + ".xupdates")).read_text())["message"][
                "total-results"
            ]
            == 0
        )
        assert ET.parse(raw / (key + ".medxml")).find(".//CommentsCorrections") is None
    pages = []
    for pdf in ("journal.pdf", "PMC3253054.pdf"):
        pages.append(
            subprocess.check_output(["pdftotext", "-layout", str(raw / pdf), "-"])
        )
    assert pages[0].split() == pages[1].split()
    text = pages[0].decode()
    rows = [
        line.split()
        for line in text.splitlines()
        if re.match(r"^\s*\d+\s+\d+\s+[MF]\s+", line)
    ]
    assert len(rows) == 14
    assert [int(r[0]) for r in rows if r[-4] == "Yes"] == data["foot"]["rt"]
    assert [int(r[-3]) for r in rows] == data["foot"]["months_in_case_order"]
    assert (
        "Radiation therapy was administered to" in text
        and "2 patients. Only one" in text
    )
    with tempfile.TemporaryDirectory(dir=raw) as d:
        subprocess.run(
            [
                "pdfimages",
                "-f",
                "3",
                "-l",
                "3",
                str(raw / "PMC3253054.pdf"),
                str(Path(d) / "panel"),
            ],
            check=True,
        )
        for k, width, height, x in [(0, 1911, 1117, 575), (1, 1922, 1122, 581)]:
            photo = (Path(d) / f"panel-00{k}.ppm").read_bytes().split(b"\n", 3)
            assert photo[:3] == [b"P6", f"{width} {height}".encode(), b"255"]
            pixels = photo[-1][3 * x :: 3 * width]
            # Stroke bands at month 60. The lighter UT stroke overlays a grid line.
            bands = runs([v < 205 for v in pixels])
            strokes = [(i, j) for i, j in bands if 300 < i < 700 and j - i >= 5]
            assert len(strokes) == 2
            compare_plot(k, [(i + j) / 2 for i, j in strokes])


def runs(mask):
    starts = [
        i for i, value in enumerate(mask) if value and (i == 0 or not mask[i - 1])
    ]
    ends = [
        i
        for i, value in enumerate(mask)
        if value and (i == len(mask) - 1 or not mask[i + 1])
    ]
    return zip(starts, ends)


def compare_plot(k, centers):
    zero, one = [(949, 37), (981, 29)][k]
    result = [(zero - y) / (zero - one) for y in centers]
    assert all(
        abs(v - w) < 0.01 for v, w in zip(result, [(0.635, 0.4), (0.656, 0.6)][k])
    )
    print("Figure", k + 1, "approximate plotted PT/UT", result)


if __name__ == "__main__":
    data = json.loads(Path("measurements.json").read_text())
    test_cases(data["foot"])
    test_grades(data["grades"])
    compare_plot(0, [371, 584])
    compare_plot(1, [356.5, 410.5])
    with Path("checks.csv").open(encoding="utf-8", newline="") as f:
        checks = list(csv.DictReader(f))
    assert len({row["id"] for row in checks}) == len(checks)
    assert all(all(row.values()) for row in checks)
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]), data)
    print(
        len(checks),
        "checks catalogued. Arithmetic passed.",
        "Archive verified." if len(sys.argv) > 1 else "",
    )
