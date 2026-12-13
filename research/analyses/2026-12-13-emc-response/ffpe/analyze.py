"""Check paired preservation contrasts. Run with --cache PATH for a persistent cache."""

import argparse
import csv
import gzip
import hashlib
import io
import tempfile
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binomtest, spearmanr

if not __debug__:
    raise RuntimeError("Run without -O to enable integrity checks.")

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--cache", type=Path)
parser.add_argument("--base", type=Path, default=here / "../../2026-12-12-emc-lung")
parser.add_argument("--write", action="store_true")
args = parser.parse_args()
tmp = tempfile.TemporaryDirectory()
cache = args.cache or Path(tmp.name)
cache.mkdir(exist_ok=True, parents=True)
for name, url, sha in csv.reader(
    (here / "sources.tsv").read_text().splitlines(), delimiter="\t"
):
    f = cache / name
    if not f.exists():
        with urllib.request.urlopen(url, timeout=180) as src:
            payload = src.read()
        if hashlib.sha256(payload).hexdigest() != sha:
            raise ValueError("Source incomplete or changed " + name)
        f.write_bytes(payload)
    if hashlib.sha256(f.read_bytes()).hexdigest() != sha:
        raise ValueError("Cache incomplete or changed " + name)


def save(rows, file):
    text = pd.DataFrame(rows).to_csv(
        index=False, lineterminator="\n", float_format="%.10g"
    )
    if args.write:
        (here / file).write_text(text)
    elif (here / file).read_text() != text:
        raise ValueError("Replay differs in " + file)


def panel(prefix):
    return (
        pd.read_csv(args.base / "inputs" / (prefix + "signs.csv"))
        .set_index("gene")
        .direction
    )


broad = panel("")
ann = pd.read_csv(args.base / "results/mapping.csv").set_index("symbol")
assert ann.fold_sign.to_dict() == broad.to_dict()
panels = {
    "broad": broad,
    "no_lung": broad[ann.peak_tissue.ne("Lung")],
    "Figure2C": panel("figure_"),
    "vascular": panel("angiogenesis_"),
}
assert [len(g) for g in panels.values()] == [200, 159, 10, 52]
targets = set().union(*(g.index for g in panels.values()))
results = []
pairs = []
strat = []
post = []
checks = []
genes = []
matched = []
samples = []
rng = np.random.default_rng(13931)


def series(code, array=False):
    with gzip.open(cache / (code + ".gz"), "rt") as source:
        raw = source.read()
    head, body = raw.split("!series_matrix_table_begin\n")
    fields = {}
    for row in csv.reader(io.StringIO(head), delimiter="\t"):
        if not row or len(row) < 2:
            continue
        if row[0] in ["!Sample_title", "!Sample_geo_accession"]:
            fields[row[0][8:]] = row[1:]
        if row[0] == "!Sample_characteristics_ch1" and ": " in row[1]:
            fields[row[1].split(": ")[0]] = [s.split(": ", 1)[-1] for s in row[1:]]
    d = pd.DataFrame(fields).set_index("title")
    assert d.index.is_unique and d.geo_accession.is_unique
    if not array:
        return d
    mat = pd.read_csv(
        io.StringIO(body.split("!series_matrix_table_end")[0]), sep="\t", index_col=0
    )
    assert list(mat.columns) == list(d.geo_accession) and mat.index.is_unique
    mat.columns = d.index
    return d, mat


def permutation_checks(x, rank):
    # Bin the full set, then sample without replacement from non-panel genes.
    pool = pd.DataFrame({"mu": x.mean(axis=1), "sd": x.std(axis=1)})
    codes = sum(
        mult * pd.qcut(pool[k].rank(method="first"), 10, labels=False)
        for k, mult in [("mu", 10), ("sd", 1)]
    )
    n = x.shape[1] // 2
    avg = rank.iloc[:, n:].mean(axis=1) - rank.iloc[:, :n].mean(axis=1)
    for label, p in panels.items():
        p = p[p.index.isin(x.index)]
        sim = np.zeros(5000)
        obs = 0
        for code in sorted(codes.loc[p.index].unique()):
            ids = p.index[codes.loc[p.index] == code]
            coeff = np.array(
                [
                    (1 / (p > 0).sum() if s > 0 else -1 / (p < 0).sum())
                    for s in p.loc[ids]
                ]
            )
            pool_ids = codes.index[(codes == code) & ~codes.index.isin(targets)]
            obs += avg.loc[ids].to_numpy() @ coeff
            background = avg.loc[pool_ids].to_numpy()
            assert len(background) >= len(ids)
            draws = np.argsort(rng.random((5000, len(background))), axis=1)[
                :, : len(ids)
            ]
            sim += (background[draws] * coeff).sum(axis=1)
        matched.append(
            {
                "panel": label,
                "mean_shift": obs,
                "N": len(sim),
                "at_least": int((sim >= obs - 1e-12).sum()),
                "at_most": int((sim <= obs + 1e-12).sum()),
                "p025": np.quantile(sim, 0.025),
                "p975": np.quantile(sim, 0.975),
            }
        )


