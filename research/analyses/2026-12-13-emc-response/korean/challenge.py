"""Sensitivity analyses chosen after seeing the Korean cohort comparisons."""

import argparse
import sys
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd
from analyze import HERE, PREV, SEED, compare, load, panels, score

sys.path.insert(0, str(PREV))
from controls import N, draw_match, operator

sys.path.insert(0, str(HERE.parent / "raw"))
from source import load as load_arrays


def run(folder):
    counts, d, ens = load(folder)
    raw = pd.read_excel(
        folder / "10101793-crt-2022-251-Supplementary-Table-5.xlsx", skiprows=1
    )
    raw.index = raw["sample"].str.replace("^YCC0+", "YCC", regex=True)
    d["purity"] = raw.purity
    assert raw.index.is_unique and d.purity.notna().sum() == 15
    p, _ = panels(ens, counts)
    x = counts.div(counts.sum(axis=1), axis=0) * 1e6
    y = d.Response.eq("R").to_numpy()
    others = d.Histology.eq("others").to_numpy()
    named = d.loc[~others].reset_index(drop=True)
    choices = []
    for name, block in named.groupby("Histology"):
        choices.append(
            list(combinations(block.index, int(block.Response.eq("R").sum())))
        )
    permutations = [
        np.isin(np.arange(len(named)), np.concatenate(ids)) for ids in product(*choices)
    ]
    assert len(permutations) == 12
    rng = np.random.default_rng(SEED)
    pool = ~x.columns.isin(set().union(*(set(s.index) for s in p.values())))
    logged = np.log1p(x)

    def group(v):
        return np.minimum(9, (v.rank(pct=True) * 10).astype(int)).to_numpy()

    bins = group(logged.mean()) * 10 + group(logged.std())
    rank = x.rank(axis=0, pct=True).T.to_numpy()
    stress = []
    for k in ["broad", "no_lung_peak", "ten", "vascular", "PRPD", "endothelial"]:
        sig = p[k]
        val = score(x[sig.index].to_numpy(), sig)
        total = compare(val, y)
        observed = compare(val[~others], y[~others])
        dist = np.array(
            [compare(val[~others], assignment) for assignment in permutations]
        )
        loo = []
        for hist in d.Histology.unique():
            retain = d.Histology.ne(hist).to_numpy()
            labels = y[retain]
            loo.append(compare(val[retain], labels) / (sum(labels) * sum(~labels)))
        pos = x.columns.get_indexer(sig.index[sig > 0])
        neg = x.columns.get_indexer(sig.index[sig < 0])
        assert min(np.r_[pos, neg]) >= 0
        other = draw_match(rng, bins, np.r_[pos, neg], pool)
        sim = compare(
            operator(rank, other[:, : len(pos)], other[:, len(pos) :]).round(12), y
        )
        purity = d.assign(s=val)[["purity", "s"]].dropna().rank().corr().iloc[0, 1]
        stress.append(
            [
                k,
                total,
                N,
                sum(sim >= total),
                min(loo),
                max(loo),
                observed,
                len(dist),
                min(dist),
                np.median(dist),
                max(dist),
                sum(dist >= observed),
                purity,
            ]
        )
    _, probes, array, _ = load_arrays()
    detection = array.xs("detected", axis=1, level=1).mean(axis=1)
    selected = []
    master = p["broad"]
    inv = {v: k for k, v in ens.items() if v in master.index}
    for label, eligible in [
        ("Agilent any", detection >= 0),
        ("Agilent 80%", detection >= 0.80),
        ("Agilent all", detection == 1),
    ]:
        syms = probes[eligible.reindex(probes.index)]
        ids = ens.reindex(syms.unique()).dropna()
        signs = master[master.index.isin(ids)]
        assert len(signs) and all(inv[a] in set(syms) for a in signs.index)
        v = score(x[signs.index].to_numpy(), signs)
        neg = d.Change.lt(0).to_numpy()
        selected.append(
            [
                label,
                len(signs),
                sum(signs > 0),
                sum(signs < 0),
                compare(v, y),
                compare(v, neg),
            ]
        )
    cols = [
        "list",
        "wins",
        "controls",
        "controls_ge",
        "omit_diagnosis_min",
        "omit_diagnosis_max",
        "named_wins",
        "allocations",
        "min",
        "median",
        "max",
        "as_high",
        "rho_purity",
    ]
    yield "challenges", pd.DataFrame(stress, columns=cols)
    yield (
        "transfer",
        pd.DataFrame(
            selected,
            columns=[
                "list",
                "mapped",
                "positive",
                "negative",
                "objective_wins",
                "shrink_wins",
            ],
        ),
    )
    origin = d.origin.eq("Metastasis")
    verified = d.origin.notna()
    rows = []
    for name, sig in p.items():
        v = score(x[sig.index].to_numpy(), sig)
        rows.append([name, compare(v[verified], origin[verified])])
    yield "origin", pd.DataFrame(rows, columns=["list", "metastasis_over_primary_wins"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--write", action="store_true")
    a = parser.parse_args()
    with TemporaryDirectory() as temp:
        for k, t in run(a.cache or Path(temp)):
            dest = HERE / (k + ".csv")
            txt = t.to_csv(index=False, float_format="%.8g", lineterminator="\n")
            if a.write:
                dest.write_text(txt)
            elif txt != dest.read_text():
                raise ValueError(k)
            print(k, len(t))
