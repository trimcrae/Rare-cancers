"""Offline logical checks. --source verifies the pinned registry and article XML."""

import argparse
import csv
import hashlib
import io
import json
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABEL = "Cohort 7c: Extraskeletal Myxoid Chondrosarcoma"


def registry(study):
    s = study["resultsSection"]
    assert study["protocolSection"]["identificationModule"]["nctId"] == "NCT00642941"

    def gid(groups):
        ids = [g["id"] for g in groups if g["title"] == LABEL]
        assert len(ids) == 1
        return ids[0]

    flow = s["participantFlowModule"]
    f = gid(flow["groups"])
    phase = flow["periods"][0]
    numbers = {
        elem["type"]: int(c["numSubjects"])
        for field in ["milestones", "dropWithdraws"]
        for elem in phase[field]
        for c in elem.get("achievements", elem.get("reasons"))
        if c["groupId"] == f
    }
    assert [
        numbers[k] for k in ("STARTED", "Disease progression", "Withdrawal by Subject")
    ] == [11, 10, 1]
    non_ewing = {g["id"] for g in flow["groups"] if "Ewing" not in g["title"]}
    (started,) = [
        k["achievements"] for k in phase["milestones"] if k["type"] == "STARTED"
    ]
    assert (
        sum(int(c["numSubjects"]) for c in started if c["groupId"] in non_ewing) == 186
    )
    assert f == "FG008"
    baseline = s["baselineCharacteristicsModule"]
    bg = gid(baseline["groups"])
    assert [
        v["value"]
        for d in baseline["denoms"]
        for v in d["counts"]
        if v["groupId"] == bg
    ] == ["11"]
    out = [
        [
            "measure_number",
            "title",
            "cohort",
            "key",
            "participants",
            "value",
            "units",
            "lower95",
            "upper95",
            "comment",
        ]
    ]
    for i, m in enumerate(s["outcomeMeasuresModule"]["outcomeMeasures"], 1):
        if not any(g["title"] == LABEL for g in m["groups"]):
            continue
        g = gid(m["groups"])
        (den,) = [
            a["value"] for d in m["denoms"] for a in d["counts"] if a["groupId"] == g
        ]
        values = [
            a
            for x in m.get("classes", [])
            for c in x["categories"]
            for a in c["measurements"]
            if a["groupId"] == g
        ]
        assert len(values) <= 1
        v = values[0] if values else {}
        out.append(
            [
                str(i),
                m["title"],
                LABEL,
                g,
                den,
                v.get("value", ""),
                m.get("unitOfMeasure", ""),
                v.get("lowerLimit", ""),
                v.get("upperLimit", ""),
                v.get("comment", ""),
            ]
        )
    return out


def compare(rows, name, write):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    path = ROOT / name
    if write:
        path.write_text(buf.getvalue())
    assert path.read_text() == buf.getvalue()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--write", action="store_true")
    p.add_argument("--source", type=Path)
    args = p.parse_args()
    if args.source:
        src = json.loads((ROOT / "sources.json").read_text())
        for k in ("single", "xml"):
            assert (
                hashlib.sha256((args.source / k).read_bytes()).hexdigest()
                == src[k]["sha256"]
            )
        compare(
            registry(json.loads((args.source / "single").read_bytes())),
            "registry.csv",
            args.write,
        )
        root = ET.parse(args.source / "xml")
        t = [
            " ".join(" ".join(el.itertext()).split())
            for el in root.findall(".//table-wrap")
        ]
        assert "EMC/MLS 12 (7)" in t[0] and "Stable disease 10 4 6 22 42 (26)" in t[1]
        assert "percentages have been rounded up" in t[1]
        prose = " ".join("".join(root.getroot().itertext()).split())
        assert "32% of those with extraskeletal myxoid chondrosarcoma" in prose
    r = {
        int(row["measure_number"]): row
        for row in csv.DictReader((ROOT / "registry.csv").open())
    }
    assert [(r[i]["participants"], r[i]["value"]) for i in [1, 5, 11]] == [
        ("11", v) for v in ["0", "62.34", "18.00"]
    ]
    assert [r[k]["key"] for k in [1, 5, 6, 8, 11]] == [
        "OG007",
        "OG007",
        "OG006",
        "OG008",
        "OG008",
    ]

    # Percentage rounded to nearest 0.01 percentage point.
    def match(x):
        return F(62335, 100000) <= x < F(62345, 100000)

    assert not any(match(F(k, n)) for n in range(1, 12) for k in range(n + 1))
    results = [
        [
            "ordered_exits",
            "events",
            "censors",
            "remaining",
            "km",
            "min_next_tied_events_to_half",
        ]
    ]
    for n in range(12):
        for path in product("EC", repeat=n):
            s = F(1)
            for i, z in enumerate(path):
                if z == "E":
                    s *= F(10 - i, 11 - i)
            assert not F(62340, 100000) <= s < F(62350, 100000)  # truncation never fits
            if match(s):
                rem = 11 - n
                jump = next(
                    (k for k in range(1, rem + 1) if s * F(rem - k, rem) <= F(1, 2)), ""
                )
                results.append(
                    ["".join(path), path.count("E"), path.count("C"), rem, str(s), jump]
                )
    compare(results, "paths.csv", args.write)
    assert len(results) == 13 and {r[4] for r in results[1:]} == {"48/77"}
    assert [r[0] for r in results[1:] if r[2] <= 1] == ["EEECE"]
    assert not any(
        F(315, 1000) <= F(k, n) < F(325, 1000) or 31 * n < 100 * k <= 32 * n
        for n in range(1, 13)
        for k in range(n + 1)
    )
    targets = (41, 32, 19, 10)
    hits = [[k for k in range(23) if (100 * k + 21) // 22 == v] for v in targets]
    assert hits == [[9], [7], [4], [2]] and sum(h[0] for h in hits) == 22
    print("Passed. 4095 ordered prefixes, 12 matches. Pooled SD sensitivity:", hits)


if __name__ == "__main__":
    main()
