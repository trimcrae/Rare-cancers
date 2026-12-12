"""Score fixed signed gene lists in HPA v26 normal-tissue single-cell clusters."""
import argparse
import hashlib
import shutil
import tempfile
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
HPA = "https://www.proteinatlas.org/download/tsv/rna_single_cell_"
SHA = {"clusters": "914e2827c370d3127157a96df25f5ece44ffe7d060ae92b131b1aa33cd9adece",
       "cluster": "b6a7dc71fb39d10011a6a87092802edc66b541f1e5812f6aa61a1f8ed5e18ac6"}
LISTS = {"broad": "signs.csv", "vascular": "angiogenesis_signs.csv", "PR_PD": "prpd_signs.csv",
         "figure": "figure_signs.csv"}
SURF = {"SFTPA1", "SFTPA2", "SFTPB", "SFTPC"}
END = "vascular endothelial cells"


def fetch(directory, name):
    path = directory / (name + ".zip")
    if not path.exists():
        with urllib.request.urlopen(HPA + name + ".tsv.zip", timeout=120) as src, path.open("wb") as dst:
            shutil.copyfileobj(src, dst)
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != SHA[name]:
            raise ValueError(f"Unexpected {path}. Use HPA v26.0 tables with the recorded hashes.")
    return path


def load(cache):
    m = pd.read_csv(fetch(cache, "clusters"), sep="\t")
    m = m.set_index(["Tissue", "Cluster"], verify_integrity=True)
    keys = {tuple(v.encode() for v in k): i for i, k in enumerate(m.index)}
    labels = [s.encode() for s in m["Cell type"]]
    data = {}
    with zipfile.ZipFile(fetch(cache, "cluster")) as z, z.open("rna_single_cell_cluster.tsv") as f:
        header = next(f).rstrip().split(b"\t")
        assert header == [b"Gene", b"Gene name", b"Tissue", b"Cluster", b"Cell type", b"Read count", b"nCPM"]
        for line in f:
            ens, gene, tissue, tail = line.split(b"\t", 3)
            cluster, label, _, val = tail.split(b"\t")
            j = keys[tissue, cluster]
            assert labels[j] == label
            key = (gene, ens)
            if key not in data:
                data[key] = np.full(len(m), np.nan, dtype=np.float32)
            assert np.isnan(data[key][j])
            data[key][j] = float(val)
    rows = pd.Index([k[0].decode() for k in data], name="symbol")
    x = pd.DataFrame(np.stack(list(data.values())), columns=m.index, index=rows)
    x = x.loc[~rows.duplicated(False) & (rows != "")].sort_index()
    assert x["lung"].notna().all().all()
    # Retain genes in all included comparisons where every cluster is measured.
    # A missing tissue-wide measurement is never interpreted as zero expression.
    return m, x


def lung_group(row):
    t = row["Cell type"]
    if t == END:
        return "blood vessel lining"
    if "alveolar cells" in t:
        return "alveolar epithelium"
    if row["Cell type class"] == "blood and immune cells":
        return "immune"
    if "respiratory" in t or "submucosal" in t:
        return "airway epithelium"
    if t in ("pericytes", "vascular smooth muscle cells"):
        return "vessel wall support"
    if t == "lymphatic endothelial cells":
        return "lymphatic lining"
    assert t in ("fibroblasts", "mesothelial cells", "schwann cells"), t
    return t


def means(ranks, signs):
    pos = ranks.loc[signs[signs > 0].index].mean()
    neg = ranks.loc[signs[signs < 0].index].mean() if (signs < 0).any() else 0.0
    return pd.DataFrame({"positive": pos, "negative": neg, "score": pos - neg})


def random_controls(x, signs, excluded, groups, repeats=2000):
    """Matched reference for the mean score of one group minus all remaining clusters."""
    rng = np.random.default_rng(20261212)
    detection = (x > 0).sum(axis=1)
    logmean = np.log1p(x).mean(axis=1)
    background = x.index.difference(excluded)
    # Match the exact number of nonzero clusters, then sample near the target log mean.
    nearest = []
    for gene in signs.index:
        pool = background[detection[background] == detection[gene]]
        candidates = (logmean[pool] - logmean[gene]).abs().sort_values(kind="stable").head(100)
        nearest.append(x.index.get_indexer(candidates.index))
    assert min(map(len, nearest)) >= 50
    assert all((detection[signs.index] == detection[gene]).sum() <= len(pool)
               for gene, pool in zip(signs.index, nearest))
    # Distinct genes per random panel, randomize matching order to avoid order bias.
    chosen = np.empty((repeats, len(signs)), dtype=int)
    for i in range(repeats):
        seen = set()
        for j in rng.permutation(len(signs)):
            pool = nearest[j]
            g = pool[rng.integers(len(pool))]
            while g in seen:
                g = pool[rng.integers(len(pool))]
            chosen[i, j] = g
            seen.add(g)
    ranks = x.rank(axis=1, pct=True)
    pos = signs.values > 0
    for name in sorted(groups.unique()):
        inside = groups == name
        dif = ranks.loc[:, inside].mean(axis=1) - ranks.loc[:, ~inside].mean(axis=1)
        obs = dif[signs.index[pos]].mean() - (dif[signs.index[~pos]].mean() if not pos.all() else 0)
        ref = dif.values[chosen]
        null = ref[:, pos].mean(axis=1) - (ref[:, ~pos].mean(axis=1) if not pos.all() else 0)
        yield [name, obs, *np.percentile(null, [2.5, 50, 97.5]), int((null >= obs).sum()), repeats]


