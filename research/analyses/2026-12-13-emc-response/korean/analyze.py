"""Audit linked pretreatment RNA counts and outcomes. No model training."""

import argparse
import hashlib
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

import numpy as np
import pandas as pd
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
PREV = HERE.parents[1] / "2026-12-12-emc-lung"
B = 10000
SEED = 20261213


def load(folder):
    for f in json.loads((HERE / "inputs.json").read_text()):
        p = folder / f["id"]
        if not p.exists():
            with urlopen(f["request_url"], timeout=180) as data, p.open("wb") as dest:
                shutil.copyfileobj(data, dest)
        with p.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != f["sha256"]:
                raise ValueError("Input mismatch " + f["id"])
    counts = pd.read_excel(
        folder / "k5.xlsx", sheet_name="SD2", skiprows=1, index_col="ID"
    ).T
    counts.index = counts.index.str.replace("^YCC0+", "YCC", regex=True)
    assert (
        counts.shape == (28, 32738)
        and counts.index.is_unique
        and counts.columns.is_unique
    )
    assert (counts.to_numpy() >= 0).all() and (counts.to_numpy() % 1 == 0).all()
    book = pd.read_excel(folder / "k7.xlsx", sheet_name=None)

    def get(name):
        f = book[name].copy()
        f.index = f.Sample.str.replace("^YCC0+", "YCC", regex=True)
        assert counts.index.isin(f.index).all() or name.startswith("Fig4+")
        if name != "Fig1B":
            assert f.index.is_unique
        return f

    profile = get("Fig3B-C+FigS5+FigS6A")
    assert set(profile.index) == set(counts.index)
    d = profile.loc[
        counts.index, ["Histology", "Response", "Endothelial cells", "B lineage"]
    ].copy()
    size = get("Fig1A")
    assert (
        size.loc[d.index, "Histology"]
        .replace({"myxofibrosarcoma": "myxofibr"})
        .equals(d.Histology)
    )
    d["Change"] = size.Change
    repeated = get("Fig1B").groupby(level=0).Response
    assert repeated.nunique().eq(1).all()
    d["BR"] = repeated.first().str.split(".").str[-1]
    assert d.BR.isin(["CR", "PR", "SD", "PD"]).all()
    assert (d.BR.isin(["CR", "PR"]) == d.Response.eq("R")).all()
    d[["pfs", "event"]] = get("Fig2A-B+FigS2")[["PFS (days)", "PD"]]
    assert d.notna().all().all()
    ihc = get("Fig4+FigS8A+S9+S12")
    match = ihc.loc[ihc.index.intersection(d.index)]
    assert len(match) == 25 and (d.loc[match.index, "BR"] == match.BR).all()
    d[["Vessel", "CD20", "CD8"]] = ihc[["Vessel", "CD20", "CD8"]]
    old = pd.read_excel(
        folder / "10101793-crt-2022-251-Supplementary-Table-1.xlsx",
        sheet_name="S2 Table",
        skiprows=1,
    )
    old.columns = old.columns.str.strip()
    old = old[old["Sequencing  ID"].str.startswith("YCC")].set_index("Sequencing  ID")
    assert old.index.is_unique and len(old) == 17 and old.index.isin(d.index).all()
    d["origin"] = old["Sequencing sample"]
    d["earlier_BR"] = old["Best of Response"]
    assert (
        d.loc[old.index, "Response"].eq("R")
        == old["Best of Response"].isin(["CR", "PR"])
    ).all()
    g = pd.read_csv(
        folder / "gtex.gz", skiprows=2, sep="\t", usecols=["Name", "Description"]
    )
    ens = (
        g.loc[~g.Description.duplicated(False)]
        .set_index("Description")
        .Name.str.split(".")
        .str[0]
    )
    return counts, d, ens


def panels(ens, counts):
    details = []
    p = {}
    for key, prefix in [
        ("broad", ""),
        ("ten", "figure_"),
        ("vascular", "angiogenesis_"),
        ("PRPD", "prpd_"),
        ("endothelial", None),
    ]:
        if prefix is None:
            sig = pd.Series(1, index=pd.read_csv(PREV / "cell/reference.csv").symbol)
        else:
            sig = (
                pd.read_csv(PREV / "inputs" / (prefix + "signs.csv"))
                .set_index("gene")
                .direction
            )
        mapping = ens.reindex(sig.index)
        ok = mapping.isin(counts.columns)
        assert mapping[ok].is_unique
        for gene in sig.index:
            details.append([key, gene, sig[gene], mapping[gene], ok[gene]])
        p[key] = pd.Series(sig[ok].to_numpy(), index=mapping[ok])
        if key == "broad":
            peak = (
                pd.read_csv(PREV / "results/mapping.csv")
                .query('peak_tissue=="Lung"')
                .ens
            )
            p["no_lung_peak"] = p[key][~p[key].index.isin(peak)]
            p["positive"] = p[key][p[key] > 0]
            p["negative_signed"] = p[key][p[key] < 0]
    p["VEGFA"] = pd.Series(1, index=[ens["VEGFA"]])
    return p, pd.DataFrame(
        details, columns=["panel", "gene", "direction", "ensembl", "measured"]
    )


def score(x, sig):
    # Last two axes are samples, genes, including bootstrap resamples.
    r = rankdata(x, axis=-2) / x.shape[-2]
    pos = sig.to_numpy() > 0
    a = r[..., pos].mean(axis=-1) if pos.any() else 0
    b = r[..., ~pos].mean(axis=-1) if (~pos).any() else 0
    return (a - b).round(12)


def compare(x, labels):
    y = np.asarray(labels, dtype=bool)
    v = np.asarray(x)
    delta = v[..., y, None] - v[..., None, ~y]
    return ((delta > 0) + 0.5 * (delta == 0)).sum(axis=(-1, -2))


