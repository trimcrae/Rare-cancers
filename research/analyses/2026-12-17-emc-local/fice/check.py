"""Replay Fice tables and survival calculations, optionally validating cached public files."""

import csv
import hashlib
import json
import statistics as st
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from itertools import combinations
from math import prod, sqrt
from pathlib import Path

here = Path(__file__).resolve().parent


def read(f):
    with (here / f).open(encoding="utf-8") as h:
        rows = list(csv.DictReader(h))
    assert all(None not in row and all(row.values()) for row in rows)
    return rows


facts = json.loads((here / "figures.json").read_text())
src = json.loads((here / "sources.json").read_text())
checks = read("checks.csv")
assert [x["id"] for x in checks] == [f"fice-{i:02}" for i in range(1, 36)]
assert {x["status"] for x in checks} == {
    "compatible",
    "conditional",
    "conflict_as_printed",
    "unresolved",
}
assert {x["report"] for x in checks} == {"10.1177/20363613221079754"}
coverage = read("coverage.csv")
assert len(coverage) == 17 and {x["record"] for x in coverage} == {"PMID:35251555"}
assert {x["area"] for x in coverage} == {
    "text",
    "tables",
    "figures",
    "linked sources",
    "supplements",
    "results",
}
refs = read("references.csv")
cites = read("passages.csv")
assert len(refs) == 20 and len(cites) == 18
assert all(r["source"] in json.dumps(src["identifiers"]) for r in refs + cites)


def group(k, v="Y"):
    return set(facts[k][v])


everyone = set(range(1, 16))
surgery = group("surgery")
pre = group("rt_before")
after = group("rt_after")
distant = group("rt_after", "Y b")
any_rt = pre | after | distant
without_note = any_rt - distant
awod = everyone - set().union(*facts["last"].values())
assert len(surgery) == 13 and len(pre) == 6 and len(after) == 3
assert pre & after == {9} and 9 not in surgery and len(distant) == 2
assert len(any_rt) == 10 and len(without_note) == 8 and len(awod) == 10
assert len(awod & any_rt) == 8 and len(awod & surgery & any_rt) == 7
assert len(surgery & pre) == 5 and len(surgery & (after | distant)) == 4
assert surgery & without_note == awod & surgery & any_rt
assert any_rt - surgery == {9} and group("last", "AWD") == {15} <= surgery - any_rt
assert group("lr") == group("met") == {10} <= everyone - any_rt
assert group("lr", "Y c") == {7} and group("lr", "blank") == {11} <= any_rt
assert group("met", "Y c") == group("last", "DFD") == distant
assert group("ct_before") == set(facts["under20"]) == {4, 5}
assert group("ct_after") == {4, 5, 8} and len(group("other")) == 4
assert group("last", "DWD") <= group("other")
# Every possible assignment of 12 excisions among the 13 surgery flags.
possible = Counter(
    (len(set(w) & any_rt), len(set(w) & any_rt & awod))
    for w in combinations(surgery, 12)
)
assert possible == Counter({(9, 7): 4, (8, 7): 2, (8, 6): 7})
assert len(group("combined")) == 9 and len(group("combined", "N/A")) == 2
assert round(4 / 13 * 100, 1) == 30.8
ages = facts["age_years"]
sizes = facts["size_cm"]
assert (sum(ages), st.median(ages), round(st.stdev(ages), 1)) == (776, 60, 20.4)
assert facts["region"] == {"LE": 9, "UE": 5, "AX": 1} and facts["male"] == {
    "M": 11,
    "F": 4,
}
assert (
    len(sizes) == 12
    and round(st.mean(sizes), 2) == 7.14
    and round(st.stdev(sizes), 1) == 5.4
)
assert (
    everyone - surgery == {3, 9}
    and facts["biopsy_only"] == [3, 15]
    and facts["no_size"] == [8]
)
assert round((sum(sizes) - 18.7) / 11, 2) == 6.09
large = facts["large_mm_months"]
assert set(map(int, large)) == {4, 9, 12} <= awod & any_rt
assert sorted(round(10 * v) for v in sizes if v > 10) == sorted(
    v[0] for v in large.values()
)
assert [k for k, (_, m) in large.items() if m >= 60] == ["4"]
times = facts["times_by_outcome"]
all_times = sorted(t for xs in times.values() for t in xs)
assert (
    len(all_times) == 15
    and sum(all_times) == 923.5
    and st.median(all_times) == 40
    and max(all_times) == 286
)


