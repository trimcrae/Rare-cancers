"""Verify printed margins, Fisher tests and joint counts."""

import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from math import comb, erfc, sqrt
from pathlib import Path

here = Path(__file__).resolve().parent


def read(f):
    return list(csv.DictReader((here / (f + ".csv")).open()))


def verify(f, rows):
    if "--create" in sys.argv:
        with (here / (f + ".csv")).open("w") as out:
            w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    assert rows == read(f), f


def fish(n, x, m, N=133):
    # Two-sided conditional test with probability ordering and exact integer comparison.
    if not (0 <= x <= min(n, m) and n - x <= N - m):
        return None

    def wt(i):
        return comb(m, i) * comb(N - m, n - i)

    cutoff = wt(x)
    return sum(
        wt(i) for i in range(max(0, n + m - N), min(n, m) + 1) if wt(i) <= cutoff
    ) / comb(N, n)


def displayed(p, s):
    return p is not None and (p > 0.999 if s == ">0.999" else f"{p:.3f}" == s)


def numbers(s):
    return s.split()[0]


def printable(node):
    return " ".join(" ".join(node.itertext()).split())


def source(raw, meta):
    for k, v in meta["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"]
    t = ET.parse(raw / "xml")
    assert len(t.findall(".//supplementary-material")) == 0
    assert "10/HPF for SAMHD1 and 9/HPF" in printable(t.getroot())
    assert [
        t1.findtext("label")
        for t1 in t.iter("fig")
        if "g02" in str(t1.find("graphic").attrib)
    ] == ["Figure 3."]
    txt = [
        subprocess.check_output(["pdftotext", "-layout", str(raw / name), "-"])
        for name in ("pdf", "pdf2")
    ]
    assert txt[0] == txt[1]
    body = " ".join(txt[0].decode().split())
    for s in [
        "Extraskeletal myxoid chondrosarcoma 1 0 (0.0) >0.999 1 (100.0) 0.436",
        "47 (82.5) 10 (17.5)",
        "13 (17.1) 63 (82.9)",
        "42 (31.6) 32 (24.1) 59 (44.4)",
        "48 (40.0) 72 (60.0)",
        "50 (49.0) 52 (51.0)",
    ]:
        assert s in body, s
    assert not ET.parse(raw / "pm").findall(".//CommentsCorrections")
    assert json.loads((raw / "pmwords").read_text())["esearchresult"]["idlist"] == [
        "41078716"
    ]
    assert json.loads((raw / "notices").read_text())["message"]["total-results"] == 0
    assert not json.loads((raw / "cr").read_text())["message"].get("relation")
    tables = [
        [[printable(k) for k in tr] for tr in tb.iter("tr")]
        for tb in t.iter("table-wrap")
    ]
    inp = [
        {
            "row": str(i),
            "n": r[1],
            "sam": numbers(r[2]),
            "sam_pct": r[2].split()[1][1:-1],
            "p_sam": r[3],
            "atm": numbers(r[4]),
            "atm_pct": r[4].split()[1][1:-1],
            "p_atm": r[5],
        }
        for i, r in enumerate(tables[0][3:], 4)
    ]
    verify("histology", inp)
    assert [[numbers(r[1]), numbers(r[2])] for r in tables[1][3:]] == [
        ["47", "10"],
        ["13", "63"],
    ]
    out = []
    for i, r in enumerate(tables[2][4:], 5):
        if not r[1]:
            continue
        out.append(
            dict(
                row=str(i),
                **{
                    name: numbers(r[j])
                    for name, j in zip(
                        [
                            "n",
                            "sam",
                            "neg_sam",
                            "atm",
                            "neg_atm",
                            "both",
                            "single",
                            "neither",
                        ],
                        (1, 2, 3, 5, 6, 8, 9, 10),
                    )
                },
            )
        )
    verify("groups", out)


def evaluate():
    data = read("histology")
    assert len(data) == 19 and sum(int(r["n"]) for r in data) == 133
    assert [sum(int(r[k]) for r in data) for k in ("sam", "atm")] == [59, 58]
    assert [int(data[-1][k]) for k in ("n", "sam", "atm")] == [1, 0, 1]

    def fits(m, k):
        return sum(
            displayed(fish(int(r["n"]), int(r[k]), m), r["p_" + k]) for r in data
        )

    for k in ["sam", "atm"]:
        for r in data:
            assert abs(float(r[k + "_pct"]) - 100 * int(r[k]) / int(r["n"])) <= 0.050001
        assert [m for m in range(134) if fits(m, k) == 19] == (
            [59] if k == "sam" else [58]
        )
        assert fits(60 if k == "sam" else 57, k) == (6 if k == "sam" else 11)
    rows = [list(map(int, r.values())) for r in read("groups")]
    assert rows[0] == [5, 133, 59, 74, 57, 76, 42, 32, 59]
    mismatches = []
    for i, n, s, sn, a, an, b, u, w in rows:
        assert s + sn == a + an == b + u + w == n
        if a + s != 2 * b + u:
            mismatches.append((i, 2 * b + u - s, a))
    assert mismatches == [(21, 51, 48), (28, 52, 50)]
    for start, end in [
        (7, 8),
        (10, 11),
        (13, 16),
        (18, 19),
        (21, 22),
        (24, 25),
        (27, 28),
        (30, 31),
        (33, 34),
        (36, 37),
    ]:
        pooled = [sum(x) for x in zip(*(r[1:] for r in rows if start <= r[0] <= end))]
        assert pooled[:3] + pooled[5:] == rows[0][1:4] + rows[0][6:]
        assert pooled[3] == {21: 54, 27: 55}.get(start, 57)
    assert 47 + 10 + 13 + 63 == 133 and 47 + 13 == 60 and 47 + 10 == 57
    # Figure 3, manual readings of upper and lower rows.
    for s, a, b, u, w in [(59, 57, 47, 23, 63), (59, 57, 47, 23, 63)]:
        assert b + u + w == 133 and 2 * b + u == 117 and s + a == 116
    assert round(fish(13, 6, 54), 3) == 0.769 and fish(13, 6, 57) == 1
    for m in (55, 57):
        chi2 = 133 * (5 * 133 - m * 31) ** 2 / (31 * 102 * m * (133 - m))
        assert round(erfc(sqrt(chi2 / 2)), 3) == 0.001
    print(
        "All 133 samples accounted for under different assignments. No common two-marker table."
    )


if __name__ == "__main__":
    meta = json.loads((here / "sources.json").read_text())
    if len(sys.argv) > 1:
        source(Path(sys.argv[1]), meta)
    evaluate()
