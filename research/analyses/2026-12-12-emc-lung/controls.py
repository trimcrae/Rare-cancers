"""Robustness checks on non-EMC records. See decisions.md for selection history."""

import itertools

import numpy as np
import pandas as pd

PREFIXES = {
    "broad": "",
    "vascular": "angiogenesis_",
    "response": "prpd_",
    "figure": "figure_",
}
N = 5000
SEED = 20261212


def superiority(a, b):
    """Pair superiority with midrank credit. Last dimension indexes individuals."""
    delta = np.asarray(a)[..., :, None] - np.asarray(b)[..., None, :]
    return ((delta > 1e-12) + 0.5 * (np.abs(delta) <= 1e-12)).mean(axis=(-1, -2))


def exact(scores, labels):
    """Equal weight per diagnosis. Every allocation holds stratum site totals fixed."""
    stats = []
    choices = []
    for _, block in labels.groupby("hist"):
        vals = scores.loc[block.index].values
        y = block.site.eq("lung").to_numpy()
        assert 0 < y.sum() < len(vals)
        stats.append(superiority(vals[y], vals[~y]))
        dist = []
        for ids in itertools.combinations(range(len(y)), int(y.sum())):
            islung = np.isin(np.arange(len(y)), ids)
            dist.append(superiority(vals[islung], vals[~islung]))
        choices.append(dist)
    null = np.mean(list(itertools.product(*choices)), axis=1)
    obs = np.mean(stats)
    loo = [np.delete(stats, k).mean() for k in range(len(stats))]
    return [
        len(labels),
        len(stats),
        sum(x > 0.5 for x in stats),
        obs,
        min(loo),
        max(loo),
        len(null),
        np.sum(null >= obs - 1e-12),
        np.mean(null >= obs - 1e-12),
    ]


def strata_check():
    ids = pd.read_csv("inputs/diagnoses.csv", index_col="public_code")
    rows = []
    for key, pre in PREFIXES.items():
        s = pd.read_csv(pre + "other_SARC_scores.csv", index_col="public_code")
        sub = s.join(ids, how="inner")
        sub = sub[sub.site.isin(["lung", "soft_tissue"])]
        rows.append([key, *exact(sub.rank_difference, sub)])
    pd.DataFrame(
        rows,
        columns=[
            "list",
            "n",
            "strata",
            "favor_lung",
            "equal_weight",
            "omit_one_min",
            "omit_one_max",
            "assignments",
            "as_high",
            "upper_tail_fraction",
        ],
    ).to_csv("strata.csv", index=False)


def operator(ranks, positive, negative):
    values = ranks[positive].mean(axis=-2)
    return values - ranks[negative].mean(axis=-2) if negative.shape[-1] else values


def draw_match(rng, bins, assigned, pool):
    """Uniform draw without replacement in each bin. Preserve direction membership."""
    out = np.empty((N, len(assigned)), int)
    for b in np.unique(bins[assigned]):
        cols = np.flatnonzero(bins[assigned] == b)
        ids = np.flatnonzero((bins == b) & pool)
        if len(cols) > len(ids):
            raise ValueError("Insufficient controls in expression bin")
        # Independent random keys in each row.
        for i in range(0, N, 250):
            picks = np.argpartition(
                rng.random((min(N - i, 250), len(ids))), len(cols) - 1, axis=1
            )[:, : len(cols)]
            # Shuffle the selected set before assigning genes to positive and negative slots.
            out[i : i + len(picks), cols] = ids[rng.permuted(picks, axis=1)]
    return out


def site_specific(score, md, key):
    rows = []
    for site, n in md.biopsy_tissue.value_counts().items():
        if n < 10:
            continue
        keep = (
            np.ones(len(md), bool)
            if site == "lung"
            else md.biopsy_tissue.ne("lung").to_numpy()
        )
        strata = []
        members = 0
        for _, block in md[keep].groupby("cohort"):
            y = block.biopsy_tissue.eq(site)
            if not y.any() or y.all():
                continue
            v = score.loc[block.index]
            strata.append(superiority(v[y], v[~y]))
            members += sum(y)
        if strata:
            rows.append(
                [
                    key,
                    site,
                    n,
                    members,
                    len(strata),
                    sum(x > 0.5 for x in strata),
                    np.mean(strata),
                ]
            )
    return rows