def resample(x, signs, y):
    rng = np.random.default_rng(SEED)
    a = np.flatnonzero(y)
    b = np.flatnonzero(~y)
    boot = np.column_stack([rng.choice(ids, (B, len(ids))) for ids in [a, b]])
    result = []
    for i in range(0, len(boot), 125):
        vals = score(x[boot[i : i + 125]], signs)
        result.extend(compare(vals, np.arange(len(y)) < len(a)) / (len(a) * len(b)))
    return np.quantile(result, [0.025, 0.975])


def stratified(scores, d, keys):
    comp = 0
    win = 0
    groups = []
    for k, g in d.groupby(keys):
        y = g.Response.eq("R")
        if y.all() or not y.any():
            continue
        groups.append(str(k))
        comp += int(y.sum() * (~y).sum())
        win += compare(scores.loc[g.index], y)
    return [",".join(groups), win, comp]


def run(folder):
    counts, d, ens = load(folder)
    p, mapping = panels(ens, counts)
    y = d.Response.eq("R")
    d["reads"] = counts.sum(axis=1)
    d["detected"] = counts.gt(0).sum(axis=1)
    d["upper_quartile"] = counts.quantile(0.75, axis=1)
    x = counts.div(d.reads, axis=0) * 1e6
    alt = counts.div(d.upper_quartile, axis=0)
    assert np.isfinite(alt.to_numpy()).all()
    indirect = (d.Change <= 0) | (d.pfs >= 183)
    known = indirect | d.event.eq(1)
    tables = []
    assay = []
    strata = []
    i, j = np.where(
        (d.pfs.to_numpy()[:, None] < d.pfs.to_numpy()[None, :])
        & d.event.eq(1).to_numpy()[:, None]
    )
    for name, sig in p.items():
        a = x[sig.index].to_numpy()
        v = score(a, sig)
        s = pd.Series(v, index=d.index)
        d[name] = s
        boot = (
            resample(a, sig, y)
            if name in ["broad", "no_lung_peak", "ten"]
            else [None, None]
        )
        shrink = d.Change < 0
        br = compare(v, y)
        assert np.isclose(br, s.rank()[y].sum() - y.sum() * (y.sum() + 1) / 2)
        tables.append(
            [
                name,
                len(sig),
                int((a == 0).all(axis=0).sum()),
                y.sum(),
                (~y).sum(),
                br,
                br / (y.sum() * (~y).sum()),
                *boot,
                compare(score(alt[sig.index].to_numpy(), sig), y),
                compare(v, shrink),
                shrink.sum() * (~shrink).sum(),
                -s.rank().corr(d.Change.rank()),
                compare(s[known], indirect[known]),
                indirect.sum(),
                (~indirect & known).sum(),
                np.sum((v[i] < v[j]) + 0.5 * (v[i] == v[j])),
                len(i),
            ]
        )
        for k in ["Histology", "origin"]:
            sub = d if k == "origin" else d[d.Histology.ne("others")]
            strata.append([name, k, *stratified(s, sub, k)])
        for lab, mask in [
            ("omit_others", d.Histology != "others"),
            ("primary", d.origin.eq("Primary")),
            ("metastatic", d.origin.eq("Metastasis")),
        ]:
            strata.append(
                [
                    name,
                    lab,
                    "pooled",
                    compare(s[mask], y[mask]),
                    y[mask].sum() * (~y[mask]).sum(),
                ]
            )
        for endpoint in [
            "Vessel",
            "CD20",
            "CD8",
            "Endothelial cells",
            "B lineage",
            "reads",
            "detected",
        ]:
            pair = d[[name, endpoint]].dropna()

            def rho(df, name=name, endpoint=endpoint):
                return df[name].rank().corr(df[endpoint].rank())

            omitted = [rho(pair.drop(idx)) for idx in pair.index]
            g = pair.join(d.Histology)
            g = g[g.Histology.ne("others")]
            g = g.groupby("Histology").filter(lambda a: len(a) >= 2)
            r = g[[name, endpoint]].rank()
            r = r - r.groupby(g.Histology).transform("mean")
            assay.append(
                [
                    name,
                    endpoint,
                    len(pair),
                    rho(pair),
                    min(omitted),
                    max(omitted),
                    len(r),
                    r[name].corr(r[endpoint]),
                ]
            )
    d.index.name = "sample"
    return {
        "mapping": mapping,
        "profiles": d.reset_index(),
        "panels": pd.DataFrame(
            tables,
            columns=[
                "panel",
                "genes",
                "all_zero",
                "R",
                "NR",
                "R_wins",
                "fraction",
                "lower",
                "upper",
                "upper_quartile_wins",
                "shrink_wins",
                "shrink_pairs",
                "rho_reduction",
                "composite_wins",
                "composite_yes",
                "composite_no",
                "pfs_concordant",
                "pfs_comparable",
            ],
        ),
        "assays": pd.DataFrame(
            assay,
            columns=[
                "panel",
                "measurement",
                "n",
                "rho",
                "omit_min",
                "omit_max",
                "n_within",
                "histology_centered",
            ],
        ),
        "strata": pd.DataFrame(
            strata, columns=["panel", "subset", "common_groups", "wins", "pairs"]
        ),
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    with TemporaryDirectory() as folder:
        for name, table in run(args.cache or Path(folder)).items():
            text = table.to_csv(index=False, float_format="%.8g", lineterminator="\n")
            f = HERE / (name + ".csv")
            if args.write:
                f.write_text(text)
            elif f.read_text() != text:
                raise ValueError("Results differ: " + name)
            print(name, len(table))