def risk(t):
    return sum(m >= t for m in all_times)


assert [risk(286 * i / 10) for i in range(11)] == [15, 8, 6, 3, 2, 1, 1, 1, 1, 1, 1]
assert risk(24) == 11 and risk(120) == risk(132) == 1
assert [risk(m) for m in (12, 60, 120)] == [12, 5, 1]
assert sorted(facts["dfd_months"].values()) == times["DFD"] == [10.5, 26]


def km(dss=False, shift=False):
    obs = sorted(
        (17 if shift and m == 26 else m, s == "DFD" or (s == "DWD" and not dss))
        for s, months in times.items()
        for m in months
    )
    assert len({m for m, e in obs}) == 15
    deaths = [(m, 15 - i) for i, (m, e) in enumerate(obs) if e]
    if not shift:
        assert deaths == (
            [(10.5, 13), (26, 10)] if dss else [(5, 15), (7, 14), (10.5, 13), (26, 10)]
        )
    out = []
    for year in [1, 5, 10]:
        n = [k for m, k in deaths if m <= 12 * year]
        s = 100 * prod(1 - 1 / k for k in n)
        w = 1.96 * s * sqrt(sum(1 / k / (k - 1) for k in n))
        out.append(tuple(round(a, 1) for a in (s, max(0, s - w), min(100, s + w))))
    return out


assert km() == [(80, 59.8, 100)] + [(72, 48.5, 95.5)] * 2
assert km(True) == [(92.3, 77.8, 100)] + [(83.1, 61.5, 100)] * 2
assert [km(dss, True)[1][0] for dss in [False, True]] == [73.3, 84.6]


def text(x):
    return " ".join("".join(x.itertext()).split())


# Digitized x positions, independently read on the 712 by 1010 archive Figure 3.
# The two yearly labels 0 and 24 fall at columns 118 and 692.
event_marks = [
    (33, 128, 5),
    (54, 132, 7),
    (80, 139, 10.5),
    (99, 170, 26),
    (603, 139, 10.5),
    (616, 170, 26),
]
censor_marks = [(591, 128, 5), (591, 132, 7)]
for os_row, dss_row, marks in [
    (80, 616, [(160, 21), (166, 24)]),
    (
        110,
        633,
        [
            (174, 28),
            (198, 40),
            (218, 50),
            (234, 58),
            (254, 68),
            (278, 80),
            (324, 103),
            (352, 117),
            (688, 286),
        ],
    ),
]:
    censor_marks.extend((y, x, m) for y in [os_row, dss_row] for x, m in marks)
assert len(censor_marks) == 24 and len(event_marks) == 6
for y, x, m in event_marks + censor_marks:
    assert abs((x - 118) * 288 / 574 - m) < 1
assert sorted(m for y, x, m in event_marks + censor_marks) == sorted(all_times * 2)


# Fice Discussion cites Paioli. Interpret counts as cumulative through each boundary.
# Alternative endpoints, synchronous events and rounding remain open.
local = {20: 2, 40: 4, 60: 6, 80: 7, 100: 8, 120: 8, 140: 9}
distant_events = {20: 8, 40: 16, 60: 19, 80: 23, 100: 26, 120: 26, 140: 26}
assert local[40] < (local[140] + 1) // 2 <= local[60]
assert (
    distant_events[20]
    < distant_events[140] // 2
    < distant_events[140] // 2 + 1
    <= distant_events[40]
)


def extract(rows):
    f = {}
    for name, k in {
        "male": 2,
        "region": 3,
        "grade": 5,
        "stage": 6,
        "combined": 7,
        "surgery": 8,
        "rt_before": 9,
        "rt_after": 10,
        "ct_before": 11,
        "ct_after": 12,
        "lr": 13,
        "met": 14,
        "other": 15,
    }.items():
        if k <= 6:
            f[name] = dict(Counter(r[k] for r in rows))
        else:
            f[name] = {}
            for r in rows:
                if r[k] != "N":
                    f[name].setdefault(r[k] or "blank", []).append(int(r[0]))
    f["age_years"] = sorted(int(r[1]) for r in rows)
    f["under20"] = [int(r[0]) for r in rows if int(r[1]) < 20]
    f["biopsy_only"] = [int(r[0]) for r in rows if r[4].endswith(" a")]
    f["no_size"] = [int(r[0]) for r in rows if r[4] == "N/A"]
    sized = [r for r in rows if int(r[0]) not in f["biopsy_only"] + f["no_size"]]
    f["size_cm"] = sorted(float(r[4]) for r in sized)
    f["large_mm_months"] = {
        r[0]: [round(10 * float(r[4])), int(r[16])] for r in sized if float(r[4]) > 10
    }
    f["last"] = {
        s: [int(r[0]) for r in rows if r[17] == s] for s in ("AWD", "DWD", "DFD")
    }
    f["times_by_outcome"] = {
        s: sorted(float(r[16]) for r in rows if r[17] == s) for s in times
    }
    f["dfd_months"] = {r[0]: float(r[16]) for r in rows if r[17] == "DFD"}
    return f


