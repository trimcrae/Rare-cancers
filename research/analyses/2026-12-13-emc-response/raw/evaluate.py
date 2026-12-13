"""Exploratory normalization and technical checks using GSE156344, one tumor per case."""

import numpy as np
import pandas as pd
from challenge import control_checks, match_by_quality
from metrics import pairs, panel_defs, quantile, rho, save
from source import load


def gene_view(mat, probes, rank_across=True):
    selected = mat.index.intersection(probes.index)
    g = mat.loc[selected].groupby(probes.loc[selected]).median().T
    return g.rank(axis=0, pct=True) if rank_across else g


def component(g, sign):
    d = sign[sign.index.isin(g.columns)]
    a = g[d.index[d > 0]].mean(axis=1)
    yield "positive", a, int((d > 0).sum()), 0
    if d.lt(0).any():
        b = g[d.index[d < 0]].mean(axis=1)
        yield "negative", b, 0, int((d < 0).sum())
        yield "difference", a - b, int((d > 0).sum()), int((d < 0).sum())


def readouts(raw):
    foreground = raw.xs("gMedianSignal", axis=1, level=1)
    processed = raw.xs("gProcessedSignal", axis=1, level=1)
    detection = raw.xs("detected", axis=1, level=1).mean(axis=1)
    usable = raw.xs("clean", axis=1, level=1).dropna()
    for n, data in [("foreground", foreground), ("processed", processed)]:
        yield n + "_across", data, True
        yield n + "_within", data.rank(axis=0, pct=True), False
        yield n + "_within_then_across", data.rank(axis=0, pct=True), True
        scaled = np.log2(data.clip(lower=1))
        scaled = scaled - scaled.quantile(0.75, axis=0)
        yield n + "_p75", scaled, True
        normalized = quantile(np.log2(data.clip(lower=1)))
        yield n + "_quantile", normalized, True
        for minprop in [0.8, 1.0]:
            keep = detection >= minprop
            yield (
                n + "_quantile_detect" + str(round(minprop * 100)),
                normalized.loc[keep],
                True,
            )
    norm_clean = quantile(np.log2(usable.clip(lower=1)))
    yield "processed_clean_quantile", norm_clean, True
    yield (
        "processed_clean_quantile_detect80",
        norm_clean.loc[detection.reindex(usable.index) >= 0.8],
        True,
    )


def run(samples, probes, raw, qc):
    assert raw.columns.get_level_values(0).unique().equals(samples.index)
    assert qc.index.equals(samples.index)
    assert qc.scan_day.nunique() == samples.file_slide_id.nunique() == 4
    assert qc.groupby(samples.file_slide_id).scan_day.nunique().eq(1).all()
    defs = panel_defs()
    outputs, individual, quality, arm_details = [], [], [], []
    q = qc.gNonCtrlNumWellAboveBG
    for method, mat, across in readouts(raw):
        g = gene_view(mat, probes, across)
        for panel, sign in defs.items():
            for arm, score, npos, nneg in component(g, sign):
                outputs.append(
                    dict(
                        panel=panel,
                        method=method,
                        arm=arm,
                        npos=npos,
                        nneg=nneg,
                        **pairs(score, samples),
                        rho_detected=rho(score, q),
                        rho_previous=rho(score, samples[panel]),
                    )
                )
                if panel == "broad" and method in {
                    "processed_quantile",
                    "foreground_within",
                    "processed_clean_quantile_detect80",
                }:
                    individual.append(score.rename(method + "_" + arm))
    result = pd.DataFrame(outputs)
    save("scores.csv", result)
    individual = pd.concat(individual, axis=1)
    save(
        "sample_checks.csv",
        pd.concat([qc, individual], axis=1).rename_axis("code").reset_index(),
    )
    previous = samples.broad
    for name, x in qc.items():
        if name == "scan_day" or x.nunique() < 2:
            continue
        quality.append(
            dict(
                field=name,
                **pairs(x, samples),
                rho_detected=rho(x, q),
                rho_broad=rho(x, previous),
                rho_raw_quantile=rho(x, individual.processed_quantile_difference),
            )
        )
    save("quality.csv", pd.DataFrame(quality))
    detected = raw.xs("detected", axis=1, level=1).mean(axis=1)
    logmat = np.log2(raw.xs("gProcessedSignal", axis=1, level=1).clip(lower=1))
    qn = quantile(logmat)
    flagged = raw.xs("clean", axis=1, level=1).isna().any(axis=1)
    d = defs["broad"]
    for mask_name, mask in [
        ("all", detected >= 0),
        ("high", detected >= 0.8),
        ("low", detected < 0.8),
        ("every", detected == 1),
    ]:
        g = gene_view(qn.loc[mask], probes)
        for arm, score, npos, nneg in component(g, d):
            if arm == "difference":
                continue
            ids = d.index[d.eq(1 if arm == "positive" else -1)]
            ix = probes.index[probes.isin(ids) & mask.loc[probes.index]]
            arm_details.append(
                dict(
                    probe_tier=mask_name,
                    arm=arm,
                    n_probes=len(ix),
                    n_genes=npos + nneg,
                    detection_mean=detected.loc[ix].mean(),
                    flagged_on_any=flagged.loc[ix].mean(),
                    median_log_intensity=logmat.loc[ix].median(axis=1).median(),
                    **pairs(score, samples),
                    rho_detected=rho(score, q),
                )
            )
    save("arms.csv", pd.DataFrame(arm_details))
    chosen = individual.filter(regex="_difference$").copy()
    chosen["previous"] = previous
    control_checks(chosen, qc, samples)
    match_by_quality(raw, samples, probes)


if __name__ == "__main__":
    run(*load())
