"""Offline verification of manually abstracted aggregate counts. Python 3.9+."""

import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    return list(csv.DictReader((HERE / name).read_text(encoding="utf-8").splitlines()))


def wilson(x, n):
    z = 1.959963984540054
    b = x + z * z / 2
    a = z * math.sqrt(x * (1 - x / n) + z * z / 4)
    return [round(100 * t / (n + z * z), 1) for t in (b - a, b + a)]


def check(ok, label):
    if not ok:
        raise ValueError(label)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write", action="store_true", help="Regenerate scenarios.csv")
    p.add_argument(
        "--cache", type=Path, help="Verify optional downloaded files named by source id"
    )
    p.add_argument(
        "--repo", type=Path, help="Verify historical JSON in optional repo checkout"
    )
    a = p.parse_args()
    manifest = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))
    ids = {m["id"] for m in manifest}
    check(len(ids) == len(manifest), "duplicate id")
    for m in manifest:
        if m["id"] == "baseline":
            if not a.repo:
                continue
            path = a.repo / m["path"]
        elif a.cache:
            path = a.cache / m["id"]
        else:
            continue
        check(hashlib.sha256(path.read_bytes()).hexdigest() == m["sha256"], str(path))
    rec = {}
    for row in rows("records.csv"):
        key = row["key"]
        check(key not in rec and set(row["sources"].split()) <= ids, key)
        r = {
            k: int(v) if v else None
            for k, v in row.items()
            if k not in ("key", "study", "sources", "unit")
        }
        rec[key] = r
        nn = [
            r[k]
            for k in ("entered", "analysis", "classified", "response")
            if r[k] is not None
        ]
        check(nn == sorted(nn, reverse=True) and nn[-1] >= 0, key)
        if r["classified"]:
            check(
                r["classified"]
                == sum(
                    r[k] for k in ("response", "stable", "progression_or_refractory")
                ),
                key,
            )
    contrasts = {r["quantity"]: int(r["value"]) for r in rows("contrasts.csv")}
    paz = rec["pazopanib_phase2"]
    any_shrinkage = contrasts["any_shrinkage"]
    check(
        any_shrinkage + contrasts["no_shrinkage"] == paz["classified"],
        "pazopanib classified",
    )
    check(
        contrasts["stable_at_least_6_months"] + contrasts["stable_under_6_months"]
        == rec["drilon_courses"]["stable"],
        "Drilon course breakdown",
    )
    events = (
        paz["stable"]
        - contrasts["stable_at_risk_month10"]
        - contrasts["stable_censored_by_month10"]
    )
    print(
        f"Pazopanib: at least {any_shrinkage - paz['response']} had shrinkage without objective response. {events} PFS events by month 10 among {paz['stable']} with stable disease."
    )
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(
        [
            "claim",
            "endpoint",
            "denominator_rule",
            "events",
            "denominator",
            "percent",
            "denominators_in_member_order",
        ]
    )

    def emit(label, members, rule, field, control=False):
        counts = [rec[k][field] for k in members]
        x = sum(
            rec[k]["response"] + (rec[k]["stable"] if control else 0) for k in members
        )
        n = sum(counts)
        pct = round(100 * x / n, 1)
        writer.writerow(
            [
                label,
                "response_plus_stable" if control else "response",
                rule,
                x,
                n,
                pct,
                "+".join(map(str, counts)),
            ]
        )
        return [x, n, pct, *wilson(x, n)]

    for old in rows("baseline.csv"):
        label = old["claim"]
        members = old["members"].split()
        control = label == "A4"
        actual = emit(label, members, "historical", "legacy_n", control)
        check(
            actual
            == [
                float(old[k])
                for k in ("events", "denominator", "percent", "wilson_lo", "wilson_hi")
            ],
            label,
        )
        if label in ("A1", "A4", "A3"):
            emit(label, members, "explicit_categories", "classified", control)
        if label in ("A1", "A4"):
            for rule in ("analysis", "entered"):
                emit(label, members, rule, rule, control)
        if label == "A2":
            emit(label, members, "treated", "entered")
    for k in (
        "anthracycline_italian_rcn",
        "drilon_chemotherapy",
        "drilon_courses",
        "immunosarc1_sts_cohort",
        "pazopanib_phase2",
        "sunitinib_nivolumab_immunosarc2",
    ):
        for rule in ("entered", "analysis", "classified"):
            if rec[k][rule]:
                emit(k, [k], rule, rule)
    im = rec["sunitinib_nivolumab_immunosarc2"]
    rounded = lambda n: [
        round(100 * im[k] / n)
        for k in ("response", "stable", "progression_or_refractory")
    ]
    check(rounded(22) == [9, 82, 9] and rounded(23) == [9, 78, 9], "rounding")
    path = HERE / "scenarios.csv"
    if a.write:
        path.write_bytes(out.getvalue().encode())
    check(path.read_text(encoding="utf-8") == out.getvalue(), "scenario drift")
    print(
        "Verified aggregate arithmetic, four historical Wilson intervals and scenario table."
    )


if __name__ == "__main__":
    main()
