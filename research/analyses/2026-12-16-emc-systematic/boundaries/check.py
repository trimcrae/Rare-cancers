"""Replay counts. Optional directory of SHA256-matched public files verifies extraction."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

P = Path(__file__).resolve().parent
D = "10.1007/s00280-015-2705-z"


def read(name):
    with (P / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


durations = [
    (r["diagnosis"].lower(), int(r["months"]), int(r["sarcoma"]))
    for r in read("durations.csv")
]
emc = "extraskeletal myxoid chondrosarcoma"
assert [m for d, m, s in durations if d == emc] == [15]
assert [d for d, m, s in durations if m == 15] == [emc, "leiomyosarcoma"]
assert [m for d, m, s in durations if d == "chondrosarcoma"] == [12]
assert all(s == ("sarcoma" in d) for d, m, s in durations)
assert [d for d, m, s in durations if m == 6] == [
    "liposarcoma",
    "alveolar soft part sarcoma",
]
for group, count, sarc in [
    (durations, 13, 9),
    ([t for t in durations if t[1] > 6], 11, 7),
]:
    assert len(group) == count and sum(s for _, _, s in group) == sarc
    assert min(m for d, m, s in group) >= 6
assert len({d for d, m, s in durations}) == 11
assert len({d for d, m, s in durations if s}) == 8

# Left-to-right counts, excluding nested outcomes from the disposition sum.
n = [6, 12, 6, 2, 3, 3, 3, 8, 6]
cr = [0, 1, 0, 0, 0, 0, 0, 0, 0]
pr = [0] * 9
sd = [3, 5, 5, 1, 2, 1, 1, 7, 5]
long = [0, 2, 0, 0, 1, 1, 1, 2, 4]
pd = [1, 6, 1, 1, 1, 1, 2, 1, 1]
ne = [2, 0, 0, 0, 0, 1, 0, 0, 0]
severe = [5, 10, 4, 2, 2, 1, 0, 6, 5]
neut = [5, 10, 3, 1, 1, 0, 0, 3, 3]
fever = [1, 0, 0, 1, 0, 0, 0, 0, 0]
dx = [21, 5, 1, 5, 5, 4, 2, 1, 1, 1, 1, 1]
sarcoma = [5, 4, 3, 2, 2, 2, 1, 1, 1]
assert list(map(sum, zip(cr, pr, sd, pd, ne, strict=True))) == n
assert all(a <= b for a, b in zip(long, sd, strict=True))
assert sum(n) == 49 and sum(dx) == 48 and sum(sarcoma) == dx[0]
assert sum(severe) == 35 and sum(neut) == 26
assert neut[:2] == [5, 4 + 6] and n[1] == 4 + 8
assert (sum(neut[2:4]), sum(n[2:4])) == (4, 8)
assert sum(neut[2:4]) + sum(fever[2:4]) == 5
assert (sum(neut[4:]), sum(n[4:])) == (7, 23)
assert (neut[-1], n[-1]) == (3, 6)
assert sum(long) == 11 and sum(sd) == 30
assert [
    round(100 * x / 49)
    for x in [sum(cr + pr + sd), sum(sd), sum(long), sum(severe), sum(neut)]
] == [63, 61, 22, 71, 53]


def clean(node):
    return " ".join("".join(node.itertext()).split())


def verify(cache):
    from lxml import html

    raw = {}
    for name, data in json.loads((P / "sources.json").read_text()).items():
        if "error" in data:
            continue
        b = (cache / name).read_bytes()
        assert hashlib.sha256(b).hexdigest() == data["sha256"], name
        raw[name] = b.decode()
    xml = ET.fromstring(raw["pmc.xml"])
    assert xml.findtext(".//article-id[@pub-id-type='doi']") == D
    assert xml.find(".//supplementary-material") is None

    def para(i):
        return clean(xml.find(f".//p[@id='P{i}']"))

    listed = (
        para(26).split("lasting ≥6 months in 11 patients: ")[1].split(". All but")[0]
    )
    parsed = [
        (d.strip().lower().removeprefix("and "), int(m))
        for d, ms in re.findall(r"([^,()]+) \(([\d and]+) months\)", listed)
        for m in ms.split(" and ")
    ]
    assert parsed == [(d, m) for d, m, s in durations]
    for i, s in [
        (14, "after every two cycles"),
        (16, "47 had documented"),
        (17, "eight patients with limited"),
        (17, "4/4"),
        (18, "5/8"),
        (18, "5/23"),
        (18, "3/6"),
        (25, "63 %"),
        (26, "nine patients with sarcoma"),
        (26, "small cell lung cancer had evidence"),
        (31, "6 to 27 months"),
    ]:
        assert s in para(i)
    for idx, fn in [
        (1, "t1.html"),
        (2, "t2.html"),
        (3, "t3.html"),
        (4, "springer.html"),
    ]:
        table = xml.find(f".//table-wrap[@id='T{idx}']")
        pub = html.fromstring(raw[fn])
        if idx == 1:
            for t in (clean(table), clean(pub)):
                assert [int(x) for x in re.findall(r"; (\d+) patient", t)] == dx
                assert (
                    list(
                        map(
                            int,
                            re.findall(
                                r"\d+", t.split("21 patients (")[1].split(")")[0]
                            ),
                        )
                    )
                    == sarcoma
                )
        if idx == 3:
            continue
        for rows in [table.findall(".//tr"), pub.xpath("//table//tr")]:
            cells = [[clean(c) for c in row if c.tag in {"td", "th"}] for row in rows]
            assert [int(x) for x in re.findall(r"n = (\d+)", " ".join(cells[2]))] == n
            for r in cells[3:]:
                if (
                    len(r) != 11
                    or not re.match(r"\d", r[1])
                    or "median" in r[0]
                    or "Range" in r[0]
                ):
                    continue
                counts = [int(re.match(r"\d+", x)[0]) for x in r[1:]]
                assert sum(counts[:9]) == counts[-1], r
                for k, x, size in zip(counts, r[1:], n + [49], strict=True):
                    assert k <= size
                    if "(" in x:
                        assert int(re.search(r"\((\d+)\)", x)[1]) == int(
                            k * 100 / size + 0.5
                        )
            for label, vals in {
                2: [("All drug", severe), ("Neutropenia", neut), ("Febrile", fever)],
                4: [
                    ("Complete", cr),
                    ("Partial", pr),
                    ("Stable", sd),
                    ("≥6", long),
                    ("Progressive", pd),
                    ("Not evaluable", ne),
                ],
            }.get(idx, []):
                row = next(r for r in cells if r[0].startswith(label))
                assert [int(re.match(r"\d+", x)[0]) for x in row[1:-1]] == vals

    def j(name):
        return json.loads(raw[name + ".json"])

    assert (
        j("correction")["hitCount"] == 0
        and j("crossmark")["message"]["total-results"] == 0
    )
    assert (
        not j("cross")["message"].get("update-to")
        and j("med")["resultList"]["result"][0]["hasSuppl"] == "N"
    )
    assert all(j(f"ct{i}")["totalCount"] == 0 for i in (0, 1, 2, 4))
    assert j("ct3")["totalCount"] == 6
    assert all(
        x["protocolSection"]["statusModule"]["startDateStruct"]["date"] >= "2008"
        for x in j("ct3")["studies"]
    )
    assert (
        "31 pts" in j("doc06")["message"]["abstract"]
        and "chondrosarcoma" not in j("doc06")["message"]["abstract"].lower()
    )
    citations = j("cites3")
    assert citations["hitCount"] == len(citations["citationList"]["citation"]) == 5
    assert {r["id"] for r in citations["citationList"]["citation"]} == {
        r["id"] for r in j("forward")["resultList"]["result"]
    }
    review = ET.fromstring(raw["PMC6010871.xml"])
    rid = "cam41467-bib-0059"
    assert D in clean(review.find(f".//ref[@id='{rid}']"))
    assert len(review.findall(f".//xref[@rid='{rid}']")) == 1
    assert any(
        "docetaxel" in clean(x) and "toxicity" in clean(x)
        for x in review.findall(".//p")
        if x.find(f".//xref[@rid='{rid}']") is not None
    )
    print("Matched public originals and table arithmetic.")


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print(
    "49 accounted for by response, 48 listed by diagnosis. Prolonged stability 11 tabulated vs 13 durations. Neutropenia rows 4/8 and 7/23."
)
