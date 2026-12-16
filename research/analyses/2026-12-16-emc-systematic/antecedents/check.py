"""Reconcile the reference graph and the reported treatment units."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

here = Path(__file__).resolve().parent
manifest = json.loads((here / "sources.json").read_text())
refs = manifest["refs"]


def read(name):
    with (here / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


assert all(z["report"] == refs["0"]["doi"] for z in read("checks.csv"))
data = read("courses.csv")


def cols(g):
    return [
        sum(int(r[k]) for r in data if r["group"] == g)
        for k in ("progressive", "stable_lt6mo", "stable_ge6mo")
    ]


a, b = cols("doxorubicin"), cols("other")
assert (a, b) == ([3, 5, 2], [8, 8, 6])
dox = sum(a)
n = dox + sum(b)
sd = a[2] + b[2]

invest = sum(
    int(x)
    for row in data
    if row["regimen"] == "Investigational agents"
    for col, x in row.items()
    if col not in ["group", "regimen"]
)
people = 21
missing = 39 - n
assert n == 32 and dox == 10 and invest == 8 and missing == 7
assert sd * 4 == n and all(round(100 * k / people) != 25 for k in range(people + 1))
print(
    "Evaluable, doxorubicin, investigational, missing, stable >=6 months:",
    n,
    dox,
    invest,
    missing,
    sd,
)
for total in (people, n, n + missing):
    need = total // 2 + 1 - dox
    assert need > 0
    print(
        "For a strict majority among",
        total,
        "at least",
        need,
        "further distinct units required",
    )
assert dox + missing < (n + missing) / 2
assert dox + invest + missing > (n + missing) / 2
# Check the ten-year complements without inferring individual risk.
assert (100 - 58, 100 - 61) == (42, 39)
if len(sys.argv) == 2:
    from lxml import html

    raw = Path(sys.argv[1])
    for f in manifest["sources"]:
        if f["assessment"] == "unavailable evidence":
            continue
        src = raw / f["file"]
        assert hashlib.sha256(src.read_bytes()).hexdigest() == f["sha256"], src
        if src.suffix == ".cross":
            meta = json.loads(src.read_text())["message"]
            assert meta["DOI"].lower() == refs[src.stem]["doi"].lower()
            assert not (
                meta.get("update-to") or meta.get("updated-by") or meta.get("relation")
            )
        if "pmids_checked" in f:
            articles = ET.parse(src)
            for pmid in f["pmids_checked"]:
                [citation] = [
                    m
                    for m in articles.findall(".//MedlineCitation")
                    if m.findtext("PMID") == pmid
                ]
                assert not citation.findall(".//CommentsCorrections")

    def rawtext(k):
        doc = html.parse(
            str(raw / (str(k) + ".html")), parser=html.HTMLParser(encoding="utf-8")
        )
        for node in doc.xpath("//script | //style"):
            node.drop_tree()
        return " ".join(" ".join(doc.getroot().itertext()).split())

    for key, words in [
        (
            12,
            [
                "Ten of the eleven patients received chemotherapy, mainly",
                "No objective responses were noted",
                "Three patients were treated with ifosfamide",
            ],
        ),
        (
            13,
            [
                "Six patients received multiagent chemotherapy",
                "two of six patients with metastatic disease",
                "tertiary referral center, 5 10 patients",
                "No objective responses were observed",
                "5. Patel SR",
            ],
        ),
        (
            15,
            [
                "23 consecutive patients",
                "22 patients",
                "Four patients received ifosfamide-based chemotherapy with no objective response",
            ],
        ),
        (19, ["ifosfamide", "adriamycin", "lasted for 6 months"]),
        (21, ["11.5% for conventional chondrosarcoma"]),
    ]:
        t = rawtext(key)
        for w in words:
            assert w in t, (key, w)
    index = ET.parse(raw / "full.xml")
    early = ET.parse(raw / "29.xml")
    dr = ET.parse(raw / "11.xml")

    def dest(article, idx):
        return article.findtext(f".//ref[@id='{idx}']//pub-id[@pub-id-type='doi']")

    def trail(article):
        [p] = [
            p
            for p in article.findall(".//body//p")
            if "McGrory" in "".join(p.itertext())
        ]
        return [x.get("rid") for x in p.findall("xref[@ref-type='bibr']")]

    assert trail(index) == [
        "B13",
        "B19",
        "B11",
        "B13",
        "B13",
        "B11",
        "B12",
        "B5",
        "B20",
        "B21",
    ]
    for k, r in refs.items():
        if k != "0":
            assert dest(index, "B" + k) == r["doi"], k
    assert trail(early)[3:7] == ["B21", "B24", "B23", "B20"]
    for x, y in [(21, 13), (24, 19), (23, 12), (20, 11)]:
        assert dest(early, "B" + str(x)) == refs[str(y)]["doi"]
    assert dest(dr, "R15") == refs["12"]["doi"]

    def cells(r):
        return [" ".join("".join(x.itertext()).split()) for x in r.findall("td")]

    rows = [cells(r) for r in dr.findall(".//table-wrap[@id='T4']//tr")]
    assert [list(map(int, rows[j][-3:])) for j in (7, 20, 21)] == [a, b, [11, 13, 8]]
    for row, record in zip(rows[1:7] + rows[8:20], data, strict=True):
        assert row[-4] == record["regimen"], row
        assert [int(x or 0) for x in row[-3:]] == list(
            map(int, list(record.values())[-3:])
        )
    print(
        "Verified source identities, citation destinations, article linkage checks and all regimen rows."
    )
    r5 = [cells(tr) for tr in dr.findall(".//table-wrap[@id='T5']//tr")]
    assert "32/21" in r5[-1][0] and list(map(int, r5[-1][1:])) == [0, 0, n - 11, 11]
    assert "23/10" in r5[-2][0] and list(map(int, r5[-2][1:])) == [0, 0, 14, 9]
    assert "6/6" in r5[2][0] and list(map(int, r5[2][1:])) == [1, 1, 0, 4]
    assert "7/7" in r5[3][0]
    print("Checked the course/patient labels in Drilon Table 5.")
