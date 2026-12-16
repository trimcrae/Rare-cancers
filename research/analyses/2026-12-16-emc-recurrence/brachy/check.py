"""Published counts, timing bounds and citation checks for the Innsbruck HDR series."""

import csv
import hashlib
import html
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(p):
    return json.loads(p.read_bytes())


def txt(e):
    return " ".join(" ".join(e.itertext()).split())


def pct(x, y, d=0):
    return round(100 * F(x, y), d)


def upper(n, k, late, limit):
    # Maximize each event risk set before/after a common time boundary.
    # Tied failures telescope into the same product when deaths precede censoring.
    assert 1 <= late <= limit <= n and late <= k <= n
    a = n - (k - late)
    b = min(limit, a)
    return F(a, n) * F(b - late, b)


def numeric():
    # Figure 4 and Results
    assert (89 - 35, 54 - 10, 44 - 9) == (54, 44, 35)
    assert 19 + 16 == 30 + 4 + 1 == 13 + 21 + 1 == 13 + 22 == 17 + 15 + 2 + 1 == 35
    assert 2 + 5 + 2 == 9 and 30 + 3 == 33 and 35 - 33 == 2
    assert 15 + 4 + 1 == 20 and pct(20, 35) == 57
    # Table 3 counts in displayed sequence, then Table 4 partitions
    hist = [11, 9, 6, 2, 2, 2, 1, 1, 1]
    assert sum(hist) == 35 and sum(hist[3:]) == 9 and hist[3] == 2
    groups = [
        ([1, 2, 2, 1], [17, 15, 2, 1]),
        ([4, 1, 1, 0], [11, 9, 6, 9]),
        ([3, 3, 0], [28, 5, 2]),
        ([2, 4], [11, 24]),
        ([1, 5], [13, 22]),
        ([2, 4, 0], [11, 15, 9]),
    ]
    for x, n in groups:
        assert (
            sum(n) == 35
            and sum(x) == 6
            and all(a <= b for a, b in zip(x, n, strict=True))
        )
    assert groups[1][1] == hist[:3] + [sum(hist[3:])]
    assert [pct(x, n) for x, n in zip(*groups[1], strict=True)] == [36, 11, 17, 0]
    # All six assigned local events exhaust the count without EMC.
    assert 6 - sum(groups[1][0][:3]) == 0 and groups[1][1][3] - groups[1][0][3] == 9
    for i, t in enumerate(
        (
            [6, 13, 100, 100],
            [36, 11, 17, 0],
            [11, 60, 0],
            [18, 17],
            [8, 23],
            [18, 27, 0],
        )
    ):
        assert [pct(x, n) for x, n in zip(*groups[i], strict=True)] == t
    assert (pct(25, 28), pct(27, 30), pct(2, 5)) == (89, 90, 40)
    assert pct(29, 35, 1) == F(829, 10) and pct(33, 35) == 94
    assert [i for i in range(36) if pct(35 - i, 35, 1) == F(943, 10)] == [2]
    assert (pct(28, 35), pct(23, 35)) == (80, 66)
    # Allow between zero and all local failures to coincide with distant disease.
    assert [
        (
            min(35 - x - y + i for i in range(x + 1)),
            max(35 - x - y + i for i in range(x + 1)),
        )
        for x, y in [(2, 5), (6, 6)]
    ] == [(28, 30), (23, 29)]
    # Backup check. For a discrete count k, how many of 35 give printed percent p?
    assert [[k for k in range(36) if pct(k, 35) == p] for p in (6, 14, 17)] == [
        [2],
        [5],
        [6],
    ]
    # Figure 5, read clockwise from upper thigh, rounded nearest with ties allowed.
    slices = [44, 10, 17, 11, 7, 6, 5]
    assert sum(slices) == 100

    def possible(n):
        choices = [
            [k for k in range(n + 1) if abs(F(100 * k, n) - v) <= F(1, 2)]
            for v in slices
        ]
        return any(sum(row) == n for row in product(*choices))

    assert min(n for n in range(1, 101) if possible(n)) == 82
    # Conditional bounds if median contact time and failure times use the same origin.
    limit = 35 - (35 // 2 + 1)
    assert limit == 17
    assert upper(35, 6, 3, limit) == F(32, 35) * F(14, 17)
    assert max(upper(35, 6, k, limit) for k in range(3, 7)) == F(448, 595)
    assert upper(35, 2, 1, limit) == F(34, 35) * F(16, 17)
    assert upper(35, 6, 1, limit) < F(8285, 10000)
    # Maximum with just the final event known to be late.
    print(
        "KM upper bounds if follow-up assumptions hold:",
        *[
            round(float(100 * v), 3)
            for v in [
                upper(35, 6, 3, limit),
                upper(35, 2, 1, limit),
                upper(35, 6, 1, limit),
            ]
        ],
    )


def archive(raw, m):
    for k, r in m["files"].items():
        if "sha256" in r:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k
    assert m["files"]["pmc.pdf"]["sha256"] == m["files"]["publisher.pdf"]["sha256"]
    a = ET.parse(raw / "main.xml")
    assert (
        a.findtext('front/article-meta/article-id[@pub-id-type="doi"]')
        == m["primary"]["doi"]
    )
    assert not a.findall(".//supplementary-material") and len(a.findall(".//fig")) == 7
    table = [
        [[txt(cell) for cell in tr] for tr in tb.iter("tr")]
        for tb in a.iter("table-wrap")
    ]
    assert table[2][4] == ["extraskeletal myxoid chondrosarcoma", "2 (6)"]
    assert [int(row[1].split()[0]) for row in table[2][1:]] == [
        11,
        9,
        6,
        2,
        2,
        2,
        1,
        1,
        1,
    ]
    assert table[3][7:10] == [
        ["UPS", "1 (11)", "8 (89)", "9"],
        ["Myxofibrosarcoma", "1 (17)", "5 (83)", "6"],
        ["Other entities", "-", "9 (100)", "9"],
    ]

    def as_int(cell):
        return 0 if cell == "-" else int(cell.split()[0])

    rows = [r for r in table[3] if r[-1].isdigit()]
    assert [(as_int(r[1]), int(r[-1])) for r in rows] == [
        (1, 17),
        (2, 15),
        (2, 2),
        (1, 1),
        (4, 11),
        (1, 9),
        (1, 6),
        (0, 9),
        (3, 28),
        (3, 5),
        (0, 2),
        (2, 11),
        (4, 24),
        (1, 13),
        (5, 22),
        (2, 11),
        (4, 15),
        (0, 9),
        (5, 33),
        (1, 9),
    ]
    for r in rows:
        assert as_int(r[1]) + as_int(r[2]) == int(r[-1])
        for cell in r[1:3]:
            if cell != "-":
                assert pct(as_int(cell), int(r[-1])) == int(
                    re.search(r"\((\d+)\)", cell)[1]
                )
    prose = "11% for myxofibrosarcoma and 17% for undifferentiated pleomorphic sarcoma"
    assert prose in txt(a.find("front/article-meta/abstract"))
    sec = txt(a.findall("body/sec")[3])
    for s in [
        prose,
        "At a median of 3.9 years",
        "median of 3.8",
        "range 2–8",
        "3.9 years postoperatively",
        "2.6 years postoperatively",
        "four Liposarcoma",
        "only intraoperative",
        "All but two",
        "in three (9%) preoperatively",
    ]:
        assert s in sec, s
    assert "not publicly available" in txt(
        a.find('.//notes[@notes-type="data-availability"]')
    )
    page = [
        " ".join(s.split())
        for s in subprocess.check_output(
            ["pdftotext", "-layout", str(raw / "publisher.pdf"), "-"]
        )
        .decode()
        .split("\f")
    ]
    assert prose in page[0] and prose in page[6]
    assert (
        "UPS 1 (11) 8 (89) 9 Myxofibrosarcoma 1 (17) 5 (83) 6 Other entities - 9 (100) 9"
        in page[8]
    )
    web = " ".join(
        html.unescape(
            re.sub("<[^>]*>", " ", (raw / "publisher.html").read_text())
        ).split()
    )
    assert (
        prose in web and "UPS 1 (11) 8 (89) 9 Myxofibrosarcoma 1 (17) 5 (83) 6" in web
    )
    assert not ET.parse(raw / "pm.xml").findall(".//CommentsCorrections")
    assert load(raw / "title.json")["esearchresult"]["idlist"] == ["37345191"]
    assert load(raw / "notices.json")["message"]["total-results"] == 0 and not load(
        raw / "cr.json"
    )["message"].get("relation")
    assert load(raw / "trial.json")["totalCount"] == 0
    assert set(load(raw / "more.json")["esearchresult"]["idlist"]) == {
        "37345191",
        "36831476",
        "12835885",
        "36039460",
    }
    assert len(load(raw / "cites.json")["results"]) == 6
    assert {
        r.text for r in ET.parse(raw / "cites_elink.xml").findall(".//Link/Id")
    } == {"39744579", "39768473", "42774526"}
    for key, id_, count in [
        ("m2.xml", "B25", 1),
        ("m3.xml", "B37-jcm-13-07550", 1),
        ("m6.xml", "bib0021", 2),
    ]:
        b = ET.parse(raw / key)
        assert "midterm results" in txt(b.find(f'.//ref[@id="{id_}"]')).lower()
        passages = [
            txt(q)
            for q in b.findall("body//p")
            if q.find(f'.//xref[@rid="{id_}"]') is not None
        ]
        assert len(passages) == count
        if key == "m2.xml":
            assert all(
                v in passages[0]
                for v in [
                    "35 patients",
                    "94.3%",
                    "6.0%, 13.0% and 100.0%",
                    "limb-preserving surgery",
                ]
            )
        for p in passages:
            assert "myxofibrosarcoma" not in p.lower() and "82.9%" not in p
    print("Archived evidence and original-source comparisons verified")


if __name__ == "__main__":
    manifest = load(HERE / "sources.json")
    with (HERE / "checks.csv").open() as f:
        records = list(csv.DictReader(f))
    assert len(records) == len({r["id"] for r in records}) == 26
    assert all(
        r["report"] in {m["doi"] for m in [manifest["primary"], *manifest["linked"]]}
        and all(r.values())
        for r in records
    )
    assert {r["stream"] for r in records} == {"mixed_context", "primary", "downstream"}
    assert all(
        r["status"]
        in ("compatible", "conditional", "conflict_as_printed", "unresolved")
        for r in records
    )
    numeric()
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]), manifest)