def analyze(cohort, left, right, quality=None):
    assert (
        left.shape[1] == right.shape[1]
        and left.columns.is_unique
        and right.columns.is_unique
    )
    n = left.shape[1]
    x = pd.concat([left, right], axis=1, ignore_index=True).dropna()
    assert x.index.is_unique and np.isfinite(x.to_numpy()).all()
    main = quality is not None
    floor = x.min().min()
    if main:
        assert left.min().min() == right.min().min() == floor
        above = x.gt(floor).sum()
        dh = above.to_numpy()[n:] - above.to_numpy()[:n]
        for j in range(n):
            samples.append(
                {
                    "frozen_id": left.columns[j],
                    "FFPE_id": right.columns[j],
                    "quality": quality[j],
                    "frozen_above_floor": above.iloc[j],
                    "FFPE_above_floor": above.iloc[n + j],
                    "rows": len(x),
                }
            )
    for subset in ["all", "above_floor_80pct"] if main else ["all"]:
        use = x if subset == "all" else x[x.gt(floor).mean(axis=1) >= 0.8]
        ranks = use.rank(axis=1, pct=True, method="average")
        if main and subset == "all":
            permutation_checks(use, ranks)
        for label, p in panels.items():
            sign = p[p.index.isin(use.index)]
            pos = sign.index[sign > 0]
            neg = sign.index[sign < 0]
            row = {
                "cohort": cohort,
                "subset": subset,
                "panel": label,
                "pairs": n,
                "mapped": len(sign),
                "requested": len(p),
                "positive": len(pos),
                "negative": len(neg),
            }
            if len(pos) == 0 or (p.min() < 0 and len(neg) == 0):
                results.append(row)
                continue

            def score(g, pos=pos, neg=neg):
                return (
                    g.loc[pos].mean() - (g.loc[neg].mean() if len(neg) else 0)
                ).to_numpy()

            s = score(ranks)
            change = (s[n:] - s[:n]).round(12)
            wins = int((change > 0).sum())
            losses = int((change < 0).sum())
            all_d = (s[n:, None] - s[None, :n]).round(12)
            loo = []
            for j in range(n):
                v = use.loc[sign.index].drop(columns=[j, j + n]).rank(axis=1, pct=True)
                z = score(v)
                a = (z[n - 1 :] - z[: n - 1]).round(12)
                loo.append(((a > 0).sum() + 0.5 * (a == 0).sum()) / len(a))
            medians = (
                use.loc[sign.index].to_numpy()[:, n:]
                - use.loc[sign.index].to_numpy()[:, :n]
            )
            aligned = np.median(medians, axis=1) * sign.to_numpy()
            pos_score = ranks.loc[pos].mean().to_numpy()
            neg_score = ranks.loc[neg].mean().to_numpy()
            row.update(
                wins=wins,
                ties=n - wins - losses,
                losses=losses,
                median_change=np.median(change),
                positive_shift=np.median(pos_score[n:] - pos_score[:n]),
                negative_shift=np.median(neg_score[n:] - neg_score[:n])
                if len(neg)
                else None,
                sign_test=binomtest(wins, wins + losses).pvalue if wins + losses else 1,
                omit_one_min=min(loo),
                omit_one_max=max(loo),
                all_pair_fraction=(all_d > 0).mean() + 0.5 * (all_d == 0).mean(),
                concordant=int((aligned > 0).sum()),
                flat=int((aligned == 0).sum()),
                opposite=int((aligned < 0).sum()),
            )
            if main:
                row.update(
                    code_rho=spearmanr(change, quality).statistic,
                    above_floor_rho=spearmanr(change, dh).statistic,
                )
                for q in sorted(set(quality)):
                    dif = change[quality == q]
                    strat.append(
                        {
                            "subset": subset,
                            "panel": label,
                            "quality": q,
                            "n": len(dif),
                            "wins": int((dif > 0).sum()),
                            "ties": int((dif == 0).sum()),
                            "median_shift": np.median(dif),
                            "median_count_change": np.median(dh[quality == q]),
                        }
                    )
            results.append(row)
            if subset == "all":
                for j in range(n):
                    pairs.append(
                        {
                            "cohort": cohort,
                            "panel": label,
                            "frozen": left.columns[j],
                            "FFPE": right.columns[j],
                            "shift": change[j],
                        }
                    )
                for name in p.index:
                    genes.append(
                        {
                            "cohort": cohort,
                            "panel": label,
                            "gene": name,
                            "sign": p[name],
                            "present": int(name in sign.index),
                            "aligned_median_direction": np.sign(
                                aligned[sign.index.get_loc(name)]
                            )
                            if name in sign.index
                            else None,
                        }
                    )


