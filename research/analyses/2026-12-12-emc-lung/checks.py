# Exploratory, following inspection of the full panel and 4 sentinel genes.
import pandas as pd

from pilot import checks, emc, genes, higher, lung, m, mat, measured, meta, prefix

# Disease labels from MET500 clinical supplement, abbreviation as published
labels = pd.read_csv("inputs/diagnoses.csv").set_index("public_code")["hist"].to_dict()
wt = m[~m.sample_source.isin(emc)].copy()
wt["hist"] = wt.sample_source.map(labels)
mat2 = mat.loc[wt.index]


def diff(rank, grouplist):
    pos = sorted(k for k in grouplist if genes[k] > 0)
    neg = sorted(k for k in grouplist if genes[k] < 0)
    return rank[pos].mean(axis=1) - (rank[neg].mean(axis=1) if neg else 0)


def compare(score, w):
    l = score[w.biopsy_tissue == "lung"]
    s = score[w.biopsy_tissue == "soft_tissue"]
    return len(l), len(s), higher(l, s) if len(l) * len(s) > 0 else None


extras = []
for name, group in list(checks.items()) + [
    (
        "lung peaks with positive sign",
        sorted(k for k in lung & measured if genes[k] > 0),
    ),
    ("positive only", [k for k in measured if genes[k] > 0]),
]:
    r = mat2.rank(axis=0, pct=True)
    score = diff(r, group)
    for hist, a in wt.groupby("hist"):
        extras.append([name, hist, *compare(score.loc[a.index], a)])
    for cond, j in [
        (
            "no unusual labels",
            ~wt.sample_source.isin(
                ["MO_1251", "MO_1329", "MO_1344", "TP_2043", "MO_1525"]
            ),
        ),
        ("tc >= 0.50", wt.tc >= 0.50),
        ("tc < 0.50", wt.tc < 0.50),
    ]:
        a = wt[j]
        extras.append([name, cond, *compare(score.loc[a.index], a)])
    c = meta[
        meta.index.str.contains("-capt-") & ~meta.cohort.isin(["LUNG", "SARC", "MISC"])
    ].copy()
    rc = mat.loc[c.index].rank(axis=0, pct=True)
    assert c.sample_source.is_unique
    sc = diff(rc, group)
    extras.append([name, "Non-SARC, non-LUNG, non-MISC cohorts", *compare(sc, c)])
    for h, a in c.groupby("cohort"):
        if {"lung", "soft_tissue"} <= set(a.biopsy_tissue):
            extras.append([name, "Other " + h, *compare(sc.loc[a.index], a)])
tab = pd.DataFrame(
    extras, columns=["panel", "set", "n_lung", "n_soft", "pair_fraction_lung_higher"]
)
print(
    tab.pivot(index="set", columns="panel", values="pair_fraction_lung_higher")
    .round(3)
    .to_string()
)
print(tab[tab.panel == "all mapped"].to_string(index=False))
tab.to_csv(prefix + "sensitivity.csv", index=False)
