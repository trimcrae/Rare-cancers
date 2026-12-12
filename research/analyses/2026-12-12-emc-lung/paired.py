"""External site check, GSE110590. Breast metastases only."""

import gzip
import re

import pandas as pd

info = []
for s in gzip.open("aura.gz", "rt").read().split("^SAMPLE = ")[1:]:

    def get(field):
        m = re.search(re.escape(field) + r"([^\n]+)", s)
        return m[1].strip() if m else None

    info.append((get("!Sample_title = "), get("patient id: "), get("tumor location: ")))
m = pd.DataFrame(info, columns=["name", "participant", "site"]).set_index("name")
d = pd.read_csv("auraexpr.gz", sep="\t", index_col=0)
assert (
    m.index.is_unique
    and set(m.index) - set(d.columns) == {"A8-OVA-MET-RNA"}
    and set(d.columns) - set(m.index) == {"A8-OVA-MET-RNA-RNA"}
)
m = m.loc[m.index.intersection(d.columns)]
d.index = d.index.str.split("|").str[0]
d = d[~d.index.duplicated(keep=False)]
m = m[m.site.notna() & (m.site != "PRIMARY")]
r = d[m.index].T.rank(pct=True, axis=0)
out = []
for pre in ["", "angiogenesis_", "prpd_", "figure_"]:
    a = pd.read_csv(pre + "mapping.csv").set_index("symbol")
    mapped = a[a.in_MET500].index.intersection(r.columns)
    surf = ["SFTPA1", "SFTPA2", "SFTPB", "SFTPC"]
    panels = {
        "all mapped": mapped,
        "excluding all lung peaks": mapped.difference(a[a.peak_tissue == "Lung"].index),
    }
    if not pre:
        panels["available surfactants"] = pd.Index(surf).intersection(mapped)
    for name, gs in panels.items():
        s = a.loc[gs]
        pos = s[s.fold_sign > 0].index
        neg = s[s.fold_sign < 0].index
        score = r[pos].mean(axis=1) - (r[neg].mean(axis=1) if len(neg) > 0 else 0)
        means = (
            m.assign(score=score)
            .groupby(["participant", "site"])
            .score.median()
            .unstack()
        )
        changes = means.LUNG - means.drop(columns="LUNG").median(axis=1)
        for k, v in changes.dropna().items():
            out.append([pre or "top200", name, len(pos), len(neg), k, v, v > 0])
result = pd.DataFrame(
    out,
    columns=[
        "table",
        "panel",
        "positive",
        "negative",
        "participant",
        "within_person_difference",
        "higher_in_lung",
    ],
)
print(result.groupby(["table", "panel"]).higher_in_lung.agg(["sum", "count"]))
print(
    result[result.panel == "all mapped"].pivot(
        index="participant", columns="table", values="within_person_difference"
    )
)
result.to_csv("paired.csv", index=False)
