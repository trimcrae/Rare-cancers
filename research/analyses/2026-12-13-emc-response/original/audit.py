"""Check the 10 original cases. Standard library only. All contrasts are exploratory."""

import argparse
import csv
import hashlib
import io
import itertools as it
from math import sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def ranks(x):
    # Twice the midrank is integral, even for tied observations.
    return {i: 1 + sum((v < u) + (v <= u) for v in x.values()) for i, u in x.items()}


def corr(a, b, ids):
    def centered(x):
        r = ranks({i: x[i] for i in ids})
        mu = sum(r.values()) / len(ids)
        return [r[i] - mu for i in ids]

    u, v = centered(a), centered(b)
    d = sqrt(sum(x * x for x in u) * sum(x * x for x in v))
    return round(sum(x * y for x, y in zip(u, v)) / d, 6) if d else ""


def counts(a, b, x):
    delta = [x[i] - x[j] for i in a for j in b]
    up = sum(d > 0 for d in delta)
    tie = delta.count(0)
    return [up, tie, len(delta) - up - tie, len(delta)]


def score(values, ids):
    rows = [ranks({i: int(row[i]) for i in ids}) for row in values]
    return {i: sum(r[i] for r in rows) for i in ids}


def allocations(ids, subset, partner, numeric):
    # Compare arbitrary ID order, with a two-sided descriptive count.
    def strength(first):
        a, _, b, _ = counts(first, set(ids) - set(first), numeric)
        return abs(a - b)

    groups = {}
    for code in sorted(set(partner.values())):
        g = [i for i in ids if partner[i] == code]
        groups[code] = list(it.combinations(g, len(set(subset).intersection(g))))
    locked = [sum(parts, ()) for parts in it.product(*groups.values())]
    for rule, assignments in [
        ("fixed size", list(it.combinations(ids, len(subset)))),
        ("fixed size within partner", locked),
    ]:
        hits = sum(strength(a) >= strength(subset) for a in assignments)
        yield [rule, hits, len(assignments)]


