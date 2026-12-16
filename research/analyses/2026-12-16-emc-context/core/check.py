"""Check safety tables, printed percentages, S2 colors and timing constraints."""

import csv
import hashlib
import json
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTN = "hypertension"
NEUT = "neutrophil count decreased"
HAND = "palmar-plantar erythrodysesthesia syndrome"
ABSTRACT = "hypertension (7.4%) and neutropenia (16.7%)"
N = 54


def norm(s):
    return " ".join(unicodedata.normalize("NFKC", s).replace("–", "-").split())


def text(node):
    return norm(" ".join(node.itertext()))


def xml_rows(doc):
    t = doc.xpath("//table-wrap")[2]
    assert "N=54totalpatients" in text(t).replace(" ", "")
    assert "Worst grade that is at least possibly related" in text(t)
    assert [text(c) for c in t.xpath(".//tr")[1]][-3:] == [
        "Grade 2",
        "Grade 3",
        "Grade 4",
    ]
    rows = {}
    for row in t.xpath(".//tr"):
        fields = [text(c) for c in row]
        if len(fields) == 4 and any(x.isdigit() for x in fields[1:]):
            rows[fields[0].lower()] = tuple(int(x or 0) for x in fields[1:])
    return rows


def printed(page):
    """Recover columns by position in Table 3, journal page 284."""
    words = [
        (x, y, norm(w))
        for x, y, _, _, w, *_ in page.get_text("words")
        if 323 < x < 560 and 145 < y < 550
    ]
    assert [w for x, y, w in words if y < 155 and w.isdigit()] == ["2", "3", "4"]
    rows = {}
    for y in sorted({y for x, y, w in words if w.isdigit() and y > 155}):
        line = sorted((x, w) for x, v, w in words if abs(v - y) < 0.4)
        name = " ".join(w for x, w in line if x < 470).lower()
        if name.endswith("erythrodysesthesia"):
            assert any(w == "syndrome" and 8 < v - y < 11 for x, v, w in words)
            name += " syndrome"
        values = [0, 0, 0]
        for x, w in line:
            if x < 470:
                continue
            cols = [i for i, z in enumerate((473, 506, 542)) if abs(z - x) < 3]
            assert len(cols) == 1 and not values[cols[0]]
            values[cols[0]] = int(w)
        assert name not in rows or rows[name] == tuple(values)
        rows[name] = tuple(values)
    return rows


def s2_colors():
    return (HERE / "s2_rows.txt").read_text().strip()


def s2(raw):
    from itertools import product

    import numpy as np
    from bars import raster

    a = np.asarray(raster(raw / "ccr-21-2480_supps2.pdf", 0, 1762), dtype=int)
    # S2 legend read visually. Red denotes grade 2 or above.
    for x, threshold in product((341, 342, 343), (50, 60, 65, 70)):
        z = np.flatnonzero(np.ptp(a[:2220, x, :], axis=1) > threshold)
        bars = [g for g in np.split(z, np.where(np.diff(z) > 1)[0] + 1) if len(g) > 12]
        assert (
            len(bars) == 54
            and max(abs(np.diff([g.mean() for g in bars]) - 39.45)) < 1.6
        )
        rgb = a[[int(g.mean()) for g in bars], x]
        assert (abs(rgb[:, 0] - rgb[:, 2]) > 60).all()
        assert "".join("R" if r > b else "B" for r, _, b in rgb) == s2_colors()


