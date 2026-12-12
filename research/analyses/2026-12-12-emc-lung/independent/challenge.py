"""Post hoc sensitivity to generic expression effects and within-panel sign assignment."""
from independent import HERE, specimens, panels, np, pd, argparse, Path


def compare(rank, indices, n_pos, groups):
    n_neg = indices.shape[1] - n_pos
    score = rank[indices[:, :n_pos]].sum(axis=1) * max(1, n_neg)
    score -= rank[indices[:, n_pos:]].sum(axis=1) * n_pos
    delta = score[:, groups == 'lung', None] - score[:, None, groups == 'M']
    return ((delta > 0) + 0.5 * (delta == 0)).mean(axis=(1, 2))


def run(x, meta, panel_map, repeats=1000):
    rng = np.random.default_rng(220538)
    labels = meta.group.to_numpy()
    rank = (2 * x.rank()).T.to_numpy()
    level = np.ceil(np.log1p(x).mean().rank(pct=True) * 5)
    detection = np.ceil((x > 0).mean() * 4)  # all-zero genes get their own stratum
    strata = (level * 10 + detection).to_numpy()
    omit = x.columns.isin(set().union(*(set(a.ens) for a in panel_map.values())))
    rows = []
    for panel, a in panel_map.items():
        genes = x.columns.get_indexer(a.sort_values('direction', ascending=False, kind='stable').ens)
        pos = (a.direction == 1).sum()
        observed = compare(rank, genes[None, :], pos, labels)[0]
        matched = np.empty((repeats, len(genes)), dtype=int)
        for b in np.unique(strata[genes]):
            loc = np.flatnonzero(strata[genes] == b)
            pool = np.flatnonzero((strata == b) & ~omit)
            matched[:, loc] = [rng.choice(pool, len(loc), replace=False) for _ in range(repeats)]
        tests = [('matched_genes', matched)]
        if pos < len(genes):
            tests.append(('permuted_signs', np.array([rng.permutation(genes) for _ in range(repeats)])))
        for method, shuffled in tests:
            sims = compare(rank, shuffled, pos, labels)
            rows.append([panel, method, observed, repeats, np.sum(sims >= observed),
                         np.median(sims), np.quantile(sims, 0.95)])
    return pd.DataFrame(rows, columns=['panel', 'control', 'observed_fraction', 'repeats',
                                        'at_least_observed', 'median_fraction', 'q95_fraction'])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--parent', type=Path, default=HERE.parent)
    ap.add_argument('--cache', type=Path)
    ap.add_argument('--write', action='store_true')
    args = ap.parse_args()
    x, meta = specimens(args.cache)
    out = run(x, meta, dict(panels(args.parent, x.columns)))
    main = pd.read_csv(HERE / 'independent.csv')
    reference = main[(main.subset == 'all') & (main.unit == 'specimen')
                     & (main.contrast == 'lung-local_M')].set_index('panel').fraction_higher
    assert np.allclose(out.observed_fraction, out.panel.map(reference))
    target = HERE / 'challenge.csv'
    table = out.to_csv(index=False, float_format='%.8f', lineterminator='\n')
    if args.write:
        target.write_text(table)
    elif target.read_text() != table:
        raise ValueError('Replay differs from aggregate report')
    print(len(out), 'control rows', 'written' if args.write else 'verified')
