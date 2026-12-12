"""Exploratory public table comparison. Python 3 with pandas and numpy. Input links in sources.tsv."""

import gzip
import sys

import numpy as np
import pandas as pd

angiogenesis = "--vascular" in sys.argv
prpd = "--prpd" in sys.argv
figure = "--figure" in sys.argv
assert sum([figure, prpd, angiogenesis]) <= 1
prefix = "angiogenesis_" if angiogenesis else ("prpd_" if prpd else "")
if figure:
    prefix = "figure_"
inp = pd.read_csv("inputs/" + prefix + "signs.csv")
genes = dict(zip(inp.gene, inp.direction))
fdr = set(inp.loc[inp.listed_fdr_le_05 == 1, "gene"])
assert len(genes) == (10 if figure else (52 if angiogenesis else 200))
surf = set(["SFTPA1", "SFTPA2", "SFTPB", "SFTPC"])
g = pd.read_csv("gtex.gz", sep="\t", skiprows=2)
g = g.loc[~g.Description.duplicated(False)].set_index("Description")
g.index.name = "symbol"
g["ens"] = g.Name.str.split(".").str[0]
t = g.drop(columns=["ens", "Name"])
a = t.loc[t.index.isin(genes)].copy()
maxima = a.idxmax(axis=1).where(a.eq(a.max(axis=1), axis=0).sum(axis=1) == 1, "tie")
fold = pd.Series(genes).rename("signed_fold")
ann = fold.to_frame().join(maxima.rename("peak_tissue")).join(g.ens)
ann.index.name = "symbol"
print(
    "GTEx mapped", ann.ens.notna().sum(), "missing", ann[ann.ens.isna()].index.tolist()
)
print(
    pd.crosstab(ann.peak_tissue, ann.signed_fold > 0)
    .sort_values(True, ascending=False)
    .head(10)
)
for rm in [set(), surf]:
    sub = ann[~ann.index.isin(rm)].dropna()
    print(len(sub), pd.crosstab(sub.peak_tissue == "Lung", sub.signed_fold > 0))
print("Lung", ann[ann.peak_tissue == "Lung"].index.tolist())
meta = pd.read_csv("meta.txt", sep="\t").set_index("Sample_id")
keep = ["MO_1088", "MO_1180", "MO_1222", "MO_1381"]
emc = keep + ["MO_1023"]
all_ids = set(ann.ens.dropna())
for k in ["SFTPA1", "SFTPA2", "SFTPB", "SFTPC", "SLC34A2", "VEGFA", "VEGFC", "NOTCH3"]:
    all_ids.add(g.at[k, "ens"])
lookup = dict(zip(g.ens, g.index))
with gzip.open("m.txt.gz", "rt") as f:
    samples = next(f).strip().split("\t")[1:]
    data = {}
    for line in f:
        gene, rest = line.split("\t", 1)
        id = gene.split(".")[0]
        if id in all_ids:
            assert lookup[id] not in data
            data[lookup[id]] = np.fromstring(rest, sep="\t")
mat = pd.DataFrame(data, index=samples)
ann["in_MET500"] = ann.index.isin(mat.columns)
ann[["peak_tissue", "ens", "in_MET500"]].assign(
    fold_sign=np.sign(ann.signed_fold).astype(int)
).to_csv(prefix + "mapping.csv")
print(
    "Genes in both",
    ann.in_MET500.sum(),
    "missing in MET only",
    ann[ann.ens.notna() & ~ann.in_MET500].index.tolist(),
)
print("metadata", len(meta), len(samples), len(set(meta.index) & set(samples)))
meta = meta.loc[meta.index.intersection(mat.index)]
m = meta[meta.index.str.contains("-capt-") & (meta.cohort == "SARC")]
assert m.sample_source.is_unique
x = mat.loc[m.index].copy()
x.index = m.sample_source
print(
    x.loc[
        keep,
        ["SFTPA1", "SFTPA2", "SFTPB", "SFTPC", "SLC34A2", "VEGFA", "VEGFC", "NOTCH3"],
    ]
)
print("SARC capture", len(x))
assert ann.loc[ann.in_MET500, "ens"].is_unique
lung = set(ann[ann.peak_tissue == "Lung"].index)
measured = set(ann[ann.in_MET500].index)
checks = {
    "four surfactants": surf,
    "all mapped": measured,
    "excluding four surfactants": measured - surf,
    "other lung peaks": (lung - surf) & measured,
    "excluding all lung peaks": measured - lung,
}
if not angiogenesis:
    checks["listed FDR <= 0.05"] = fdr & measured
if angiogenesis or figure:
    checks = {"all mapped": measured, "excluding all lung peaks": measured - lung}
out = []


def higher(l, r):
    return np.mean(
        [(a > b + 1e-12) + 0.5 * (abs(a - b) <= 1e-12) for a in l for b in r]
    )


for typ, cur in [
    ("capture", m),
    (
        "poly(A) libraries",
        meta[meta.index.str.contains("-poly-") & (meta.cohort == "SARC")],
    ),
]:
    for grp in ["other SARC", "EMC", "EMC plus uncertain"]:
        members = (
            cur[~cur.sample_source.isin(emc)]
            if grp == "other SARC"
            else cur[cur.sample_source.isin(keep if grp == "EMC" else emc)]
        )
        assert members.sample_source.is_unique
        if not len(members) or (members.biopsy_tissue == "lung").sum() == 0:
            continue
        r = mat.loc[members.index].rank(axis=0, pct=True)
        for name, group in checks.items():
            pos = sorted(k for k in group if genes[k] > 0)
            neg = sorted(k for k in group if genes[k] < 0)
            score = r[pos].mean(axis=1) - (r[neg].mean(axis=1) if neg else 0)
            if name == "all mapped" and typ == "capture":
                pd.DataFrame(
                    {
                        "public_code": members.sample_source,
                        "site": members.biopsy_tissue,
                        "rank_difference": score,
                    }
                ).to_csv(prefix + grp.replace(" ", "_") + "_scores.csv", index=False)
            l = score[members.biopsy_tissue == "lung"]
            s = score[members.biopsy_tissue == "soft_tissue"]
            o = score[members.biopsy_tissue != "lung"]
            out.append(
                [
                    typ,
                    grp,
                    name,
                    len(pos),
                    len(neg),
                    len(l),
                    len(s),
                    len(o),
                    higher(l, s),
                    higher(l, o),
                ]
            )
res = pd.DataFrame(
    out,
    columns=[
        "library",
        "subset",
        "panel",
        "positive",
        "negative",
        "lung",
        "soft",
        "nonlung",
        "fraction_higher_vs_soft",
        "fraction_higher_vs_nonlung",
    ],
)
print(res.to_string(index=False))
res.to_csv(prefix + "summary.csv", index=False)