if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, item in src["items"].items():
        if "sha256" in item:
            data = (raw / key).read_bytes()
            assert hashlib.sha256(data).hexdigest() == item["sha256"] and len(
                data
            ) == int(item["bytes"]), key

    def xml(key):
        return ET.parse(raw / key).getroot()

    def js(key):
        return json.loads((raw / key).read_text())

    a = xml("PMC8891938")
    tabs = a.findall(".//table-wrap")
    rows = [[text(c) for c in tr] for tr in tabs[1].iter("tr")][1:]
    assert len(rows) == 15 and all(len(r) == 18 for r in rows)
    assert extract(rows) == facts
    assert all(r[6] in {"IA", "IB"} for r in rows if r[5] == "2")
    assert rows[9][16] == "286" and "30.1" in text(tabs[0])
    assert len(list(a.iter("fig"))) == 3 and not a.findall(".//supplementary-material")
    assert len(xml("listing").findall(".//{*}Key")) == 9
    for phrase in [
        "within 17 months",
        "minimum of 5 years",
        "Nine of 12 patients underwent wide local excision with adjuvant",
        "alternative rearrangement",
        "greater than 15 cm",
        "median age of 51.7",
    ]:
        assert phrase in text(a), phrase
    assert (raw / "pdf").read_bytes().startswith(b"%PDF")
    pubs = list(xml("refs").iter("PubmedArticle"))
    assert len(pubs) == 21 and not pubs[0].findall(".//CommentsCorrections")
    for item, ref, p in zip(refs, a.iter("ref"), pubs[1:], strict=True):
        ids = {z.get("pub-id-type"): text(z).lower() for z in ref.iter("pub-id")}
        indexed = {
            z.get("IdType"): text(z).lower()
            for z in p.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert (
            ids["doi"] == indexed["doi"]
            and ids["pmid"] == indexed["pubmed"] == item["source"].split("/")[-2]
        )
    assert (
        "Tock" in text(list(a.iter("ref"))[1])
        and js("crMc")["message"]["author"][1]["family"] == "Rock"
    )
    assert "native NOR1 and SIX3" in text(pubs[19]) and "NOR1" in text(xml("gene2"))
    assert "up to 15 cm" in text(xml("PMC5791230"))
    grimer = (raw / "grimer").read_text()
    assert all(v in grimer for v in ["3.516", "8.531", "Up to 15 cm", "Up to 20 cm"])
    assert (
        js("updates")["message"]["total-results"] == 0
        and js("oa")["is_retracted"] is False
    )
    assert js("ct")["studies"] == []
    found = {r["doi"].lower() for r in js("oac")["results"]}
    assert (
        found == {r["source"] for r in cites}
        and len(found) == js("oac")["meta"]["count"]
    )
    assert len(js("oc")) == len(list(xml("cit").iter("PubmedArticle"))) == 11
    assert len(js("ss2")["data"]) == 13
    assert "post-operatively" in (raw / "ss2").read_text()
    assert b"Previous inadequate surgery" in (raw / "pitable1").read_bytes()
    # Optional pixel probe. All files are hash-checked even without Pillow.
    try:
        from PIL import Image
    except ImportError:
        print("No Pillow, using the recorded mark coordinates")
    else:
        with Image.open(raw / "fig5") as im:
            pix = im.convert("L")
            assert pix.size == (712, 1010)
            for y, x, m in (
                event_marks + censor_marks + [(338, 118, 0), (338, 692, 288)]
            ):
                assert pix.getpixel((x, y)) < 100, (x, y, m)
            print("Checked survival marks on the archive image")
    print("Public-source checks passed")
print(
    "Fice",
    len(checks),
    "checks, 20 references, 18 forward leads. OS and DSS in percent at 1, 5, 10 years",
    km(),
    km(True),
)
