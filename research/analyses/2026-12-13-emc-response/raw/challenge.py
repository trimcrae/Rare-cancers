"""Exploratory, after reviewing the initial raw comparisons. See additional.md."""

import gzip
import hashlib
import io
import os
import tempfile
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pandas as pd
from metrics import pairs, panel_defs, quantile, rho, save
from source import DRUG


def control_checks(scores, qc, samples):
    y = samples.label.eq("R")
    m = samples.file_slide_id
    outputs = []
    for name, x in scores.items():
        for field, z in qc.items():
            if field == "scan_day" or z.nunique() < 2:
                continue
            r = z.rank()
            close = r[y].to_numpy()[:, None] - r[~y].to_numpy()
            aligned = np.abs(close) <= 3
            same = m[y].to_numpy()[:, None] == m[~y].to_numpy()
            dif = np.round(x[y].to_numpy()[:, None] - x[~y].to_numpy(), 12)
            success = (dif > 0) + 0.5 * (dif == 0)
            residual = x - np.polyval(np.polyfit(r, x, 1), r)
            row = {
                "method": name,
                "field": field,
                "within_R_rho": rho(x[y], z[y]),
                "within_NR_rho": rho(x[~y], z[~y]),
                "linear_residual_fraction": pairs(residual, samples)["fraction"],
                "close_credit": success[aligned].sum(),
                "close_pairs": aligned.sum(),
                "close_slide_credit": success[aligned & same].sum(),
                "close_slide_pairs": (aligned & same).sum(),
            }
            outputs.append(row)
    save("sensitivity.csv", pd.DataFrame(outputs))


def platform(samples):
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(os.environ.get("GEO_CACHE", tmp)) / "soft"
        if not f.exists():
            with urlopen(
                "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156344/soft/GSE156344_family.soft.gz",
                timeout=180,
            ) as r:
                raw = r.read()
        else:
            raw = f.read_bytes()
        if (
            hashlib.sha256(raw).hexdigest()
            != "bd6bcd4bbc288ba1c8e64f80b2e9d7afec831492769c75a6dc0abc042c335e97"
        ):
            raise ValueError("GEO family file changed")
        with gzip.open(io.BytesIO(raw), "rt") as f:
            text = f.read()
        section = text.split("!platform_table_begin\n")[1].split("!platform_table_end")[
            0
        ]
        a = pd.read_csv(
            io.StringIO(section),
            sep="\t",
            dtype=str,
            keep_default_na=False,
            usecols=["ID", "CONTROL_TYPE", "GENE_SYMBOL"],
        )
        assert a.ID.is_unique
        p = (
            a[a.CONTROL_TYPE.eq("FALSE") & a.GENE_SYMBOL.ne("")]
            .set_index("ID")
            .GENE_SYMBOL
        )
        data = {}
        for entry in text.split("^SAMPLE = ")[1:]:
            if "Sarcoma Tissue Sample" not in entry:
                continue
            code = entry.split("!Sample_title = ")[1].split(":")[0]
            assert entry.splitlines()[0] == samples.at[code, "GSM"]
            body = entry.split("!sample_table_begin\n")[1].split("!sample_table_end")[0]
            data[code] = pd.read_csv(
                io.StringIO(body), sep="\t", index_col="ID_REF"
            ).VALUE
        values = pd.DataFrame(data).loc[p.index, samples.index]
        assert np.isfinite(values.values).all()
        return p, values


