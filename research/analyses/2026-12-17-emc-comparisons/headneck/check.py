"""Offline row checks. A directory argument also validates the public cache."""

import csv
import hashlib
import json
import statistics
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent


def rows(name):
    with (here / (name + ".csv")).open(encoding="utf8", newline="") as f:
        data = list(csv.DictReader(f))
    assert all(None not in r and None not in r.values() for r in data)
    return data


manifest = json.loads((here / "sources.json").read_text())
items = manifest["items"]
sources = manifest["identifiers"]
checks = rows("checks")
coverage = rows("coverage")
links = rows("passages")
assert [r["id"] for r in checks] == [f"headneck-{i:02}" for i in range(1, 53)]
assert all(all(v.strip() for v in r.values()) for r in checks + coverage + links)
assert len(coverage) == 39 and len(links) == 10
assert {r["status"] for r in checks} <= {
    "compatible",
    "conditional",
    "conflict_as_printed",
    "unresolved",
}
assert {r["stream"] for r in checks} <= {
    "secondary",
    "primary",
    "mixed_context",
    "downstream",
}
assert {r["outcome"] for r in coverage} == {"Checked", "Unresolved", "Not applicable"}
keys = {r["report"] for r in checks}
assert len(keys) == 5 and keys == {r["record"].lower() for r in coverage}
for key in keys:
    assert key.removeprefix("pmid:") in sources
    assert {r["area"] for r in coverage if r["record"].lower() == key} == {
        "text",
        "results",
        "figures",
        "tables",
        "supplements",
        "linked sources",
    }
for r in links:
    assert r["source"] in keys and items[r["evidence"]]["sha256"]
    assert r["citing"].removeprefix("PMID:") in sources
allrows = rows("cases")
prior = allrows[:-1]
assert sorted(int(r["ref"]) for r in prior) == list(range(3, 15))
assert len({r["pmid"] for r in prior}) == 12
assert all(r["pmid"] in sources for r in prior)
assert allrows[-1]["case"] == "Li"
assert sum(bool(r["Shi_reference"] and r["Wang_prior"]) for r in prior) == 8
cross = here.parent.parent / "2026-12-17-emc-checkpoint/cranialaudit/overlap.csv"
if cross.exists():
    with cross.open(encoding="utf8") as f:
        previous = {
            r["record"]: (r["Shi_reference"], r["teen_Table_I_prior_row"])
            for r in csv.DictReader(f)
        }
    for r in prior:
        assert previous.get("PMID:" + r["pmid"], ("", "")) == (
            r["Shi_reference"],
            r["Wang_prior"],
        )


def distribution(key, table=allrows):
    return Counter(r[key] for r in table)


def median(table):
    return statistics.median(int(r["age"]) for r in table)


