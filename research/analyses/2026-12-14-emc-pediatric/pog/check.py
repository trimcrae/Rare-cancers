"""Reconstruct grade counts from strata. Optional source files are named by key."""

import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())

# Grades 1, 2, 3. Each pair lists POG first, FNCLCC second.
all_table = ((4, 38, 90), (12, 75, 45))
local = ((3, 34, 65), (9, 58, 35))
spread = ((1, 4, 23), (3, 16, 9))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


combined = tuple(add(a, b) for a, b in zip(local, spread, strict=True))
assert combined == ((4, 38, 88), (12, 74, 44))
assert [sum(v) for v in all_table] == [132, 132]
assert [sum(v) for v in combined] == [130, 130]


def groups(margins):
    # Accept the reported absence of FNCLCC 3 with POG below 3.
    pog, fn = margins
    return sum(pog[:2]), pog[2] - fn[2], fn[2]


assert groups(local) == (37, 30, 35)
assert groups(spread) == (5, 14, 9)
assert add(groups(local), groups(spread)) == groups(combined) == (42, 44, 44)


def possible(margins):
    # Enumerate all nonnegative matrices given row and column margins,
    # with no FNCLCC grade 3 in either of the first two POG rows.
    (p1, p2, p3), (f1, f2, f3) = margins
    for a, b in product(range(p1 + 1), range(p2 + 1)):
        m = ((a, p1 - a, 0), (b, p2 - b, 0), (f1 - a - b, f2 - (p1 - a) - (p2 - b), f3))
        if min(m[-1]) < 0:
            continue
        assert sum(m[-1]) == p3
        yield m


pairs = [
    (l[2][1], m[2][1])
    for l, m in product(possible(local), possible(spread))
    if add(l[2], m[2]) == (3, 41, 44)
]
assert set(pairs) == {(27, 14), (28, 13), (29, 12), (30, 11)}
assert all(l > 0 and m > 0 for l, m in pairs)
print("Localized, metastatic counts in POG 3 / FNCLCC 2:", sorted(set(pairs)))
print("Either assignment for the single EMC case is possible in every reconstruction.")
assert sources["ct9553"]["ids"] == ["NCT00002804"]
assert not any(sources[k]["ids"] for k in ["ct8653", "ct8654", "ctalias"])
keys = ["ep10561182", "ep15767644", "ep9473754"]
assert [len(sources[k]["ids"]) for k in keys] == [76, 77, 68]
print("Unique citing identifiers:", len({x for k in keys for x in sources[k]["ids"]}))
assert sources["epch"]["ids"] == ["20166208"]
assert {"21145727", "20166208"} <= set(sources["epall"]["ids"])
assert "21145727" in set(sources["ep15767644"]["ids"]) & set(
    sources["ep9473754"]["ids"]
)


def clean(p):
    return " ".join("".join(p.itertext()).split())


def table(root, n):
    return [
        [clean(x) for x in row]
        for row in root.findall(f'.//table-wrap[@id="T{n}"]//tr')
    ]


search = r"\b(?:POG|865[34]|9553|P9953|NCT00002804|NR4A3)\b|chondrosarcoma|[Pp](?:a?e)diatric [Oo]ncology [Gg]roup|(?:pool|combined (?:analys|data))"
match_article = r"(?i)\b(?:8653|8654|9553|P9953|NCT00002804|NR4A3|POG(?:865[34]|9553))\b|chondrosarcoma|extraskeletal myxoid|EWS(?:R1)?.?NR4A3"


def screen(raw):
    entries = {}
    for k in ["cite0", "cite72"]:
        for r in ET.fromstring(raw[k]).findall("PubmedArticle"):
            a = r.find(".//Abstract")
            ab = " ".join(a.itertext()) if a is not None else ""
            title = " ".join(r.find(".//ArticleTitle").itertext())
            pmid = r.findtext(".//PMID")
            hit = bool(re.search(search, title + " " + ab, re.IGNORECASE))
            entries[pmid] = (bool(ab), r.findtext('.//ArticleId[@IdType="pmc"]'), hit)
    assert set(entries) == {x for k in keys for x in sources[k]["ids"]}
    assert sum(v[0] for v in entries.values()) == 136
    assert {i for i, v in entries.items() if v[2]} == {
        "10561182",
        "15767644",
        "20166208",
        "21145727",
        "35490564",
        "38757485",
        "41097646",
    }
    xmlids = {v[1] for v in entries.values() if v[1]}
    assert len(xmlids) == 48
    raw["PMC2987713"] = raw["khxml"]
    raw["PMC3539303"] = raw["poolxml"]
    hits = set()
    assert len(xmlids & set(raw)) == 40
    for k in xmlids & set(raw):
        d = ET.fromstring(raw[k])
        for a in d.findall(".//ref-list"):
            a.clear()
        if re.search(match_article, " ".join(" ".join(d.itertext()).split())):
            hits.add(k)
    assert hits == {
        "PMC" + i
        for i in [
            "2987713",
            "3539303",
            "10512667",
            "11534274",
            "11555289",
            "2823850",
            "3316976",
            "3701506",
            "4557106",
            "4586977",
            "5384699",
            "5673566",
            "7009782",
            "7745646",
            "9023308",
        ]
    }, hits
    print(
        "Citing PMIDs, abstract coverage, PMC availability and article matches verified."
    )