def match_by_quality(raw, samples, probes):
    # Use only label-free measurements to assign bins.
    p, deposited = platform(samples)
    assert p.loc[probes.index].equals(probes)
    f = p.index.intersection(raw.index)
    assert len(f) == len(p)
    rng = np.random.default_rng(20261213)
    detect = raw.xs("detected", axis=1, level=1).mean(axis=1)
    intensity = np.log2(raw.xs("gProcessedSignal", axis=1, level=1).clip(lower=1))
    normalized = quantile(intensity)
    foreground = quantile(
        np.log2(raw.xs("gMedianSignal", axis=1, level=1).clip(lower=1))
    )
    signs = panel_defs()["broad"]
    used = set(pd.read_csv(DRUG / "mapping.csv").gene)
    y = samples.label.eq("R").to_numpy()
    N = 5000

    def credit(arr):
        diff = np.round(arr[:, y, None] - arr[:, None, ~y], 12)
        return ((diff > 0) + 0.5 * (diff == 0)).sum(axis=(1, 2))

    def bins(v):
        return (v.rank(pct=True) * 5).astype(int).clip(upper=4)

    rows = []
    pruning = []
    rand = np.random.default_rng(6171)
    baselines = {}
    for level in [0, 0.8, 1.0]:
        z = f[detect.loc[f].ge(level)]
        gene = p.loc[z]
        assert gene.index.is_unique
        median = normalized.loc[z].groupby(gene).median()
        rank = median.rank(axis=1, pct=True)
        mean = intensity.loc[z].groupby(gene).median().median(axis=1)
        det = detect.loc[z].groupby(gene).mean()
        group = (
            100 * bins(mean)
            + 10 * bins(median.std(axis=1))
            + np.digitize(det, [0.5, 0.8, 1.0])
        )
        target = signs[signs.index.isin(group.index)]
        assert group.index.equals(rank.index) and rank.columns.equals(samples.index)
        pool = group[~group.index.isin(used)]
        ix_pos = []
        ix_neg = []
        min_pool = len(pool)
        for key, members in target.groupby(group.loc[target.index]):
            ix = rank.index.get_indexer(pool.index[pool == key])
            assert len(ix) >= len(members)
            min_pool = min(min_pool, len(ix))
            n = int((members > 0).sum())
            draw = np.stack(
                [rng.choice(ix, len(members), replace=False) for j in range(N)]
            )
            ix_pos.append(draw[:, :n])
            ix_neg.append(draw[:, n:])
        ip = np.concatenate(ix_pos, axis=1)
        im = np.concatenate(ix_neg, axis=1)
        pooled = np.sort(np.hstack([ip, im]), axis=1)
        assert (np.diff(pooled, axis=1) > 0).all()
        if level:
            draw_sets = []
            for value in (1, -1):
                n = int((target == value).sum())
                ids = np.where(signs.values == value)[0]
                draw_sets.append(
                    np.stack([rand.choice(ids, n, replace=False) for _ in range(N)])
                )
        for method, matrix in [
            ("processed_quantile", normalized),
            ("deposited", deposited),
            ("foreground_quantile", foreground),
        ]:
            rank = matrix.loc[z].groupby(gene).median().rank(axis=1, pct=True)
            assert group.index.equals(rank.index)
            A = rank.to_numpy()[ip].mean(axis=1)
            B = rank.to_numpy()[im].mean(axis=1)
            a = rank.loc[target.index[target > 0]].mean(axis=0).to_numpy()
            b = rank.loc[target.index[target < 0]].mean(axis=0).to_numpy()
            if not level:
                baselines[method] = rank.loc[signs.index]
            else:
                full = baselines[method]
                u = full.loc[target.index[target > 0]].mean(axis=0).to_numpy()
                v = full.loc[target.index[target < 0]].mean(axis=0).to_numpy()
                kept = credit((u - v)[None, :])[0]
                chosen = credit((a - b)[None, :])[0]
                fpos, fneg = [full.to_numpy()[ix].mean(axis=1) for ix in draw_sets]
                sampled = credit(fpos - fneg)
                pruning.append(
                    {
                        "method": method,
                        "min_detection": level,
                        "positive": (target > 0).sum(),
                        "negative": (target < 0).sum(),
                        "filtered_credit": chosen,
                        "kept_genes_all_probes": kept,
                        "random_median": np.median(sampled),
                        "random_p05": np.quantile(sampled, 0.05),
                        "random_p95": np.quantile(sampled, 0.95),
                        "at_most_kept": (sampled <= kept).sum(),
                        "draws": N,
                    }
                )
            if method == "deposited" and level == 0:
                np.testing.assert_allclose(a - b, samples.broad, atol=1e-9)
            for name, real, draw in [
                ("positive", a, A),
                ("negative", b, B),
                ("difference", a - b, A - B),
            ]:
                observed = credit(real[None, :])[0]
                ref = credit(draw)
                rows.append(
                    {
                        "method": method,
                        "min_detection": level,
                        "arm": name,
                        "positive": (target > 0).sum(),
                        "negative": (target < 0).sum(),
                        "background": len(pool),
                        "smallest_pool": min_pool,
                        "credit": observed,
                        "pairs": 130,
                        "null_median": np.median(ref),
                        "null_p05": np.quantile(ref, 0.05),
                        "null_p95": np.quantile(ref, 0.95),
                        "at_least_observed": (ref >= observed).sum(),
                        "draws": N,
                    }
                )
    save("matched.csv", pd.DataFrame(rows))
    save("pruning.csv", pd.DataFrame(pruning))
