"""Verify paired decisions and recover vote inputs without redistributing abstracts."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[1]


def folder(end):
    return root / ("2026-12-16-emc-" + end)


def read(f):
    with f.open() as fp:
        return list(csv.DictReader(fp))


p = folder("systematic")
v = read(here / "roster.csv")
dec = read(here / "decisions.csv")
votes = read(here / "votes.csv")
s = json.loads((here / "sources.json").read_text())
strong = re.compile(
    r"(?i)extra[\s-]?skeletal.{0,60}?(?:chondro|myxoid|\bCS\b)|\b(?:H?EMC[-‐–]?SS|EMCS?|EM-CHS|NR4A3|CHN[12]?|TAF15[/:\-]+TEC)\b|myxoid.{0,8}?chondro|chondrosarcoma.{0,10}?myxoid|\b9231\b"
)


def clean(x):
    return " ".join(" ".join(x.itertext()).split()) if x is not None else ""


def digest(f):
    with f.open("rb") as st:
        return hashlib.file_digest(st, "sha256").hexdigest()


def evidence(raw):
    from lxml import etree

    inputs = {}
    for k, r in s["items"].items():
        assert digest(raw / k) == r["sha256"]
        if k == "u7":
            work = json.loads((raw / k).read_text())["message"]
            assert v[10]["record"] == "DOI:" + work["DOI"] and work["title"] == [
                v[10]["title"]
            ]
            inputs[k, v[10]["record"]] = ("", "eng metadata")
        else:
            for e in ET.parse(raw / k).getroot():
                inputs[k, "PMID:" + e.findtext(".//PMID")] = (
                    clean(e.find(".//Abstract")),
                    e.findtext(".//Language"),
                )
    blocks = []
    for r in v:
        ab, lang = inputs[r["file"], r["record"]]
        assert r["language"] == lang and bool(ab) == (r["abstract"] == "yes")
        blocks.append(f"\n{r['rank']}. {r['title']}\n{ab}\n")
    assert (
        hashlib.sha256("".join(blocks).encode()).hexdigest() == s["reader_input_sha256"]
    )
    anchors = {
        70: [
            "3 63.1/M ExMC (unknown) 588 Rad (Adj) No NED",
            "Extraskeletal Myxoid Chondrosarcoma (ExMC)",
        ],
        80: ["Extra skeletal Myxoid Chondrosarcoma 5 (7.0)"],
        81: ["20 M 51 STS Extraskeletal myxoid chondrosarcoma"],
        144: [
            "Bone/Other sarcomas in single agent arm",
            "extraskeletal myxoid chondrosarcoma (1)",
        ],
        365: ["Extraskeletal myxoid chondrosarcoma (1) 5.6"],
        391: ["extraskeletal myxoid chondrosarcoma (n=1)"],
        53: ["Extraskeletal myxoid chondrosarcoma 1 (3)"],
        75: ["Extraskeletal myxoid chondrosarcoma, n (%) 2 (3.0) 2 (5.4) 0 (0.0)"],
        93: ["13-year-old girl presented with an extra-skeletal myxoid chondrosarcoma"],
        163: ["EMS , extraskeletal myxoid chondrosarcoma"],
        192: ["8 F 72 Extra-skeletal myxoid chondrosarcoma 2 40.6 97 PD N n/a"],
        208: ["EWSR1-NRF4A3", "TAF1-NRFA3"],
        211: [
            "one extra-skeletal myxoid chondrosarcoma in the gemcitabine and docetaxel group",
            "both are included in the intention-to-treat analysis and received treatment",
        ],
        227: ["13 65.0 3 Epithelioid 2 EWSR1-NR4A3 fusion"],
        235: ["3 of extraskeletal myxoid chondrosarcomas"],
        264: ["stable disease", "extraskeletal myxoid chondrosarcoma (15 months)"],
        316: [
            "M 57 Extraskeletal myxoid chondrosarcoma Left wrist/forearm",
            "M 59 Extraskeletal myxoid chondrosarcoma Left knee",
        ],
        401: [
            "2 85 F extraskeletal myxoid buttock",
            "11 72 M extraskeletal myxoid thigh + + lung",
        ],
    }
    counts = Counter()
    rescued = []
    for r in dec:
        key = r["body"]
        if not key:
            continue
        assert digest(raw / key) == pinned[key]["sha256"]
        doc = etree.parse(str(raw / key))
        if r["rank"] == "144":
            # Count both arms, including each separately labeled EMC entry.
            table = doc.find(".//table-wrap")
            rows = {
                clean(row.find("td")): [
                    clean(node).split(" ")[0] for node in row.findall("td")[1:3]
                ]
                for row in table.findall(".//tr")
                if row.find("td") is not None
            }
            for j, arm in enumerate(("single", "dual")):
                note = next(
                    clean(node)
                    for node in table.findall(".//fn")
                    if f"{arm} agent arm" in clean(node)
                )
                assert note.count("extraskeletal myxoid chondrosarcoma (1)") == 1
                counts_in_note = [int(n) for n in re.findall(r"\((\d+)\)", note)]
                expected = int(rows["Bone b"][j]) + int(rows["Other c"][j])
                assert expected == [11, 8][j]
                unlabeled = note.count(", (1),")
                assert unlabeled == (1 if arm == "dual" else 0)
                assert sum(counts_in_note) == [11, 9][j]
                assert sum(counts_in_note) - unlabeled == expected
        body = doc.find(".//body")
        text = " ".join("".join(body.itertext()).split()) if body is not None else ""
        body_hits = len(strong.findall(text))
        # Some XML records keep tables and figure captions apart from the main text.
        floats = doc.xpath(
            "//table-wrap[not(ancestor::body)]|//fig[not(ancestor::body)]"
        )
        other_hits = sum(
            len(strong.findall(" ".join("".join(node.itertext()).split())))
            for node in floats
        )
        assert body_hits + other_hits == int(r["hits"])
        counts["floats"] += bool(floats)
        counts["float_matches"] += bool(other_hits)
        counts["body_matches"] += bool(body_hits)
        counts["body_dd"] += bool(body_hits) and r["code_pair"] == "DD"
        if other_hits and not body_hits:
            rescued.append(int(r["rank"]))
        for anchor in anchors.pop(int(r["rank"]), []):
            assert anchor in clean(doc.getroot()), (key, anchor)
    assert not anchors
    assert counts == {
        "floats": 138,
        "float_matches": 39,
        "body_matches": 225,
        "body_dd": 105,
    }
    assert rescued == [
        70,
        80,
        81,
        116,
        121,
        125,
        144,
        168,
        174,
        177,
        207,
        210,
        245,
        277,
        280,
        288,
        298,
        331,
        346,
        364,
        369,
        388,
        389,
    ]


diag = folder("diagnosis")
extra = read(diag / "additions/records.csv")
old = {r["record"] for r in extra}
citing = [
    r
    for r in read(diag / "additions/liu.csv")
    if r["stratum"] == "candidate" and r["record"] not in old
]
previous = (
    {r["record"] for r in read(folder("recurrence") / "screen/crosswalk.csv")}
    | {
        r["record"]
        for r in read(folder("survival") / "screen/roster.csv")
        if r["stratum"] not in ["addition", "recheck"]
    }
    | {
        r["record"]
        for r in read(diag / "screen/roster.csv")
        if r["stratum"] == "linked"
    }
)
linked = read(p / "metadata/linked.csv")
queue = [r for r in linked if "PMID:" + r["pmid"] not in previous]
assert len(previous) == 714 and len(extra) == 19 and len(citing) == 22
assert "PMID:34700853" in previous and len(linked) == 1849 and len(queue) == 1169
assert len(v) == len(dec) == len({r["record"] for r in v}) == 401
assert not previous.intersection(s["identifiers"])
assert set(s["identifiers"]) == {r["record"] for r in v}
assert len(votes) == 802 and sum(r["abstract"] == "yes" for r in v) == 385
assert Counter(r["language"] for r in v) == {"eng": 399, "eng metadata": 1, "ger": 1}
pinned = {r["key"]: r for r in read(p / "bodies/sources.csv") if r["status"] == "200"}
pinned.update(
    {
        k: r
        for k, r in json.loads((diag / "additions/sources.json").read_text())[
            "items"
        ].items()
        if k.startswith("PMC") and r.get("status") == 200
    }
)
index = {r["record"]: r["pmcid"] for r in read(p / "inventory.csv")}
index.update({r["record"]: r["pmcid"] for r in extra + citing})
for i, (r, d, a) in enumerate(zip(v, dec, extra + citing + queue[:360], strict=True)):
    assert r["rank"] == d["rank"] == str(i + 1)
    assert r["title"] == a["title"] and r["record"] == d["record"] == (
        a.get("record") or "PMID:" + a["pmid"]
    )
    assert r["stratum"] == ("candidate" if i < 19 else "citing" if i < 41 else "linked")
    assert s["identifiers"][r["record"]] == (
        "https://pubmed.ncbi.nlm.nih.gov/" + a["pmid"] + "/"
        if a["pmid"]
        else "https://doi.org/" + a["doi"]
    )
    key = index.get(r["record"])
    assert d["body"] == (key if key in pinned else "")
    assert d["hits"].isdigit() if d["body"] else d["hits"] == ""
    pair = votes[i * 2 : i * 2 + 2]
    assert all(x["rank"] == r["rank"] for x in pair)
    assert [w["reader"] for w in pair] == [
        ["bleed", "phase"],
        ["spine", "trab"],
        ["smart", "lung"],
    ][i % 3]
    assert d["code_pair"] == "".join(w["code"] for w in pair) and d[
        "material_pair"
    ] == "".join(w["material"] for w in pair)
    diff = sum(len(set(d[f])) for f in ["code_pair", "material_pair"]) > 2
    assert d["rationale"] and d["rationale"].startswith("Keep both readings.") == diff
assert Counter(d["code_pair"] for d in dec) == {
    "DD": 201,
    "UU": 175,
    "DU": 10,
    "UD": 15,
}
assert Counter(d["material_pair"] for d in dec) == {
    "NN": 305,
    "??": 71,
    "?N": 16,
    "N?": 9,
}
assert sum(d["rationale"].startswith("Keep both readings.") for d in dec) == 47
assert sum(bool(r["body"]) for r in dec[:41]) == 19
assert sum(bool(r["body"]) for r in dec) == 305
assert sum(int(r["hits"] or 0) > 0 for r in dec) == 248
assert sum(int(r["hits"] or 0) > 0 and r["code_pair"] == "DD" for r in dec) == 113
assert Counter(d["route"] for d in dec) == {
    "primary": 23,
    "secondary": 16,
    "research": 14,
    "inspect_body": 191,
    "context": 93,
    "uncertain": 64,
}
assert all(dec[i - 1]["route"] == "primary" for i in [93, 192, 211, 264, 316, 401])
assert all(dec[i - 1]["route"] == "research" for i in [163, 227, 235])
if len(sys.argv) > 1:
    evidence(Path(sys.argv[1]))
print("Verified 401 pairs, 47 disagreements and 305 body routes")
