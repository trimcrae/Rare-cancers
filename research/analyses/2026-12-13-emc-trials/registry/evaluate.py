"""Check the manually reviewed candidate dispositions and extract relevant counts."""

import argparse
import collections
import gzip
import hashlib
import json
import re
from pathlib import Path

from screen import ROOT, checkfile


def main(cache, write):
    sources = json.loads((ROOT / "sources.json").read_text())

    def read(name):
        data = gzip.decompress((cache / name).read_bytes())
        (meta,) = [p for p in sources["registry_pages"] if p["name"] == name]
        assert hashlib.sha256(data).hexdigest() == meta["sha256"]
        return {
            s["protocolSection"]["identificationModule"]["nctId"]: s
            for s in json.loads(data)["studies"]
        }

    out = [
        [
            "nct",
            "endpoint",
            "local_group_key",
            "group",
            "count_or_value",
            "denominator",
            "units",
            "interpretation",
        ]
    ]
    studies = read("focus")

    def num(m, g):
        (n,) = [
            v["value"] for d in m["denoms"] for v in d["counts"] if v["groupId"] == g
        ]
        return n

    rs = studies["NCT03217266"]["resultsSection"]
    base = rs["baselineCharacteristicsModule"]
    (bg,) = [
        g
        for g in base["groups"]
        if g["title"] == "Group I: Cohort A: Dose Level 1 (3x/Week)"
    ]
    (central,) = [
        m for m in base["measures"] if m["title"] == "Histology from Central Review"
    ]
    (emc,) = [
        c
        for k in central["classes"]
        for c in k["categories"]
        if c.get("title") == "Extraskeletal myxoid chondrosarcoma"
    ]
    v = {x["groupId"]: int(x["value"]) for x in emc["measurements"]}
    assert (
        v[bg["id"]] == v["BG009"] == 1
        and sum(v.values()) == 2
        and num(base, bg["id"]) == "3"
    )
    out.append(
        [
            "NCT03217266",
            central["title"],
            bg["id"],
            bg["title"],
            1,
            3,
            "EMC cases",
            "baseline subgroup",
        ]
    )
    vals = []
    for i, m in enumerate(rs["outcomeMeasuresModule"]["outcomeMeasures"]):
        if i >= 7:
            assert not m.get("groups")
            out.append(
                ["NCT03217266", m["title"], "", "", "", "", "", m["reportingStatus"]]
            )
            continue
        if i == 0:
            continue  # summary across dose levels
        (group,) = [
            g for g in m["groups"] if g["title"] == "Cohort A: Dose Level 1 (3x/Week)"
        ]
        assert (
            "wild-type p53" in m["populationDescription"] and num(m, group["id"]) == "3"
        )
        for k in m["classes"]:
            for c in k["categories"]:
                (cell,) = [r for r in c["measurements"] if r["groupId"] == group["id"]]
                vals.append(int(cell["value"]))
                out.append(
                    [
                        "NCT03217266",
                        m["title"] + " " + c.get("title", ""),
                        group["id"],
                        group["title"],
                        cell["value"],
                        3,
                        m["unitOfMeasure"],
                        "mixed arm",
                    ]
                )
    assert vals == [0, 0, 0, 1, 2, 0, 1, 1, 0]
    for n, match, indices in [
        ("NCT00642941", "Cohort 7c:", [0, 4, 10]),
        ("NCT02601950", "Other INI1-negative:", [0]),
        ("NCT02564900", "Dose Expansion: HER2-expressing Other Solid Tumors", range(7)),
    ]:
        for i in indices:
            m = studies[n]["resultsSection"]["outcomeMeasuresModule"][
                "outcomeMeasures"
            ][i]
            (g,) = [x for x in m["groups"] if x["title"].startswith(match)]
            N = num(m, g["id"])
            x = ""
            if n == "NCT00642941":
                (x,) = [
                    r["value"]
                    for k in m["classes"]
                    for c in k["categories"]
                    for r in c["measurements"]
                    if r["groupId"] == g["id"]
                ]
            if n == "NCT02564900":
                assert (
                    "extraskeletal myxoide chondrosarcoma" in m["description"].lower()
                )
            out.append(
                [
                    n,
                    m["title"],
                    g["id"],
                    g["title"],
                    x,
                    N,
                    m["unitOfMeasure"],
                    "EMC group" if x else "mixed, no subgroup estimate",
                ]
            )
    for n in sorted(
        set(studies) - {"NCT03217266", "NCT00642941", "NCT02601950", "NCT02564900"}
    ):
        ae = studies[n]["resultsSection"]["adverseEventsModule"]
        (ev,) = [
            e
            for e in ae["seriousEvents"]
            if re.search("extraskeletal.*chondrosarcoma", e["term"], re.IGNORECASE)
        ]
        for x in ev["stats"]:
            (g,) = [g for g in ae["eventGroups"] if g["id"] == x["groupId"]]
            out.append(
                [
                    n,
                    ev["term"],
                    g["id"],
                    g["title"],
                    x["numAffected"],
                    x["numAtRisk"],
                    "participants affected",
                    "adverse-event label only",
                ]
            )
    checkfile("groups.csv", out, write)
    f = [["nct", "brief_title", "protocol_context"]]
    for n, s in sorted(read("target.000").items()):
        ps = s["protocolSection"]
        string = json.dumps(ps)
        a = re.search(
            r"extra[ -]?skeletal.{0,12}myxoi|myxoi.{0,8}chond|chordoid sarcoma|chondrosarcoma of soft",
            string,
            re.IGNORECASE,
        )
        f.append(
            [
                n,
                ps["identificationModule"]["briefTitle"],
                ("EMC group" if n == "NCT00642941" else "protocol match only")
                if a
                else "other search match",
            ]
        )
    checkfile("protocol.csv", f, write)
    print(collections.Counter(v[-1] for v in f[1:]))
    print("Validated study records", sorted(studies))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("cache", type=Path)
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    main(a.cache, a.write)
