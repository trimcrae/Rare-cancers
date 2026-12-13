"""Reconstruct the patient tissue table for two genes. No analysis of other experiments."""

import hashlib
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

import numpy as np
import pandas as pd
from scipy.stats import ttest_ind

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "raw"))
from challenge import platform
from metrics import pairs, quantile, rho
from source import load

PUB = {
    "HAR1B": [(2.25, 0.09)],
    "HOTAIR": [(1.74, 0.06), (1.35, 0.28), (1.30, 0.12), (1.26, 0.73), (1.08, 0.94)],
}
QC = [
    "fraction_gIsBGPopnOL",
    "gGlobalBGInlierAve",
    "gNonCtrlNumWellAboveBG",
    "gNonCtrl50PrcntNetSig",
    "flagged_fraction",
    "negative_foreground",
    "E1A_foreground",
    "ERCC_foreground",
]


def save(name, rows):
    payload = pd.DataFrame(rows).to_csv(
        index=False, float_format="%.9g", lineterminator="\n"
    )
    if "--write" in sys.argv:
        (HERE / name).write_text(payload)
    elif (HERE / name).read_text() != payload:
        raise AssertionError(name)


def workbook(probes, values):
    import openpyxl

    with TemporaryDirectory() as tmp:
        path = Path(os.environ.get("GEO_CACHE", tmp)) / "tissue.xlsx"
        if not path.exists():
            with urlopen(
                "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156344/suppl/GSE156344_Processed_data_file.xlsx",
                timeout=180,
            ) as src:
                data = src.read()
        else:
            data = path.read_bytes()
        if (
            hashlib.sha256(data).hexdigest()
            != "fab9c3fef37cc5078b5ebca39dc725e5fcf8f7f832f6c409bc59433252e51eef"
        ):
            raise ValueError("Unexpected workbook hash")
        import io

        w = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
        sheet = w["F58341"].values
        names = [x.split(".")[0] for x in next(sheet)[8:31]]
        assert len(set(names)) == 23 and set(names) == set(values.columns)
        found = {}
        for row in sheet:
            if row[1] in PUB or row[2] in probes:
                key = row[2]
                assert key not in found and probes[key] == row[1]
                found[key] = row
                np.testing.assert_allclose(
                    row[8:31], values.loc[key, names], atol=5e-7, rtol=0
                )
        assert set(found) == set(probes.index)
        return found


def stats(x, y):
    a = x[y]
    b = x[~y]
    return np.exp2(a).mean() / np.exp2(b).mean(), ttest_ind(a, b, equal_var=True).pvalue


def joint(values, group, covariate):
    # Conventional model-based OLS uncertainty.
    from scipy.stats import t

    X = np.column_stack([np.ones(len(group)), group, covariate]).astype(float)
    beta, _, rank, _ = np.linalg.lstsq(X, values.to_numpy(), rcond=None)
    assert rank == X.shape[1]
    error = values.to_numpy() - X @ beta
    df = len(group) - rank
    variance = np.dot(error, error) / df
    se = (np.linalg.inv(X.T @ X)[1, 1] * variance) ** 0.5
    width = se * t.ppf(0.975, df)
    return {
        "ratio": np.exp2(beta[1]),
        "low": np.exp2(beta[1] - width),
        "high": np.exp2(beta[1] + width),
        "residual_df": df,
    }


def main(samples, _, raw, q):
    adjusted = []
    annotation, values = platform(samples)
    probes = annotation[annotation.isin(PUB)]
    assert probes.value_counts().to_dict() == {"HAR1B": 3, "HOTAIR": 5}
    tab = workbook(probes, values) if "--xlsx" in sys.argv else {}
    y = samples.label.eq("R")
    assert y.index.equals(values.columns)
    selected = probes.index
    full = raw.xs("gProcessedSignal", axis=1, level=1)
    foreground = raw.xs("gMedianSignal", axis=1, level=1)
    clean = raw.xs("clean", axis=1, level=1)
    detected = raw.xs("detected", axis=1, level=1)
    datasets = {
        "deposited": values.loc[selected],
        "quantile_processed": quantile(np.log2(full.clip(lower=1))).loc[selected],
        "quantile_foreground": quantile(np.log2(foreground.clip(lower=1))).loc[
            selected
        ],
    }
    sensitivity = []
    covariates = []
    summary = []
    times = []
    for method, frame in datasets.items():
        grouped = frame.groupby(probes).median()
        merged = pd.concat([frame, grouped.rename(index=lambda k: k + "_median")])
        for key, x in merged.iterrows():
            single = key in selected
            symbol = probes[key] if single else key.split("_")[0]
            item = {"method": method, "gene": symbol, "measurement": key}
            fc, p = stats(x, y)
            gm = np.exp2(x[y].mean() - x[~y].mean())
            result = {
                **item,
                "arithmetic_ratio": fc,
                "geometric_ratio": gm,
                "pooled_p": p,
                "welch_p": ttest_ind(x[y], x[~y], equal_var=False).pvalue,
                **pairs(x, samples),
            }
            sensitivity.append(result)
            if method != "deposited":
                continue
            matched = (
                [
                    j + 1
                    for j, (a, b) in enumerate(PUB[symbol])
                    if (round(fc, 2), round(p, 2)) == (a, b)
                ]
                if single
                else []
            )
            if single and tab:
                row = tab[key]
                assert np.isclose(max(gm, 1 / gm), row[6], atol=1e-6) and np.isclose(
                    p, row[5], atol=1e-6
                )
            for spec, covar in [
                ("unadjusted", np.empty((len(y), 0))),
                (
                    "slide",
                    pd.get_dummies(samples.file_slide_id, drop_first=True).values,
                ),
            ]:
                adjusted.append({**item, "covariate": spec, **joint(x, y, covar)})
            for metric in QC:
                adjusted.append(
                    {
                        **item,
                        "covariate": metric,
                        **joint(x, y, q[metric].rank().to_numpy()),
                    }
                )
                z = q[metric].rank()
                residual = x - np.polyval(np.polyfit(z, x, 1), z)
                covariates.append(
                    {
                        **item,
                        "metric": metric,
                        "spearman": rho(x, z),
                        "within_R_rho": rho(x[y], z[y]),
                        "within_NR_rho": rho(x[~y], z[~y]),
                        "residual_ratio": stats(residual, y)[0],
                        **pairs(residual, samples),
                    }
                )
            for drop in samples.index:
                fc1, p1 = stats(x.drop(drop), y.drop(drop))
                times.append(
                    {
                        **item,
                        "omitted": drop,
                        "arithmetic_ratio": fc1,
                        "pooled_p": p1,
                        "passes": (fc1 > 1.5 or fc1 < 0.67) and p1 < 0.1,
                    }
                )
            summary.append(
                {
                    **result,
                    "table_row_in_gene": matched[0] if matched else "",
                    "detected_R": int(detected.loc[key, y].sum()) if single else "",
                    "detected_NR": int(detected.loc[key, ~y].sum()) if single else "",
                    "no_clean_spot": int(clean.loc[key].isna().sum()) if single else "",
                }
            )
    save("adjusted.csv", adjusted)
    save("measurements.csv", summary)
    save("normalization.csv", sensitivity)
    save("technical.csv", covariates)
    save("omissions.csv", times)


if __name__ == "__main__":
    main(*load())
