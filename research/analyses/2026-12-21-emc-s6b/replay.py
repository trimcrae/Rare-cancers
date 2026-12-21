"""Replay S6 from the extracts. Enumerate alternatives and test full group membership."""

import argparse
import csv
from itertools import combinations, product
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu

BASE = Path(__file__).resolve().parent
GENES = ("PXN", "TYMS", "H1FX")
PROBES = {
    "A": (("7967002", "7967021"), ("8019842",), ("8090555",)),
    "B": (("201087_at", "211823_s_at"), ("202589_at", "217684_at"), ("204805_s_at",)),
}
PRINTED = {
    "A": (("-0.02", "0.793"), ("+0.02", "0.739"), ("-0.26", "0.129")),
    "B": (("-0.52", "0.061"), ("-0.44", "0.085"), ("+0.64", "0.001")),
}


def read(name):
    with (BASE / name).open() as f:
        return list(csv.DictReader(f))


def emit(name, rows, write):
    if write:
        with (BASE / name).open("w", newline="") as f:
            output = csv.DictWriter(f, rows[0], lineterminator="\n")
            output.writeheader()
            output.writerows(rows)
    assert read(name) == [{k: str(v) for k, v in r.items()} for r in rows], name


def measure(x, i, j, panel):
    for k, g in enumerate(GENES):
        a, b = x[i, k], x[j, k]
        test = mannwhitneyu(
            a,
            b,
            alternative="two-sided",
            method="exact" if panel == "A" else "asymptotic",
            use_continuity=True,
        )
        yield (a.mean(), b.mean(), a.mean() - b.mean(), test.statistic, test.pvalue)


def compare(panel, group, x, selected, pairs):
    """Compare ordered values, preserving ties. IDs cannot be read off the figure."""
    points = read("points.csv")
    checks = read("checks.csv")
    values, scales = [], []
    for k, g in enumerate(GENES):

        def here(r):
            return (r["panel"], r["gene"], r["group"]) == (panel, g, group)

        (c,) = filter(here, checks)
        pts = list(filter(here, points))
        assert int(c["n"]) == len(pts) == selected.sum()
        z = np.array([float(pt["value"]) for pt in pts])
        scale = abs(float(c["slope_px"]))
        assert np.all(np.diff(z) >= 0)
        np.testing.assert_allclose(
            [float(pt["y"]) for pt in pts],
            float(c["intercept_px"]) - scale * z,
            rtol=0,
            atol=0.0002,
        )
        values.append(z)
        scales.append(scale)
        for rank, (v, obs) in enumerate(
            zip(np.sort(x[selected, k]), z, strict=True), 1
        ):
            pairs.append(
                dict(
                    panel=panel,
                    gene=g,
                    group=group,
                    rank=rank,
                    figure=obs,
                    geo=f"{v:.8f}",
                    absolute_error_px=f"{abs(v - obs) * scale:.6f}",
                )
            )
    y = np.column_stack(values)
    scale = np.array(scales)
    errors = np.max(abs(np.sort(x[selected], axis=0) - y) * scale, axis=0)
    assert max(errors) < 0.15
    if panel == "B":
        # Necessary condition for each array, irrespective of histology.
        # Repeat without H1FX to see if the two other genes alone specify
        # both groups. This is a retrospective sensitivity analysis.
        for count in (3, 2):
            dist = (
                np.min(abs(x[:, None, :count] - y[None, :, :count]), axis=1)
                * scale[:count]
            )
            candidates = np.flatnonzero(dist.max(axis=1) <= 1)
            # A bijective match of scalar observations within tolerance
            # exists iff sorted values match within tolerance for that gene.
            feasible = []
            for ids in combinations(candidates, len(y)):
                err = (
                    abs(np.sort(x[list(ids), :count], axis=0) - y[:, :count])
                    * scale[:count]
                )
                if np.max(err) <= 1:
                    feasible.append(ids)
            assert feasible == [tuple(np.flatnonzero(selected))]
            print(
                group,
                GENES[:count],
                len(candidates),
                "candidates,",
                len(feasible),
                "feasible set of",
                len(y),
                "at 1 px",
            )
    return errors