def controls():
    rng = np.random.default_rng(SEED)
    metadata = pd.read_csv("meta.txt", sep="\t", index_col=0)
    capt = metadata[metadata.index.str.contains("-capt-")]
    sarc = capt.loc[
        capt.sample_source.isin(pd.read_csv("other_SARC_scores.csv").public_code)
    ]
    outside = capt[~capt.cohort.isin(["SARC", "MISC", "LUNG"])]
    assert (
        sarc.sample_source.is_unique
        and outside.sample_source.is_unique
        and len(sarc) == 52
    )
    df = pd.read_csv(
        "m.txt.gz",
        sep="\t",
        index_col=0,
        usecols=["sample", *sarc.index, *outside.index],
    )
    df.index = df.index.str.split(".").str[0]
    df = df[~df.index.duplicated(keep=False)]
    assert np.isfinite(df.to_numpy()).all()
    panels = {}
    for key, pre in PREFIXES.items():
        sig = pd.read_csv(pre + "mapping.csv")
        sig = sig[sig.in_MET500].set_index("ens")
        if key == "broad":
            panels["broad_no_lung_peak"] = sig[sig.peak_tissue != "Lung"]
        panels[key] = sig
    assert all(x.index.isin(df.index).all() for x in panels.values())
    pool = ~df.index.isin(set().union(*(set(x.index) for x in panels.values())))
    x = df[sarc.index]

    # Ten mean bins crossed with ten standard deviation bins. Keep all ties together.
    def group(s):
        return np.minimum(9, (s.rank(pct=True) * 10).astype(int)).to_numpy()

    bins = group(x.mean(axis=1)) * 10 + group(x.std(axis=1))
    ranks = x.rank(axis=1, pct=True).to_numpy()
    alt = df[outside.index].rank(axis=1, pct=True).to_numpy()
    lung = sarc.biopsy_tissue.eq("lung").to_numpy()
    soft = sarc.biopsy_tissue.eq("soft_tissue").to_numpy()
    comparisons = []
    sites = []
    for key, sig in panels.items():
        pos = df.index.get_indexer(sig.index[sig.fold_sign == 1])
        neg = df.index.get_indexer(sig.index[sig.fold_sign == -1])
        real = operator(ranks, pos, neg)
        obs = superiority(real[lung], real[soft])
        if key in PREFIXES:
            saved = pd.read_csv(
                PREFIXES[key] + "other_SARC_scores.csv", index_col="public_code"
            )
            np.testing.assert_allclose(
                real, saved.loc[sarc.sample_source, "rank_difference"], atol=1e-10
            )
        controls = draw_match(rng, bins, np.r_[pos, neg], pool)
        null = operator(ranks, controls[:, : len(pos)], controls[:, len(pos) :])
        fraction = superiority(null[:, lung], null[:, soft])
        comparisons.append(
            [
                key,
                len(pos),
                len(neg),
                obs,
                N,
                np.sum(fraction >= obs - 1e-12),
                np.mean(fraction >= obs - 1e-12),
                *np.quantile(fraction, [0.025, 0.5, 0.975]),
            ]
        )
        sites.extend(
            site_specific(
                pd.Series(operator(alt, pos, neg), index=outside.index), outside, key
            )
        )
    pd.DataFrame(
        comparisons,
        columns=[
            "list",
            "n_pos",
            "n_neg",
            "observed",
            "draws",
            "as_high",
            "upper_tail_fraction",
            "q025",
            "median",
            "q975",
        ],
    ).to_csv("panel_controls.csv", index=False)
    pd.DataFrame(
        sites,
        columns=[
            "list",
            "site",
            "records",
            "usable_site_records",
            "strata",
            "favor_site",
            "equal_weight",
        ],
    ).to_csv("organ_controls.csv", index=False)


if __name__ == "__main__":
    strata_check()
    controls()