def original(raw, table):
    import pymupdf
    from bars import verify_bars
    from lxml import etree

    for key, entry in json.loads((HERE / "sources.json").read_text()).items():
        assert (
            hashlib.sha256((raw / key).read_bytes()).hexdigest() == entry["sha256"]
        ), key
    for key in ("PMC8776602.2.xml", "PMC8776602"):
        d = etree.parse(str(raw / key))
        assert xml_rows(d) == table
        assert ABSTRACT in text(d.find(".//abstract"))
        body = text(d.getroot())
        for fragment in [
            "hypertension (9 patients, 11.1%) and neutropenia (4 patients, 7.4%)",
            "erythrodysesthesia (14 patients, 29.5%)",
            "14/54; 25.9%",
            "30 patients, 55.5%",
            "13 patients, 24%",
            "11 patients, 20.3%",
            "10 patients, 18.5%",
            "1 patient, 1.8%",
            "after 98 cycles",
            "after 10 cycles of therapy and remains on study after 99 cycles",
            "16 months (range, 4-78 months",
            "4.03",
        ]:
            assert fragment in body, (key, fragment)
    final = etree.parse(str(raw / "PMC8776602.2.xml"))
    baseline = final.xpath("//table-wrap")[0].xpath(".//tr")
    assert (
        text(baseline[10]) == "Diagnosis"
        and text(baseline[28]) == "Prior lines of therapy"
    )
    assert sum(int(text(row[1]).split()[0]) for row in baseline[11:28]) == 55
    assert text(baseline[18]) == "Extraskeletal myxoid chondrosarcoma 3"
    pub = etree.parse(str(raw / "ca_pub"))
    assert pub.find(".//PMID").text == "34716194"
    assert ABSTRACT in text(pub.find(".//Abstract"))
    assert not any(
        "errat" in n.get("RefType", "").lower()
        for n in pub.xpath("//CommentsCorrections")
    )
    assert not json.loads((raw / "ccor").read_text())["message"]["total-results"]
    with pymupdf.open(raw / "PMC8776602.2.pdf") as d:
        assert printed(d[5]) == table
        for i, terms in [
            (0, [ABSTRACT, "54 evaluable", "1-99"]),
            (1, ["28-day cycles", "4.03"]),
            (4, ["October 1, 2020", "after 99 cycles", "after 98 cycles"]),
            (5, ["9 patients, 11.1%", "14 patients, 29.5%", "14/54; 25.9%"]),
        ]:
            for s in terms:
                assert s in norm(d[i].get_text()), (i, s)
    with pymupdf.open(raw / "protocol.pdf") as d:
        assert "beginning April 1, 2018" in norm(d[45].get_text())
        assert "counting of the cycle days continues" in norm(d[28].get_text())
        assert "measurement criteria are met" in norm(d[64].get_text())
    reg = json.loads((raw / "cabok").read_text())["resultsSection"][
        "adverseEventsModule"
    ]
    other = {x["term"].lower(): x["stats"][0] for x in reg["otherEvents"]}
    assert [
        (other[v]["numAffected"], other[v]["numAtRisk"]) for v in (HTN, NEUT, HAND)
    ] == [(43, 54), (13, 54), (29, 54)]
    verify_bars(raw)
    s2(raw)


def check(table):
    assert len(table) == 30
    assert all(sum(v) >= 2 and len(v) == 3 and min(v) >= 0 for v in table.values())
    assert (
        table[HTN] == (21, 9, 0)
        and table[NEUT] == (7, 4, 0)
        and table[HAND] == (11, 3, 0)
    )
    assert sorted([sum(v[1:]) for v in table.values()], reverse=True)[:4] == [
        9,
        4,
        4,
        3,
    ]
    assert table["thromboembolic event"] == (0, 3, 1)
    assert (
        table["lipase increased"] == (1, 2, 1)
        and sum(v[2] for v in table.values()) == 2
    )
    assert (
        len(s2_colors()) == N
        and s2_colors()[0] == "R"
        and set(s2_colors()) == {"R", "B"}
    )
    assert s2_colors().count("R") == sum(table[HTN]) == 30
    assert [round(sum(table[v][1:]) * 100 / N, 1) for v in (HTN, NEUT)] == [16.7, 7.4]
    for count, pct in [(9, 11.1), (14, 29.5)]:
        assert all(round(count * 100 / k, 1) != pct for k in range(count, 56))
    for event, stated in [
        (HTN, 55.5),
        ("fatigue", 24),
        ("hypothyroidism", 20.3),
        (NEUT, 20.3),
        ("diarrhea", 18.5),
    ]:
        assert abs(100 * sum(table[event]) / N - stated) < 0.1
    assert [round(100 * x / N, 1) for x in [14, 29]] == [25.9, 53.7]
    assert [round(100 * x / y, 1) for x, y in [(20, 29), (10, 14)]] == [69.0, 71.4]
    # Hypothetical interval only. No patient-level dates are known.
    assert (98 - 10) * 28 == 2464 and (99 - 10) * 28 == 2492
    assert (98 - 10) * 28 > 78.5 * 31
    assert 99 * 28 > 86 * 31 + 3
    print(
        "30 safety rows, 54 supplement bars, alternative denominators and duration checks passed"
    )


if __name__ == "__main__":
    with (HERE / "grades.csv").open() as f:
        rows = csv.reader(f)
        assert next(rows) == ["event", "grade2", "grade3", "grade4"]
        table = {name: tuple(map(int, grades)) for name, *grades in rows}
    check(table)
    if len(sys.argv) > 1:
        original(Path(sys.argv[1]), table)
