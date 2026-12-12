"""Post-result sensitivity analyses run by evaluate.py --challenge."""

import itertools
from pathlib import Path
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from controls import draw_match, operator, superiority, N, SEED


def stratified(meta, score, keys):
    """Pool pairs within groups, holding counts fixed in all reallocations."""
    counts = np.zeros(1)
    obs = 0
    pairs = 0
    groups = 0
    for _, group in meta.groupby(keys):
        y = group.label.eq("R").to_numpy()
        if y.all() or not y.any():
            continue
        groups += 1
        x = score[meta.index.get_indexer(group.index)]
        n = y.sum() * (len(y) - y.sum())
        pairs += n
        obs += n * superiority(x[y], x[~y])
        choices = []
        for inds in itertools.combinations(range(len(y)), y.sum()):
            mask = np.isin(np.arange(len(y)), inds)
            choices.append(n * superiority(x[mask], x[~mask]))
        counts = (counts[:, None] + np.asarray(choices)[None, :]).ravel()
    return [
        groups,
        pairs,
        obs,
        len(counts) if pairs else 0,
        int((counts >= obs - 1e-9).sum()) if pairs else 0,
    ]


def challenge(tumors, meta, panels, scores, lines, sensitive, save):
    rng = np.random.default_rng(SEED)
    pool = ~tumors.columns.isin(set().union(*(set(a.index) for a in panels.values())))
    ranks = tumors.rank(pct=True).to_numpy().T
    assert meta.index.equals(tumors.index) and np.isfinite(ranks).all()
    y = meta.label.eq("R").to_numpy()

    def bins(x):
        return np.minimum(9, (x.rank(pct=True) * 10).astype(int)).to_numpy()

    groups = bins(tumors.mean()) * 10 + bins(tumors.std())
    background = ranks[pool] - ranks[pool].mean(axis=1, keepdims=True)
    eigval, eigvec = np.linalg.eigh(background.T @ background)
    pc = eigvec[:, -1]
    print(
        "PC1 rank variance fraction", eigval[-1] / eigval.sum(), "background", sum(pool)
    )

    def compare(values, labels=y):
        return superiority(values[..., labels], values[..., ~labels])

    summary = []
    blocks = []
    models = []
    for name, signs in panels.items():

        def indices(columns):
            selected = signs[signs.index.isin(columns)]
            return [
                columns.get_indexer(selected.index[b])
                for b in [selected > 0, selected < 0]
            ]

        pos, neg = indices(tumors.columns)
        real = operator(ranks, pos, neg)
        np.testing.assert_allclose(real, scores[name], atol=1e-11)
        obs = compare(real)
        matched = draw_match(rng, groups, np.r_[pos, neg], pool)
        assert np.all(pool[matched]) and np.all(np.diff(np.sort(matched), axis=1) > 0)

        def count(sample):
            sampled = operator(ranks, sample[:, : len(pos)], sample[:, len(pos) :])
            return int((compare(sampled) >= obs - 1e-12).sum())

        shuffles = None
        if len(neg):
            ids = np.broadcast_to(np.r_[pos, neg], matched.shape)
            shuffles = count(rng.permuted(ids, axis=1))
        adjusted = real - pc * (real @ pc)
        summary.append(
            [
                name,
                obs,
                N,
                count(matched),
                shuffles,
                abs(np.corrcoef(real, pc)[0, 1]),
                compare(adjusted),
            ]
        )
        for keys in [["histology"], ["file_slide_id"], ["histology", "file_slide_id"]]:
            blocks.append([name, "+".join(keys), *stratified(meta, real, keys)])
        lp, ln = indices(lines.columns)
        val = operator(lines.rank(pct=True).to_numpy().T, lp, ln)
        models.append(
            [
                name,
                len(lp),
                len(ln),
                sensitive.sum(),
                (~sensitive).sum(),
                compare(val, sensitive),
            ]
        )
    save(
        pd.DataFrame(
            summary,
            columns=[
                "panel",
                "fraction",
                "draws",
                "matched_as_high",
                "shuffled_as_high",
                "abs_pc1_correlation",
                "after_pc1",
            ],
        ),
        "controls.csv",
    )
    save(
        pd.DataFrame(
            blocks,
            columns=[
                "panel",
                "within",
                "groups",
                "pairs",
                "wins_with_half_ties",
                "allocations",
                "as_high",
            ],
        ),
        "stratified.csv",
    )
    save(
        pd.DataFrame(
            models,
            columns=[
                "panel",
                "positive",
                "negative",
                "sensitive",
                "resistant",
                "sensitive_higher",
            ],
        ),
        "cell_lines.csv",
    )
