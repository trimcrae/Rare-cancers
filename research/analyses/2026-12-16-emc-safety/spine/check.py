"""Repeat tabulations offline. With a source directory also compare XML, HTML and hashes."""

import csv
import hashlib
import json
import statistics
import sys
from pathlib import Path

P = Path(__file__).resolve().parent


def read(k):
    with (P / (k + ".csv")).open(newline="") as f:
        return list(csv.reader(f))[1:]


def source_rows(src):
    from lxml import etree, html

    def text(e):
        return " ".join("".join(e.itertext()).split())

    d = etree.parse(src / "PMC3371325")
    tb = []
    for n in (2, 3, 4):
        rows = [
            [text(c) for c in e] for e in d.xpath(f'//table-wrap[@id="Tab{n}"]//tr')
        ]
        tb.append({r[0]: r[1:] for r in rows if r[0].isdigit()})
    f = [[i, *tb[0][i], *tb[1][i], *tb[2][i]] for i in map(str, range(1, 16))]
    r = [[text(c) for c in tr] for tr in html.parse(src / "lead2").xpath("//tr")][-16:]
    return f, r


def main():
    s = json.loads((P / "sources.json").read_text())
    checks = read("checks")
    assert {x[1] for x in checks} <= {
        x["doi"].lower() for x in s["identifiers"].values()
    }
    for i, x in enumerate(checks, 1):
        assert len(x) == 10 and all(x) and x[0] == f"spine-{i:02d}"
        assert x[2] in ("primary", "downstream", "secondary", "mixed_context")
        assert x[7] in (
            "compatible",
            "conflict_as_printed",
            "unresolved",
            "conditional",
        )
    rows = read("flucke")
    mec, emc = rows[:10], rows[10:]
    for group, ages, sizes, months, markers in [
        (
            mec,
            41.5,
            6.7,
            320,
            [(8, 10), (4, 7), (2, 8), (6, 8), (5, 10), (0, 4), (4, 6)],
        ),
        (
            emc,
            56.8,
            8.525,
            244,
            [(0, 5), (2, 5), (1, 4), (1, 5), (2, 5), (1, 5), (0, 0)],
        ),
    ]:
        assert (
            statistics.mean(int(x[1].split("/")[1].split()[0]) for x in group) == ages
        )
        assert statistics.mean(float(x[3]) for x in group if x[3] != "NA") == sizes
        obs = [int(x[5].split(",")[0]) for x in group if x[5] != "NA"]
        assert sum(obs) == months and len(obs) == len(group) - 1
        assert [
            (sum("+" in x[i] for x in group), sum(x[i] != "nd" for x in group))
            for i in range(7, 14)
        ] == markers
    assert statistics.median(obs) == 9
    assert [x[4] for x in emc] == ["R0", "R0", "NT", "RX", "RM"]
    assert [x[0] for x in rows if "lung" in x[6].lower()] == ["5", "8", "9", "15"]
    assert [x[0] for x in rows if "LN" in x[6]] == ["8", "9", "13"]

    def ids(group, *cols):
        return [int(x[0]) for x in group if any(x[j] == "+" for j in cols)]

    assert ids(mec, 14) == [1, 2, 6] and sum(x[14] in ["+", "−"] for x in mec) == 9
    assert ids(emc, 14) == [11, 13, 14] and ids(emc, 14, 17) == [11, 12, 13, 14]
    assert ids(emc, 15, 16, 17) == [11, 12, 13, 15] and ids(emc, 17) == [12]
    assert emc[3][15:] == ["×"] * 3 and emc[-1][15:] == ["+", "−", "−"]
    rekhi = read("rekhi")
    assert len(rekhi) == 16 and [x[0] for x in rekhi if x[2] == "F"] == [
        "8",
        "9",
        "12",
        "13",
    ]
    assert sum(x[2] == "M" for x in rekhi) == 12 and round(13 / 3, 1) == 4.3
    ages = [int(x[1]) for x in rekhi]
    assert (min(ages), max(ages), statistics.median(ages), sum(ages)) == (
        17,
        72,
        47.5,
        777,
    )
    assert [x[0] for x in rekhi if "INI1+" not in x[4]] == ["12", "14", "15", "16"]
    assert [x[0] for x in rekhi if x[0].startswith("*")] == ["*5", "*10"]
    assert [
        sum(t in x[4] for x in rekhi)
        for t in (
            "NSE+",
            "S100",
            "S100P-",
            "SMA",
            "P63-",
            "AE1/AE3",
            "EMA",
            "EMA-Focal+",
            "EMA-",
        )
    ] == [13, 15, 5, 3, 2, 9, 12, 1, 11]
    assert 5 * 4 == 20 and round(100 * 35 / 76) == 46 and round(100 * 40 / 83) == 48
    assert (
        52 + 24 + 14 + 2 + 1 == 93 and 25 + 29 == 54 and 19 + 27 == 46 and 34 + 8 == 42
    )
    if len(sys.argv) > 1:
        src = Path(sys.argv[1])
        for k, m in s["items"].items():
            if "sha256" in m:
                assert (
                    hashlib.sha256((src / k).read_bytes()).hexdigest() == m["sha256"]
                ), k
        assert source_rows(src) == (rows, rekhi)
        for k in ("update", "efix", "upd2", "upd3", "upd4"):
            assert json.loads((src / k).read_text())["message"]["total-results"] == 0
        for k, anchors in {
            "PMC13548305": [
                "82-year-old female",
                "3-year follow-up",
                "tibial allograft",
            ],
            "PMC4274445": [
                "left epidural space",
                "intradural spinal mass",
                "asymptomatic 12 months",
                "epithelioid sarcoma",
            ],
            "PMC4587080": [
                "68x12mm",
                "20 Gy in 5 fractions",
                "greater than 10 cm",
                "negative for keratin",
            ],
            "PMC10916849": [
                "extradural and densely adherent",
                "asymptomatic 12 months",
            ],
            "PMC11969337": [
                "No obvious tumor tissue was observed intradural",
                "deficits present at admission",
            ],
            "pmc384": [
                "4 EMCS",
                "proximal-type epithelioid sarcoma",
                "keratin expression",
            ],
            "tcfabs": ["t(9;15) and t(9;3) respectively"],
            "lead2": ["13 males and 3 females", "t (9; 15)"],
        }.items():
            for t in anchors:
                assert t.lower() in (src / k).read_text().lower(), (k, t)
        print("Verified files, both tables and source anchors")
    print(len(checks), "claim comparisons, 15 + 16 table rows checked")


if __name__ == "__main__":
    main()