def verify(cache):
    raw = {}
    for k, d in sources.items():
        if "sha256" not in d:
            continue
        raw[k] = (cache / k).read_bytes()
        assert hashlib.sha256(raw[k]).hexdigest() == d["sha256"], k
        if k.startswith("ep"):
            r = json.loads(raw[k])
            rows = (
                r["citationList"]["citation"]
                if k in keys
                else r["resultList"]["result"]
            )
            assert len(rows) == r["hitCount"] and [i["id"] for i in rows] == d["ids"]
        if k.startswith("ct") and k != "ctm":
            r = json.loads(raw[k])
            assert r["totalCount"] == len(d["ids"])
            assert [
                s["protocolSection"]["identificationModule"]["nctId"]
                for s in r["studies"]
            ] == d["ids"]
    screen(raw)
    a = ET.fromstring(raw["khxml"])
    rows = table(a, 4)
    for sub, start in [(all_table, 2), (local, 9)]:
        assert (
            tuple(
                tuple(
                    int(re.findall("n=([0-9]+)", r[col])[0])
                    for r in rows[start : start + 3]
                )
                for col in [0, 2]
            )
            == sub
        )
    txt = clean(a.find("body"))
    assert (
        "23 POG-G3, 4 POG-G2, 1 POG-G1; 9 FNCLCC-G3; 16 FNCLCC-G2; 3 FNCLCC-G1" in txt
    )
    assert "none of the FNCLCC grade 3 tumors received lower grades" in txt
    assert "mitotic index was ≤5" in txt and "mitotic index was >5" in txt
    assert "≥5 mitotic figures" in table(a, 2)[2][0]
    rows = table(a, 5)[1:]
    assert ["Extraskeletal myxoid chondrosarcoma", "1", "2", "3"] in rows
    assert [
        sum(int(n) for _, n, f, p in rows if f == g and p == "3") for g in ["1", "2"]
    ] == [3, 41]
    assert tuple(
        int(re.findall("n=([0-9]+)", r[0])[0]) for r in table(a, 6)[2:5]
    ) == groups(combined)
    r = json.loads(raw["ctm"])
    s = r["protocolSection"]
    assert r["hasResults"] is False and s["designModule"]["enrollmentInfo"] == {
        "count": 43,
        "type": "ACTUAL",
    }
    assert "POG-9553" in [
        i["id"] for i in s["identificationModule"]["secondaryIdInfos"]
    ]
    assert "pulmonary metastases" in s["descriptionModule"]["detailedDescription"]
    b = ET.fromstring(raw["poolxml"])
    t = " ".join(" ".join(x) for x in table(b, 1))
    assert (
        "POG 8654, (1986–1993) – 20 pts" in t and "POG 9553, 1996–2000) – 21 pts" in t
    )
    assert "No distant metastases" in t
    assert (
        sum(int(r[1]) for r in table(b, 2)[10:22]) == 304
        and "chondrosarcoma" not in clean(b).lower()
    )
    assert "after 2 in the POG 9553 study" in clean(b)
    p = {
        i.findtext(".//PMID"): clean(i.find(".//Abstract"))
        for k in ["pmed", "pmed2"]
        for i in ET.fromstring(raw[k]).findall("PubmedArticle")
    }
    assert "39 eligible patients" in p["15767644"] and "41%" in p["15767644"]
    assert "G3 [n = 44] or G1/G2 [n = 42]" in p["20166208"]
    assert ">4 mitoses" in p["8539226"]
    assert not any(
        "chondrosarcoma" in p[i].lower()
        for i in ["1314309", "10561182", "9473754", "15767644", "8539226"]
    )
    print("Source files, eligibility and counts verified.")


if __name__ == "__main__" and len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
