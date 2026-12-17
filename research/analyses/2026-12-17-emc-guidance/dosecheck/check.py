"""Check local extraction and optionally replay original sources from a cache."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

folder = Path(__file__).resolve().parent


def data(name):
    with (folder / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


c = data("checks")
v = data("coverage")
rows = data("rows")
edges = data("passages")
src = json.loads((folder / "sources.json").read_text(encoding="utf-8"))
sources = src["items"]
ids = src["identifiers"]
T, M, G, U = "26125202", "28638563", "37705036", "41055792"
full = {
    T: ("PMC4492482", 12, 0, 19),
    M: ("PMC5474342", 3, 2, 35),
    G: ("PMC10498572", 12, 0, 40),
}
assert [r["id"] for r in c] == [f"dosecheck-{i:02}" for i in range(1, 56)]
assert all(
    all(r.values())
    and r["status"]
    in {"compatible", "conditional", "conflict_as_printed", "unresolved"}
    and r["stream"] in {"primary", "secondary", "downstream"}
    for r in c
)
assert len(v) == 51 and all(
    all(r.values()) and r["outcome"] in {"Checked", "Not applicable", "Unresolved"}
    for r in v
)
assert {r["report"] for r in c} == {"pmid:" + k for k in [T, M, G, U]}
for k in full:
    assert {r["area"] for r in v if r["record"] == "PMID:" + k} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
assert {r["area"] for r in v if r["record"] == "PMID:" + U} == {
    "text",
    "results",
    "tables",
    "linked sources",
}
assert len(edges) == len({(r["cited"], r["citing"]) for r in edges}) == 17
assert all(r["citing"].removeprefix("DOI:").removeprefix("PMID:") in ids for r in edges)
assert all(
    z["checked"] and z["url"] and ("error" in z or len(z["sha256"]) == 64)
    for z in sources.values()
)
# Cross-check on the transcribed row classes and missing values.
assert [int(r["row"]) for r in rows] == list(range(1, 35))
assert [int(r["row"]) for r in rows if r["age_class"] == "under 18"] == [
    2,
    17,
    23,
    27,
    34,
]
assert [r["row"] for r in rows if r["age_class"] == "missing"] == ["28"]
assert Counter(r["recurrence"] for r in rows) == {"Yes": 6, "No": 16, "NR": 12}
assert rows[25]["source"] == "PMID:16528507" and rows[25]["recurrence"] == "No"
assert Counter(["Yes" if r["row"] == "26" else r["recurrence"] for r in rows]) == {
    "Yes": 7,
    "No": 15,
    "NR": 12,
}
assert rows[30]["source"] == "PMID:19711588"
assert 10 - 1 == 9 and (10 - 9) * 100 / 10 == 10
assert [round(x / y * 100) for x, y in [(35, 76), (40, 83), (38, 52)]] == [46, 48, 73]
assert [[n for n in range(77) if round(n / 76 * 100) == p] for p in (32, 18, 5)] == [
    [24],
    [14],
    [4],
]
assert sum([24, 14, 4]) == 42
marker = 24.4
assert 0 <= marker <= 37.7
assert [round(n * 100 / 48, 1) for n in [29, 18, 1]] == [60.4, 37.5, 2.1]
assert round(29 / 18, 2) == 1.61
ages = [5, 11, 13, 19]
assert sum(ages) == 48 and sum(ages[2:]) == 32
assert 14 + 10 + 5 + 2 * 6 + 6 == 47
assert sum([10, 11, 10, 49, 48, 6, 6]) == 140
assert 13 + 3 + 1 == 17
assert len([r for r in c if r["root"] == "dosecheck-lineage"]) == 2
print(
    "55 checks, three report maps and one extension, 34 table rows, 17 distinct citation links"
)
if len(sys.argv) == 1:
    sys.exit(0)
cache = Path(sys.argv[1])
for k, q in sources.items():
    if "sha256" in q:
        assert hashlib.sha256((cache / k).read_bytes()).hexdigest() == q["sha256"], k


def xml(k):
    return ET.parse(cache / k)


def js(k):
    return json.loads((cache / k).read_bytes())


def flat(z):
    return " ".join("".join(z.itertext()).split())


def must(s, *fragments):
    for t in fragments:
        assert t in s, t


def record(r):
    return r.findtext("MedlineCitation/PMID")


pub = {
    record(r): r
    for k in ["papers", "refs0", "refs39", "refs78", "forward", "acn"]
    for r in xml(k).iter("PubmedArticle")
}


def abstract(i):
    return flat(pub[i].find(".//Abstract"))


for p, (k, fig, tbl, refs) in full.items():
    tree = xml(k)
    assert tree.findtext('.//article-id[@pub-id-type="pmid"]') == p
    assert [
        len(tree.findall(".//" + x))
        for x in ["fig", "table-wrap", "ref", "supplementary-material"]
    ] == [fig, tbl, refs, 0]
    listing = xml("list" + k).findall(".//{*}Key")
    assert len(listing) == fig + tbl + 4
    assert sum(x.text.endswith(".jpg") for x in listing) == fig + tbl
    assert all(
        x.text.rsplit("/", 1)[1] in sources
        for x in listing
        if x.text.endswith((".jpg", ".pdf"))
    )
    assert js("up" + k)["message"]["total-results"] == 0
    assert not pub[p].findall(".//CommentsCorrections")
    assert len(js("ss" + k)["data"]) > 0
    assert xml("in" + k).getroot() is not None and isinstance(js("oc" + k), list)
for r in rows[:-1]:
    ref = xml("PMC5474342").findall(".//ref")[int(r["ref"]) - 1]
    assert "PMID:" + ref.findtext('.//pub-id[@pub-id-type="pmid"]') == r["source"]
must(
    abstract("1451062"),
    "ten patients with EMC",
    "Lung metastases developed in all patients but one",
    "only patient without known metastases",
)
must(
    abstract("16528507"),
    "myxoid chondrosarcoma in the second patient",
    "locally recurrent tumor in the second",
    "full remission for more than a year",
)
must(
    abstract("10366145"),
    "117 previously",
    "40 (48%) of 83",
    "35 (46%) of 76",
    "90%, 70%, and 60%",
)
must(abstract("15581026"), "gross total removal")
must(abstract("12909830"), "Curative surgery was not possible", "regressed in one")
must(abstract("19711588"), "49-year-old")
must(abstract("11153986"), "one partial, one complete")
must(abstract("36469101"), "NR4A3 rearrangement was confirmed by FISH in 38/52")
must(abstract("7560205"), "Cytokeratin 19 was present in odontogenic epithelium")
must(abstract("36379683"), "unexpected t(11;22)")
assert [
    pub[i].findtext(".//Language")
    for i in ["12723492", "12909830", "16337717", "16528507"]
] == ["fre", "fre", "fre", "ger"]


def body(k):
    return flat(xml(k).find(".//body"))


must(
    body("PMC4492482"),
    "all 10 patients",
    "0.4 cm",
    "1.6×1.1 cm",
    "mammary carcinoma",
    "24.4",
    "Grade 2",
    "refused chemotherapy",
)
must(flat(xml("PMC4492482").findall(".//fig")[-1]), "mammary carcinoma")
must(
    body("PMC5474342"),
    "including the present case",
    "(48)",
    "42%",
    "was not performed",
    "skull base",
)
must(
    body("PMC10498572"),
    "lateral part of the left mandible",
    "lateral part of the right mandible",
    "exclusively in EMC",
    "60.4%",
    "Synovial sarcoma(OST)",
    "Four months after surgery",
)
must(body("PMC6933961"), "Betz et al.[38]2007188/UVNasal septumSurgery13Yes/alive")
must(body("PMC7563993"), "Rarer (<5%) NR4A3 fusion partners include FUS")
must(body("PMC9248243"), "only a single case reported")
must(
    body("PMC12504171"), "Lubana et al. 2015", "Li et al. 2023", "Romañach et al. 2017"
)
for n in ["03600649", "05836571", "01659203", "02180867", "06526897"]:
    assert "NCT" + n in body("PMC12504171")


def section(n):
    return js("ct" + n)["protocolSection"]


assert len(section("03600649")["armsInterventionsModule"]["armGroups"]) == 3
out = section("05836571")["outcomesModule"]
assert [x["measure"] for x in out["primaryOutcomes"]] == [
    "Progression-free survival (PFS)"
]
assert out["secondaryOutcomes"][0]["measure"] == "Objective response rate"
assert (
    section("01659203")["designModule"]["designInfo"]["allocation"] == "NON_RANDOMIZED"
)
flow = js("ct02180867")["resultsSection"]["participantFlowModule"]["periods"][0][
    "milestones"
][0]
assert flow["type"] == "STARTED"
assert [int(s["numSubjects"]) for s in flow["achievements"]] == [
    10,
    11,
    10,
    49,
    48,
    6,
    6,
]
assert section("02180867")["designModule"]["enrollmentInfo"]["count"] == 140
assert section("06526897")["designModule"]["enrollmentInfo"] == {
    "type": "ACTUAL",
    "count": 0,
}
assert js("qeu")["hitCount"] == 0
assert js("qoa2")["response"]["header"]["total"]["$"] == 1


def pdf(k, page):
    return subprocess.check_output(
        ["pdftotext", "-layout", "-f", str(page), "-l", str(page), str(cache / k), "-"],
        text=True,
    ).splitlines()


def column(lines, a, b):
    return re.sub(r"\s+", "", "".join(s[a:b] for s in lines).replace("\xad", ""))


r = pdf("rpdf", 12)
for a, b in [(0, 65), (65, None)]:
    must(column(r, a, b), "120mg/m2", "100mg/m2aftertwocycles")
h = column(pdf("PMC9890794pdf", 2), 0, 69)
must(
    h,
    "120mg/body/course",
    "aftertwocourses.Therefore,thedosewasreducedto100mg/bodyafterthreecourses",
)
print(
    "Source hashes, XML anchors, registry counts and both printed cisplatin passages verified."
)