assert (median(allrows), median(prior)) == (41, 42)
assert sum(int(r["age"]) >= 18 for r in allrows) == 10
assert distribution("sex") == {"M": 5, "F": 8}
assert distribution("bone") == {"N": 8, "Y": 3, "NA": 2}
assert distribution("calcification") == {"N": 10, "Y": 1, "NA": 2}
assert [
    round(100 * n / d, 1) for n, d in [(3, 13), (2, 13), (2, 12), (3, 11), (11, 13)]
] == [23.1, 15.4, 16.7, 27.3, 84.6]
assert sum("cerebellum" in r["location"] for r in allrows) == 2
assert distribution("rt_listed", prior) == {"yes": 6, "pre": 1, "no": 5}
assert sorted(
    int(r["outcome_months"])
    for r in prior
    if r["rt_listed"] == "yes" and r["recurrences"] == "0"
) == [3, 6, 12, 20, 24]
assert distribution("recurrences", prior) == {"1": 2, "2": 1, "NA": 2, "0": 7}
assert distribution("recurrences", [r for r in prior if r["surgery"] == "GTR"]) == {
    "1": 1,
    "2": 1,
    "NA": 1,
    "0": 6,
}
assert distribution("died", prior)["yes"] == 2
assert [round(n / 19 * 100, 1) for n in (11, 6, 2)] == [57.9, 31.6, 10.5]
assert 79 - 27 == 52 and 6080 / 100 == 60.8 and 54 / 27 == 2
assert round(2.221 / 0.677, 2) == 3.28 and 10 ** (-3 - (-5)) == 100
assert 10**2 == 100  # square mm per square cm
assert round(min(2.54, 1.8) - max(1.69, 0.62), 2) == 0.11
if len(sys.argv) == 2:
    root = Path(sys.argv[1])
    for k, v in items.items():
        assert v.get("url")
        if v.get("sha256"):
            assert hashlib.sha256((root / k).read_bytes()).hexdigest() == v["sha256"], k

    def js(k):
        return json.loads((root / k).read_text())

    def xml(k):
        return ET.parse(root / k)

    def plain(e):
        return " ".join("".join(e.itertext()).split())

    def require(text, *phrases):
        for p in phrases:
            assert p in text, p

    def pdf(k):
        return " ".join(
            subprocess.check_output(["pdftotext", str(root / k), "-"]).decode().split()
        )

    for k in ("xrjournal", "upnor", "upro", "up38974434", "up29492125"):
        assert js(k)["message"]["total-results"] == 0
    assert not js("jrfor") and not js("semjr")["data"]
    for p in ("29492125", "38974434"):
        assert {r["citing"] for r in links if r["source"] == "pmid:" + p} == {
            "PMID:" + e["id"] for e in js("ep" + p)["citationList"]["citation"]
        }
    aliases = [js(k)["message"] for k in ("crossms", "crossms2")]
    assert (
        len(
            {
                (d["title"][0].lower(), tuple(a["family"].lower() for a in d["author"]))
                for d in aliases
            }
        )
        == 1
    )
    require(
        pdf("jrpdf"),
        "complete resection with negative margins",
        "partial resection was performed",
        "6 males, 7 females",
        "43.5 years",
        "23.1%",
        "15.4%",
        "4 recurrences",
        "6 cases with long-term local control",
    )
    require(
        pdf("norpdf"),
        "2.221 x 10-3 cm2/sec",
        "0.677 x 10-3 cm2/sec",
        "1.80 x 10-3 cm2/sec",
        "meningiosarcoma",
    )
    require(
        plain(xml("norpr").getroot()),
        "0.45-0.69 x 10(-5) cm2/s",
        "0.62-1.8 x 10(-5) cm2/s",
    )
    require(pdf("ADC"), "0.40 to 0.69", "1/66/F")
    require(pdf("roman"), "hyaline cartilage", "lacks hyaline", "phenytoin 300mg")
    require(plain(xml("pub2").getroot()), "sphenoidal sinus of a 71-year-old")
    require(
        plain(xml("pub0").getroot()),
        "16 and 19 months",
        "right frontal mass",
        "heavily calcified",
    )
    require(
        plain(xml("pub4").getroot()),
        "synaptophysin (72%)",
        "S-100 protein (17%)",
        "lower extremities (83%)",
    )
    a = xml("PMC11226283")
    b = xml("PMC5820899")
    assert not a.findall(".//supplementary-material") and not b.findall(
        ".//supplementary-material"
    )
    assert len(a.findall(".//fig")) == 2 and len(b.findall(".//fig")) == 3
    t = [plain(r[-1]) for r in a.findall(".//table-wrap//tr")[1:]]
    assert len(t) == 18
    assert [i for i, v in enumerate(t[:-1], 1) if ", recurrence" in v] == [
        3,
        4,
        5,
        6,
        11,
        15,
    ]
    assert (
        sum("no recurrence" in v for v in t[:-1]) == 9
        and t[11] == "NR"
        and "ventriculitis" in t[0]
    )
    require(
        plain(a.getroot()),
        "10 months after",
        "reoperated. months after",
        "34 months",
        "nearly all",
    )
    require(
        plain(b.getroot()),
        "8 months after",
        "2 months after the second surgery",
        "9 months after the first surgery",
    )
    require(
        plain(xml("PMC8426030").getroot()), "9 months from previous treatment", "Govind"
    )
    print("Source cache verified")
print(
    "Verified five reports, 52 checks, 39 coverage entries, 10 citation comparisons and 13 table rows"
)