def alternatives(data, x, labels, i, j, write):
    rows = []

    def check(method, values, case, other):
        row = dict(
            method=method,
            case=" | ".join(sorted(set(labels[case]))),
            comparison=" | ".join(sorted(set(labels[other]))),
            n_case=case.sum(),
            n_other=other.sum(),
        )
        matches = 0
        for g, stats, target in zip(
            GENES, measure(values, case, other, "B"), PRINTED["B"]
        ):
            pair = (f"{stats[2]:+.2f}", f"{stats[4]:.3f}")
            row[g + "_delta"], row[g + "_p"] = pair
            matches += sum(a == b for a, b in zip(pair, target))
        rows.append(dict(**row, matched_fields=matches))
        return matches

    # Consider all assignments of intact classes to either group or neither.
    classes, inv, sizes = np.unique(labels, return_counts=True, return_inverse=True)
    assert len(classes) == 10
    for assignment in product(range(3), repeat=len(classes)):
        if tuple(np.bincount(assignment, weights=sizes, minlength=3)) != (27, 19, 59):
            continue
        key = np.array(assignment)[inv]
        if check("whole classes", x, key == 1, key == 2) == 6:
            assert np.array_equal(key == 1, i) and np.array_equal(key == 2, j)
    assert (
        len(rows) == 36 and sum(r["case"] == "Myxoid liposarcoma" for r in rows) == 10
    )
    assert sorted(r["matched_fields"] for r in rows)[-2:] == [2, 6]
    check("all others", x, i, ~i)
    check("all others except lipoma", x, i, ~i & (labels != "Lipoma"))
    check("no offset", np.log2(np.column_stack([v.mean(axis=1) for v in data])), i, j)
    check(
        "log before averaging",
        np.column_stack([np.log2(1 + v).mean(axis=1) for v in data]),
        i,
        j,
    )
    for choice in product(*PROBES["B"]):
        vals = np.column_stack(
            [v[:, probes.index(p)] for v, probes, p in zip(data, PROBES["B"], choice)]
        )
        check("single " + " ".join(choice), np.log2(1 + vals), i, j)
    assert sum(r["matched_fields"] == 6 for r in rows) == 1
    emit("alternatives.csv", rows, write)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    write = parser.parse_args().write
    results, pairs = [], []
    for panel in "AB":
        records = read(f"arrays_{panel}.csv")
        data = [
            np.array([[float(r[p]) for p in use] for r in records])
            for use in PROBES[panel]
        ]
        x = np.column_stack([v.mean(axis=1) for v in data])
        if panel == "A":
            i = np.array(
                [
                    r["title"].startswith("Extraskeletal myxoid chondrosarcoma ")
                    for r in records
                ]
            )
            j = ~i
            assert i.sum() == 6 and j.sum() == 36
        else:
            x = np.log2(1 + x)
            labels = np.array([r["histology"] for r in records])
            i = labels == "Myxoid liposarcoma"
            j = (~i) & (np.char.find(labels, "sarcoma") >= 0)
            assert (len(records), i.sum(), j.sum()) == (105, 19, 59)
            assert [
                r["gsm"] for r in records if r["histology"] == "Myxoid liposarcoma"
            ] == [f"GSM{n}" for n in range(149115, 149134)]
            assert {
                r["study_histology"]
                for r in records
                if r["histology"] == "Myxoid liposarcoma"
            } == {"Myxoid/round cell liposarcoma"}
            alternatives(data, x, labels, i, j, write)
        case = compare(panel, "case", x, i, pairs)
        control = compare(panel, "control", x, j, pairs)
        for k, (a, b, d, u, p) in enumerate(measure(x, i, j, panel)):
            assert (f"{d:+.2f}", f"{p:.3f}") == PRINTED[panel][k]
            results.append(
                dict(
                    panel=panel,
                    gene=GENES[k],
                    n_case=i.sum(),
                    n_other=j.sum(),
                    mean_case=f"{a:.8f}",
                    mean_other=f"{b:.8f}",
                    difference=f"{d:+.9f}",
                    published=PRINTED[panel][k][0],
                    U=u,
                    p=f"{p:.9f}",
                    published_p=PRINTED[panel][k][1],
                    max_px_case=f"{case[k]:.6f}",
                    max_px_other=f"{control[k]:.6f}",
                )
            )
    emit("results.csv", results, write)
    emit("comparison.csv", pairs, write)
    print(
        "Six differences and six p-values reproduced at published precision. All 360 heights within 0.15 pixel."
    )


if __name__ == "__main__":
    main()