def audit(source):
    labels = read(source / "labels.csv")
    values = read(source / "values.csv")
    immune = read(HERE / "immune.csv")
    ids = [r["sample"] for r in labels]
    partner = {r["sample"]: r["NR4A3_partner"] for r in labels}
    recist = {r["sample"]: r["RECIST"] for r in labels}
    ts = [r["sample"] for r in labels if r["group"] == "Dimensional response"]
    nts = [i for i in ids if i not in ts]
    assert len(ids) == len(set(ids)) == len(immune) == 10
    assert set(ids) == {r["sample"] for r in immune}
    assert all(r["shrinkage"] == ("TS" if r["sample"] in ts else "NTS") for r in immune)
    assert len(values) == 10 and all(float(r["fold_change"]) > 0 for r in values)
    x = {"ID": {i: int(i) for i in ids}}
    for key in ["CD3", "CD8", "CD8_over_CD3", "CD163"]:
        x[key] = {
            r["sample"]: -1.0 if r[key] == "<1" else float(r[key]) for r in immune
        }
    censored = [i for i in ids if x["CD3"][i] == -1]
    assert len(censored) == 3
    # All weak orderings, including ties. These placeholders only encode rank.
    orders = {
        tuple(ranks(dict(enumerate(z))).values())
        for z in it.product(range(3), repeat=3)
    }
    assert len(orders) == 13
    pr = [i for i in ids if recist[i] == "PR"]
    pd = [i for i in ids if recist[i] == "PD"]
    others = [i for i in ids if i not in pr]
    assert set(pr) <= set(ts) and set(pd) <= set(nts)
    tests = [
        ("shrinkage", ts, nts),
        ("PR_vs_nonPR", pr, others),
        ("PR_vs_PD", pr, pd),
        ("PR_vs_SD_with_shrinkage", pr, [i for i in ts if i not in pr]),
        ("SD_vs_PD_without_shrinkage", [i for i in nts if i not in pd], pd),
    ]
    comparisons, allocation, sensitivity = [], [], []
    for name, a, b in tests:
        for subset in ["all", "EWS"]:
            first, second = [
                [i for i in group if subset == "all" or partner[i] == "EWS"]
                for group in (a, b)
            ]
            both = first + second
            s = score(values, both)
            prefix = [name, subset, len(first), len(second)]
            for key, marker in dict(x, figure=s).items():
                comparisons.append(prefix + [key] + counts(first, second, marker))
            for line in allocations(both, first, partner, x["ID"]):
                allocation.append(prefix + line)
            # Both study groups contain different numbers of censored observations.
            alternatives = []
            for order in sorted(orders):
                test = dict(x["CD3"])
                test.update(zip(censored, [v / 10 for v in order]))
                hi, tie, _, _ = counts(first, second, test)
                alternatives.append(hi + tie / 2)
            sensitivity.append(prefix + [min(alternatives), max(alternatives)])
    fixed = score(values, ids)
    assert all(
        abs(fixed[r["sample"]] / 200 - float(r["mean_percentile_rank"])) < 1e-9
        for r in read(source / "scores.csv")
        if r["contrast"] == "dimensional"
    )
    associations = [
        [
            key,
            corr(marker, fixed, ids),
            corr(marker, fixed, ts),
            corr(marker, fixed, nts),
        ]
        for key, marker in x.items()
    ]
    genes = {r["gene"]: {i: int(r[i]) for i in ids} for r in values}
    linked = []
    for gene, v in dict(genes, figure=fixed).items():
        for key, marker in x.items():
            if key == "ID":
                continue
            leave = [corr(marker, v, [j for j in ids if j != i]) for i in ids]
            linked.append(
                [
                    gene,
                    key,
                    corr(marker, v, ids),
                    corr(marker, v, ts),
                    corr(marker, v, nts),
                    min(leave),
                    max(leave),
                ]
            )
    # Preserve full ten-sample score and split PR contrasts by selection stratum.
    pieces = []
    for a, b, title in [
        (pr, nts, "PR_vs_no_shrinkage"),
        (pr, [i for i in ts if i not in pr], "PR_vs_SD_in_shrinkage"),
        ([i for i in nts if i not in pd], pd, "SD_vs_PD_in_no_shrinkage"),
    ]:
        for key, marker in [("figure", fixed), ("ID", x["ID"])]:
            pieces.append([title, key] + counts(a, b, marker))
    common = "contrast subset first_n second_n "
    return {
        "genes": (
            "gene marker rho_all rho_shrinkage rho_no_shrinkage omit_one_min omit_one_max",
            linked,
        ),
        "fixed_score": ("contrast marker higher tied lower total", pieces),
        "pairs": (common + "marker higher tied lower total", comparisons),
        "correlation": ("marker rho_all rho_shrinkage rho_no_shrinkage", associations),
        "allocation": (
            common + "label_rule at_least_observed_either_direction possible",
            allocation,
        ),
        "censoring": (
            common + "CD3_min_win_equivalents CD3_max_win_equivalents",
            sensitivity,
        ),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        type=Path,
        default=HERE.parents[1] / "2026-12-12-emc-lung" / "figure",
    )
    parser.add_argument("--pdf", type=Path)
    parser.add_argument("--write", action="store_true")
    options = parser.parse_args()
    if options.pdf:
        digest = hashlib.sha256(options.pdf.read_bytes()).hexdigest()
        assert (
            digest == "d4c465946c1a167b0e142835e362d2b69fd9936d3b869684b3ae5215ec423b7d"
        )
    for name, (header, rows) in audit(options.source).items():
        buf = io.StringIO()
        csv.writer(buf, lineterminator="\n").writerows([header.split()] + rows)
        path = HERE / (name + ".csv")
        if options.write:
            path.write_text(buf.getvalue())
        elif path.read_text() != buf.getvalue():
            raise ValueError(f"Replay failed: {name}")
        print(name, len(rows))
