"""Compare a non-lung endothelial gene reference with the parent pilot scores."""

import argparse
import gzip
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
KNOWN = {"MO_1088", "MO_1180", "MO_1222", "MO_1381"}
PREFIX = {"broad": "", "vascular": "angiogenesis_", "PR_PD": "prpd_"}


def run(cache, pilot, inputs):
    manifest = pd.read_csv(pilot / "sources.tsv", sep="\t", header=None).set_index(0)
    for f in ["m.txt.gz", "meta.txt", "gtex.gz"]:
        with (cache / f).open("rb") as io:
            if hashlib.file_digest(io, "sha256").hexdigest() != manifest.at[f, 2]:
                raise ValueError(
                    f"Unexpected {f}. Use exact files from the parent replay."
                )
    meta = pd.read_csv(cache / "meta.txt", sep="\t").set_index("Sample_id")
    meta = meta[meta.index.str.contains("-capt-") & meta.cohort.eq("SARC")]
    meta = meta[~meta.sample_source.eq("MO_1023")]
    assert meta.sample_source.is_unique
    g = pd.read_csv(
        cache / "gtex.gz", sep="\t", skiprows=2, usecols=["Name", "Description"]
    )
    ens = (
        g.loc[~g.Description.duplicated(False)]
        .set_index("Description")
        .Name.str.split(".")
        .str[0]
    )
    ctrl = pd.read_csv(HERE / "reference.csv").symbol.tolist()
    fig = pd.read_csv(inputs / "figure_signs.csv").gene.tolist()
    lookup = ens.reindex(ctrl + fig).dropna()
    assert lookup.is_unique
    rev = dict(zip(lookup, lookup.index))
    values = {}
    with gzip.open(cache / "m.txt.gz", "rt") as io:
        sample_ids = next(io).rstrip().split("\t")[1:]
        for line in io:
            gene, tail = line.split("\t", 1)
            gene = gene.split(".")[0]
            if gene in rev:
                assert rev[gene] not in values
                values[rev[gene]] = np.fromstring(tail, sep="\t")
    x = pd.DataFrame(values, index=sample_ids).loc[meta.index]
    x.index = meta.sample_source
    assert x.notna().all().all() and set(fig).issubset(x.columns)
    print(
        "Reference coverage",
        len(x.columns.intersection(ctrl)),
        "of",
        len(ctrl),
        "missing",
        sorted(set(ctrl) - set(x.columns)),
    )
    output = []
    secondary = []
    for group in ["EMC", "other_SARC"]:
        m = meta[meta.sample_source.isin(KNOWN) == (group == "EMC")]
        ranks = x.loc[m.sample_source].rank(pct=True)
        data = m.set_index("sample_source")[["biopsy_tissue"]].rename(
            columns={"biopsy_tissue": "site"}
        )
        data["reference"] = ranks[ranks.columns.intersection(ctrl)].mean(axis=1)
        data["figure"] = ranks[fig].mean(axis=1)
        for panel, prefix in PREFIX.items():
            src = pd.read_csv(
                pilot / "results" / f"{prefix}{group}_scores.csv"
            ).set_index("public_code")
            assert set(data.index) == set(src.index) and src.site.reindex(
                data.index
            ).equals(data.site)
            data[panel] = src.rank_difference
        if group == "EMC":
            assert set(data.index) == KNOWN
            emc = data.sort_index().reset_index()
            continue
        data["tc"] = m.set_index("sample_source").tc
        assert data.tc.notna().all()
        data["eight"] = ranks[[g for g in fig if g not in {"FLT1", "FLT4"}]].mean(
            axis=1
        )
        data[["FLT1", "FLT4"]] = ranks[["FLT1", "FLT4"]]
        atypical = ["MO_1251", "MO_1329", "MO_1344", "TP_2043", "MO_1525"]
        for site in ["all", "lung", "soft_tissue"]:
            subset = data if site == "all" else data[data.site == site]
            for panel in [*PREFIX, "figure"]:

                def spearman(sub):
                    return (
                        sub.reference.round(12).rank().corr(sub[panel].round(12).rank())
                    )

                leave_out = [spearman(subset.drop(i)) for i in subset.index]
                output.append(
                    [
                        site,
                        len(subset),
                        panel,
                        spearman(subset),
                        min(leave_out),
                        max(leave_out),
                    ]
                )
            for panel in ["broad", "figure", "eight", "FLT1", "FLT4"]:
                sr = subset[[panel, "reference", "tc"]].round(12).rank()
                cov = np.column_stack([np.ones(len(sr)), sr.tc])
                y = sr[[panel, "reference"]].to_numpy()
                residuals = y - cov @ np.linalg.lstsq(cov, y, rcond=None)[0]
                partial = np.corrcoef(residuals.T)[0, 1]
                retained = subset.drop(index=atypical, errors="ignore")
                secondary.append(
                    [
                        site,
                        panel,
                        len(sr),
                        spearman(subset),
                        sr[panel].corr(sr.tc),
                        sr.reference.corr(sr.tc),
                        partial,
                        len(retained),
                        spearman(retained),
                    ]
                )
    return {
        "emc_profiles": emc,
        "secondary": pd.DataFrame(
            secondary,
            columns=[
                "site",
                "panel",
                "n",
                "spearman",
                "panel_tc",
                "reference_tc",
                "partial_tc",
                "n_filtered",
                "filtered_spearman",
            ],
        ),
        "correlations": pd.DataFrame(
            output,
            columns=[
                "site",
                "n",
                "panel",
                "spearman",
                "leave_one_out_min",
                "leave_one_out_max",
            ],
        ),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--pilot", type=Path, default=HERE.parent)
    p.add_argument(
        "--cache",
        type=Path,
        help="Directory with m.txt.gz, meta.txt and gtex.gz from parent replay",
    )
    p.add_argument("--inputs", type=Path)
    p.add_argument("--write", type=Path)
    args = p.parse_args()
    for key, result in run(
        args.cache or args.pilot, args.pilot, args.inputs or args.pilot / "inputs"
    ).items():
        f = (args.write or HERE) / (key + ".csv")
        text = result.to_csv(index=False, lineterminator="\n", float_format="%.6f")
        if args.write:
            f.write_text(text, encoding="utf-8")
        elif text != f.read_text(encoding="utf-8"):
            raise ValueError(f"Replay differs from {f}")
        print(f.name, len(result), "written" if args.write else "verified")