def followup(cohort, left, right, symbols=None):
    n = left.shape[1]
    x = pd.concat([left, right], axis=1, ignore_index=True).dropna()
    assert x.index.is_unique
    within = x.rank(pct=True)
    # A cross-specimen measurement check, not a way to infer or change identity.
    cor = within.corr().values[:n, n:]
    top = (cor >= np.diag(cor) - 1e-12).sum(axis=0)
    checks.append(
        {
            "cohort": cohort,
            "rows": len(x),
            "pairs": n,
            "best_match": (top == 1).sum(),
            "median_match_rank": np.median(top),
            "median_matched_rho": np.median(np.diag(cor)),
            "median_other_rho": np.median(cor[~np.eye(n, dtype=bool)]),
            "paired_global_median_shift": np.median(
                x.median().values[n:] - x.median().values[:n]
            ),
        }
    )
    datasets = {
        "within_profile_ranks": within if symbols is None else combine(within, symbols)
    }
    if cohort == "sarcoma":
        y = pd.read_csv(args.base / "drug/mapping.csv")
        datasets["Yamada_scored"] = x.loc[x.index.isin(y.gene[y.scored])]
        datasets["not_above_floor_80pct"] = x[x.gt(x.min().min()).mean(axis=1) < 0.8]
    for method, mat in datasets.items():
        rank = mat.rank(axis=1, pct=True)
        for label, p in panels.items():
            sign = p[p.index.isin(mat.index)]
            if (
                len(sign) < 2
                or len(sign[sign > 0]) == 0
                or (p.min() < 0 and len(sign[sign < 0]) == 0)
            ):
                continue
            pos = rank.loc[sign.index[sign > 0]].mean(axis=0).values
            neg = (
                rank.loc[sign.index[sign < 0]].mean(axis=0).values
                if sign.min() < 0
                else 0
            )
            delta = ((pos - neg)[n:] - (pos - neg)[:n]).round(12)
            post.append(
                {
                    "cohort": cohort,
                    "method": method,
                    "panel": label,
                    "mapped": len(sign),
                    "pairs": n,
                    "wins": (delta > 0).sum(),
                    "ties": (delta == 0).sum(),
                    "median_shift": np.median(delta),
                }
            )


frozen = series("71119")
fixed = series("71120")
ids = fixed["paired material support"].to_list()
assert (
    len(ids) == len(set(ids)) == 41
    and set(frozen["material support"]) == {"Frozen tumor"}
    and set(fixed["material support"]) == {"FFPE block"}
)
assert list(frozen.loc[ids, "paired material support"]) == list(fixed.index)
left, right = [
    pd.read_csv(cache / (s + ".tsv.gz"), sep="\t", index_col=0)
    for s in ["71119", "71120"]
]
assert set(left.columns) == set(frozen.index) and set(right.columns) == set(ids)
right = right.loc[:, ids].copy()
right.columns = fixed.index
followup("sarcoma", left.loc[:, ids], right)
analyze("sarcoma", left.loc[:, ids], right, fixed["ffpe quality"].to_numpy(dtype=int))


def symbols(name, col):
    if name.endswith(".gz"):
        with gzip.open(cache / name, "rt") as source:
            text = source.read()
    else:
        text = (cache / name).read_text()
    rows = text.split("!platform_table_begin\n")[1].split("!platform_table_end")[0]
    d = pd.read_csv(
        io.StringIO(rows),
        sep="\t",
        usecols=["ID", col],
        dtype=str,
        keep_default_na=False,
    ).set_index("ID")[col]
    assert d.index.is_unique
    return d[d.isin(targets)]


def combine(x, ids):
    return x.loc[x.index.intersection(ids.index)].groupby(ids).median()


ca, aa = series("86557", True)
cb, bb = series("86559", True)
suffix = [s.removeprefix("FF ") for s in aa.columns]
other = ["FFPE " + s for s in suffix]
assert len(suffix) == 54 and set(other) == set(bb.columns)
ids = symbols("gpl15.txt", "GeneSymbol")
common = aa.dropna().index.intersection(bb.dropna().index)
followup("colorectal", aa.loc[common], bb.loc[common, other], ids)
analyze("colorectal", combine(aa.loc[common], ids), combine(bb.loc[common, other], ids))
ids = symbols("annot.gz", "Gene symbol")
for s, p, n in [("234686", "J04", 31), ("236723", "J05", 14)]:
    meta, aa = series(s, True)
    a = [c for c in aa.columns if c.startswith(p + "_FF_")]
    b = [c.replace("_FF_", "_FFPE_") for c in a]
    assert len(a) == n and set(a + b) == set(aa.columns)
    assert all("FFPE" in x for x in meta.loc[b, "tissue"]) and all(
        "FF " in x for x in meta.loc[a, "tissue"]
    )
    if "pair" in meta:
        assert list(meta.loc[a, "pair"]) == list(meta.loc[b, "pair"])
    vals = combine(aa.dropna(), ids)
    followup("breast_" + p, aa[a], aa[b], ids)
    analyze("breast_" + p, vals[a], vals[b])
for data, file in [
    (checks, "checks.csv"),
    (post, "sensitivity.csv"),
    (results, "summary.csv"),
    (pairs, "changes.csv"),
    (strat, "strata.csv"),
    (genes, "directions.csv"),
    (matched, "matched.csv"),
    (samples, "coverage.csv"),
]:
    save(data, file)
print("Verified paired preservation outputs")
