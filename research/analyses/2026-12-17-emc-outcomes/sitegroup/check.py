"""Check local evidence tables and optionally the public source cache."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from html import unescape
from itertools import product
from pathlib import Path

D = Path(__file__).resolve().parent


def rows(f):
    with (D / (f + ".csv")).open(encoding="utf-8") as stream:
        data = list(csv.DictReader(stream))
    assert all(None not in t and None not in t.values() for t in data)
    return data


S = json.loads((D / "sources.json").read_text())
C = rows("checks")
V = rows("coverage")
T = rows("table")
E = rows("discovery")
R = rows("references")
assert [r["id"] for r in C] == [f"sitegroup-{i:02}" for i in range(1, 38)]
ids = ["22937384", "24328027", "26622802", "30967942"]
assert {r["report"] for r in C} == {"pmid:" + i for i in [*ids, "19775727"]}
for i, n in zip(ids, [9, 13, 41, 12], strict=True):
    assert {t["area"] for t in V if t["record"] == "PMID:" + i} == {
        "text",
        "results",
        "tables",
        "figures",
        "supplements",
        "linked sources",
    }
    assert [int(t["reference"]) for t in R if t["citing_pmid"] == i] == list(
        range(1, n + 1)
    )
assert all(
    "PMID:" + t["source_pmid"] in S["identifiers"] for t in R if t["source_pmid"]
)
assert all(t["file"] in S["items"] and t["record"] for t in E)
assert all(t["file"] in S["items"] for t in rows("passages"))
prior = T[:-1]
assert len(T) == 10 and T[-1]["label"] == "current"
assert Counter(t["label"] for t in prior) == {
    "myxoid": 4,
    "mesenchymal": 3,
    "unresolved": 2,
}
left = [t for t in prior if t["source_pmid"] != "24328027"]
assert len(left) == 6 and len({t["source_pmid"] for t in left}) == 5


def clear(items, months):
    return [
        t["source_pmid"]
        for t in items
        if t["adjuvant"] in ("Nil", "Refused")
        and t["recurrence"] == "No"
        and int(t["months"]) >= months
    ]


assert clear(prior, 24) == ["21651669"] + ["24328027"] * 3
assert clear(left, 24) == ["21651669"] and clear(left, 25) == []
assert (len(clear(prior, 25)), 45 / 25, 5 + 7, 7 * 10, 5 * 10) == (1, 1.8, 12, 70, 50)
assert [
    round(100 * a / b)
    for a, b in [(40, 83), (23, 40), (35, 76), (6, 8), (13, 18), (11, 18), (15, 18)]
] == [48, 58, 46, 75, 72, 61, 83]
cells = [
    (both, e, n, 18 - 15)
    for both, e, n in product(range(16), repeat=3)
    if both + e == 13 and both + n == 11 and both + e + n == 15
]
assert cells == [(9, 4, 2, 3)]
assert [k for k in range(3) if k <= 11 and 2 - k <= 18 - 11] == [0, 1, 2]


def verify(raw):
    def text(key):
        return (raw / key).read_text()

    def js(key):
        return json.loads(text(key))

    def clean(t):
        return " ".join("".join(t.itertext()).split())

    def tree(f):
        return ET.parse(raw / f)

    for f, a in S["items"].items():
        if a.get("sha256"):
            assert hashlib.sha256((raw / f).read_bytes()).hexdigest() == a["sha256"], f
    for i in ids + ["19775727", "21651669", "24185117", "33075019"]:
        assert js("updates" + i)["message"]["total-results"] == 0
    assert (
        len(js("esearch")["esearchresult"]["idlist"])
        == int(js("esearch")["esearchresult"]["count"])
        == 49
    )
    for f in ["sapi", "sapia", "sapporonc"]:
        assert js(f)["hits"]["total"] == 0
    assert (
        sum("using EWSR1 and NR4A3 probes" in t["title"] for t in js("ci")["items"])
        == 3
    )
    assert (
        sum(len(js(f.name)["data"]) for f in raw.glob("ss*"))
        == sum(x["file"].startswith("ss") for x in E)
        == 101
    )
    assert (
        len(tree("pubmedfullx").findall(".//Link/Id"))
        == sum(x["file"] == "pubmedfullx" for x in E)
        == 39
    )
    assert sum(len(js(f.name)) for f in raw.glob("oc*")) == sum(
        t["file"].startswith("oc") for t in E
    )
    abstracts = {
        t.findtext(".//PMID"): clean(t.find(".//Abstract"))
        for f in ["pm", "r0", "r40", "r80", "oneillpm"]
        for t in tree(f).iter("PubmedArticle")
        if t.find(".//Abstract") is not None
    }
    for i, vals in {
        "19775727": ["15/18", "13/18", "11/18"],
        "8774664": ["mesenchymal", "40 months"],
        "24185117": ["no EWSR1 and NR4A3", "PLAG1"],
        "9060841": ["6 of 8"],
        "10955458": ["89%", "72%", "17%", "28%"],
        "10366145": ["40 (48%) of 83", "23 (58%)", "35 (46%) of 76"],
        "21651669": ["vulvoperineal"],
        "9781944": ["7 of 9 EMC"],
    }.items():
        assert all(v in abstracts[i] for v in vals), i
    for f, i, n in zip(
        ["PMC3420494", "PMC3784128", "PMC4579798"], ids[:3], [2, 1, 4], strict=True
    ):
        a = tree(f)
        assert (
            len(list(a.iter("fig"))) == n
            and not list(a.iter("table-wrap"))
            and not list(a.iter("supplementary-material"))
        )
        assert [
            t.findtext('.//pub-id[@pub-id-type="pmid"]', "") for t in a.iter("ref")
        ] == [v["source_pmid"] for v in R if v["citing_pmid"] == i]
    assert clean(tree("PMC3420494").getroot()).count("refused adjuvant therapy") == 3
    j = tree("PMC3784128")
    assert "mesenchymal chondrosarcoma" in clean(j.find(".//article-title"))
    for t, v in zip(list(j.find("body").iter("p"))[2:5], T[3:6], strict=True):
        s = clean(t).lower()
        assert v["age"] + "-year" in s and v["qualification"].split()[0] in s
        assert ("thirty months" if v["months"] == "30" else "twenty four-month") in s
    v = clean(tree("PMC4579798").find("body"))
    assert all(
        k in v
        for k in [
            "adjuvant radiation therapy",
            "1 of 13",
            "7 month follow-up",
            "40 Gy",
            "10 Gy",
        ]
    )
    html = text("oneill")
    data = [
        " ".join(unescape(re.sub("<[^>]+>", " ", x)).split())
        for x in re.findall(r"<tr\b.*?</tr>", html, re.DOTALL)
    ]
    assert len(data) == 11
    for s, t in zip(data[1:], T, strict=True):
        assert t["age"] in s and t["months"] in s
        if t["label"] == "mesenchymal":
            assert "Nil" in s and s.endswith("No")
    assert (
        "Jeh" in data[4]
        and "Refused" in data[2]
        and "mesenchymal chondrosarcoma of the vulva" in html
    )
    assert (raw / "pdfPMC6449903").read_bytes().startswith(b"%PDF")
    assert "29 of 32 courses" in clean(tree("PMC2779719").find("body"))
    assert "Tumor in vulva" in clean(tree("PMC4388572").find(".//table-wrap"))
    assert "Studies excluded from this review" in clean(
        tree("PMC4388572").find(".//table-wrap")
    )
    assert "labium majus [7]" in clean(tree("PMC3506900").find("body"))
    for t in tree("pm").iter("PubmedArticle"):
        if t.findtext(".//PMID") in [*ids, "19775727"]:
            assert not list(t.iter("CommentsCorrections"))
    assert "15 adult cases" in clean(tree("PMC10828804").find("body"))


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print(
    "37 comparisons, four coverage maps, one partial report, 75 references. Prior rows 9 to 6. Selected follow-up rows 4 to 1."
)
