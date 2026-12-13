"""Check group totals, limits on observed outcomes and optional public source snapshots."""

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def raw_checks(base, sources):
    for k, m in sources.items():
        check(hashlib.sha256((base / k).read_bytes()).hexdigest() == m["sha256"], k)
    for key, expected in [("alli", 2), ("heat", 1), ("heat10", 1), ("sel", 1)]:
        t = " ".join(re.sub("<[^>]*>", " ", (base / key).read_text()).lower().split())
        check(t.count("extraskeletal myxoid chondrosarcoma") == expected, key)
    for k in ["selreg", "allireg", "heatreg"]:
        d = json.loads((base / k).read_bytes())
        if k == "heatreg":
            check(not d["hasResults"], "heat")
            continue
        ms = d["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
        if k == "selreg":
            (q,) = [m for m in ms if "Best Overall Response" in m["title"]]
            check(
                [x["title"] for x in q["groups"]]
                == ["Liposarcoma", "Leiomyosarcoma", "Other Sarcoma"],
                k,
            )
            check(
                [int(x["value"]) for x in q["denoms"][0]["counts"]] == [19, 12, 23], k
            )
            check(
                [c["title"] for c in q["classes"]]
                == ["Complete Response (CR)", "Partial Response (PR)"],
                k,
            )
            for c in q["classes"]:
                check(
                    [int(x["value"]) for x in c["categories"][0]["measurements"]]
                    == [0, 0, 0],
                    k,
                )
        else:
            q = ms[0]
            check(
                [x["title"] for x in q["groups"][:2]]
                == ["Initial Single", "Initial Dual"],
                k,
            )
            check(
                [int(x["value"]) for x in q["denoms"][0]["counts"][:2]] == [42, 42], k
            )
            check(
                [
                    int(x["value"])
                    for x in q["classes"][0]["categories"][0]["measurements"][:2]
                ]
                == [2, 6],
                k,
            )
    print("Checked source digests, histology mentions and posted outcomes.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, help="Files named by source ID")
    opts = p.parse_args()
    s = {m["id"]: m for m in json.loads((HERE / "sources.json").read_bytes())}
    rows = list(csv.DictReader((HERE / "readings.csv").read_text().splitlines()))
    check(len(rows) == 5 and len({r["trial"] for r in rows}) == 3, "cohorts")
    for r in rows:
        check(set(r["sources"].split()) <= s.keys(), r)
        if r["emc_entered"]:
            # Smallest possible overlap of the enrolled EMC and efficacy sets.
            minimum = max(
                0,
                int(r["emc_entered"])
                + int(r["paper_efficacy"])
                - int(r["assigned_or_entered"]),
            )
            check(minimum == 0, r["group"])
        check(r["strict_category"] == r["strict_constraint"] == "unknown", r["group"])
    check(
        [int(r["registry_response_denominator"]) for r in rows[:3]]
        == [19 + 12 + 23, 42, 42],
        "posted n",
    )
    check(
        [int(r["registry_confirmed_or_objective"]) for r in rows[:3]] == [0, 2, 6],
        "posted responses",
    )
    # Measurable disease at baseline, including unevaluable response.
    for row, parts in zip(
        rows[3:], [[3, 31, 66, 8, 10], [1, 15, 73, 26, 11]], strict=True
    ):
        check(sum(parts) == int(row["paper_efficacy"]), row)
    # Manually read from Figure 2B. JPEG coordinates in README.
    origin, last, bar, days = 166, 484, 409, 350
    estimate = days * (bar - origin) / (last - origin)
    check(round(estimate) == 267, "approximate study duration")
    print(
        "Selinexor: about",
        round(estimate),
        "days in study. No response category derived.",
    )
    if opts.cache:
        raw_checks(opts.cache, s)
    print(
        "Verified three trial records. No forced best response in an assessable EMC participant."
    )


if __name__ == "__main__":
    main()