def analyze(inputs, cache):
    panels = {}
    for name, file in LISTS.items():
        s = pd.read_csv(inputs / file).set_index("gene", verify_integrity=True).direction
        assert set(s) == ({1} if name == "figure" else {-1, 1})
        assert len(s) == {"vascular": 52, "figure": 10}.get(name, 200)
        if name == "figure":
            s = s.loc["FLT1 KDR FLT4 VEGFA VEGFC NOTCH1 NOTCH3 NOTCH4 DLL1 DLL4".split()]
        panels[name] = s
    symbols = set().union(*[s.index for s in panels.values()])
    meta, x = load(cache)
    lm = meta.loc["lung"].copy()
    group = lm.apply(lung_group, axis=1)
    included = lm["Included in aggregation"] == "yes"
    masks = {"main": included,
             "large": included & (lm["Cell count"] >= 500),
             "all": pd.Series(True, index=lm.index)}
    print(len(meta), len(x), len(lm), lm["Cell count"].sum(), included.sum())
    lung, other, controls, coverage = [], [], [], []
    examples = []
    for gene in sorted(SURF | set(panels["figure"].index)):
        v = x["lung"].loc[gene, included]
        for cluster in v.index[v == v.max()]:
            examples.append([gene, cluster, group[cluster], lm.at[cluster, "Cell type detail"]])
    background = x.loc[x.index.difference(sorted(symbols))]
    gaps = {}
    for tissue, m in meta.groupby(level=0):
        m = m[m["Included in aggregation"] == "yes"]
        sel = m["Cell type"] == END
        if tissue == "lung" or not (sel.any() and (~sel).any()):
            continue
        r = background.loc[:, m.index].dropna().rank(axis=1, pct=True)
        gaps[tissue] = r.loc[:, sel].mean(axis=1) - r.loc[:, ~sel].mean(axis=1)
    control = pd.DataFrame(gaps).dropna().mean(axis=1).sort_values(ascending=False, kind="stable").head(20)
    print("Control genes", control.index.tolist())
    panels["reference"] = pd.Series(1, index=control.index)

    for name, source in panels.items():
        signs = source[source.index.isin(x.index)]
        zeros = (x["lung"].loc[signs.index, included].max(axis=1) == 0)
        print(name, "omitted", list(source.index.difference(signs.index)), "all zero", zeros.sum())
        coverage.append([name, len(source), len(signs), (signs > 0).sum(), (signs < 0).sum(),
                         zeros.sum(), " ".join(source.index.difference(signs.index))])
        for variant, mask in masks.items():
            y = x["lung"].loc[:, mask]
            ranks = y.loc[signs.index].rank(axis=1, pct=True)
            versions = {variant: signs}
            if variant == "main":
                versions["detected"] = signs[~zeros]
                if set(signs.index) & SURF:
                    versions["no_surfactants"] = signs.drop(index=list(SURF), errors="ignore")
                if name == "vascular":
                    versions["without_figure"] = signs.drop(index=panels["figure"].index, errors="ignore")
                for row in random_controls(y, signs, sorted(symbols | set(control.index)), group[mask]):
                    controls.append([name, *row])
            for v, sig in versions.items():
                scores = means(ranks, sig)
                for label, sub in scores.groupby(group[mask]):
                    lung.append([name, v, len(sig), label, len(sub), sub.positive.mean(),
                                 sub.negative.mean(), sub.score.mean(), sub.score.median(),
                                 sub.score.min(), sub.score.max()])
        for tissue, m in meta.groupby(level=0):
            m = m[m["Included in aggregation"] == "yes"]
            sel = m["Cell type"] == END
            if not (sel.any() and (~sel).any()):
                continue
            y = x.loc[signs.index, m.index].dropna()
            ranks = y.rank(axis=1, pct=True)
            scores = means(ranks, signs.loc[y.index]).score
            missing = " ".join(signs.index.difference(y.index))
            other.append([name, tissue, len(y), missing, int(sel.sum()), int((~sel).sum()), scores[sel].mean(),
                          scores[~sel].mean(), scores[sel].mean() - scores[~sel].mean(),
                          scores[sel].min() > scores[~sel].max(), scores[sel].max() > scores[~sel].max()])
    return {
        "reference": control.rename("mean_rank_gap_outside_lung").reset_index(),
        "peaks": pd.DataFrame(examples, columns=["gene", "cluster", "compartment", "detail"]),
        "coverage": pd.DataFrame(coverage, columns="panel listed mapped positive negative zero_lung omitted".split()),
        "lung": pd.DataFrame(lung, columns="panel check genes compartment clusters positive_mean negative_mean score_mean median min max".split()),
        "controls": pd.DataFrame(controls, columns="panel compartment mean_gap q025 q50 q975 random_ge_observed draws".split()),
        "tissues": pd.DataFrame(other, columns="panel tissue genes missing vascular_clusters other_clusters vascular_mean other_mean mean_gap all_above_others highest".split())
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs", type=Path, default=HERE.parent / "inputs")
    parser.add_argument("--cache", type=Path, help="Optional existing directory with cluster.zip and clusters.zip")
    parser.add_argument("--write", type=Path, help="Write results here instead of verifying shipped CSVs")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as temporary:
        results = analyze(args.inputs, args.cache or Path(temporary))
    for title, table in results.items():
        file = (args.write or HERE) / (title + ".csv")
        data = table.to_csv(index=False, float_format="%.6f", lineterminator="\n")
        if args.write:
            file.write_text(data, encoding="utf-8")
        elif data != file.read_text(encoding="utf-8"):
            raise ValueError(f"Replay differs from {file}")
        print(file.name, len(table), "written" if args.write else "verified")
