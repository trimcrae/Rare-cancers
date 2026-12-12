"""Use the original Agilent files as a technical sensitivity check."""

import hashlib
import gzip
import re
import shutil
from urllib.request import urlopen
from pathlib import Path
import sys

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FIELDS = ["gNonCtrlNumWellAboveBG", "gNonCtrl50PrcntNetSig", "gNumFeatureNonUnifOL"]


def check_quality(
    soft, cache, metadata, probes, values, panels, scores, score, compare, save
):
    seen = []
    flags = {}
    if "--write" not in sys.argv:
        reference = pd.read_csv(HERE / "raw_sources.csv", index_col="code")
    for entry in soft.split("^SAMPLE = ")[1:]:
        if "Sarcoma Tissue Sample" not in entry:
            continue
        code = re.search("!Sample_title = ([^:]+):", entry)[1]
        url = (
            re.search("!Sample_supplementary_file = (.*)", entry)[1]
            .strip()
            .replace("ftp:", "https:")
        )
        assert url.startswith(
            "https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM4729nnn/"
            + metadata.at[code, "GSM"]
            + "/suppl/"
        )
        path = cache / url.split("/")[-1]
        if not path.exists():
            with urlopen(url, timeout=150) as src, path.open("wb") as dst:
                shutil.copyfileobj(src, dst)
        with path.open("rb") as f:
            digest = hashlib.file_digest(f, "sha256").hexdigest()
        if "--write" not in sys.argv:
            assert digest == reference.at[code, "sha256"]
        with gzip.open(path, "rt", encoding="latin-1") as f:
            head = [next(f).rstrip().split("\t") for _ in range(9)]
            assert head[5][0] == "STATS" and head[6][0] == "DATA"
            metrics = dict(zip(head[5], head[6]))
            data = pd.read_csv(
                f, sep="\t", usecols=["ControlType", "ProbeName", "gIsWellAboveBG"]
            )
        seen.append([code, url, digest, *[float(metrics[k]) for k in FIELDS]])
        raw = data[data.ControlType.eq(0)]
        assert raw.gIsWellAboveBG.isin([0, 1]).all()
        selected = raw.groupby("ProbeName").gIsWellAboveBG.mean().reindex(probes.index)
        assert selected.notna().all()
        flags[code] = selected.gt(0.5)
    df = pd.DataFrame(seen, columns=["code", "url", "sha256", *FIELDS])
    save(df, "raw_sources.csv")
    qc = df.set_index("code").loc[metadata.index]
    out = []
    filtered = []
    for panel, sign in panels.items():
        x = scores[panel]
        for metric in FIELDS:
            q = qc[metric].rank()
            residual = x - np.polyval(np.polyfit(q, x, 1), q)
            out.append(
                [
                    panel,
                    metric,
                    x.round(12).rank().corr(q),
                    compare(q)[-1],
                    compare(residual)[-1],
                ]
            )
        for prop in [0, 0.5, 0.8]:
            passed = pd.DataFrame(flags).loc[:, metadata.index].mean(axis=1) >= prop
            genes = values.loc[:, passed].T.groupby(probes.GENE_SYMBOL).median().T
            valid = sign[sign.index.isin(genes.columns)]
            tested = score(genes, valid)
            if prop == 0:
                np.testing.assert_allclose(tested, x)
            filtered.append(
                [
                    panel,
                    prop,
                    int((valid > 0).sum()),
                    int((valid < 0).sum()),
                    *compare(tested)[2:],
                ]
            )
    save(
        pd.DataFrame(
            out,
            columns=[
                "panel",
                "metric",
                "spearman",
                "metric_higher",
                "panel_after_metric",
            ],
        ),
        "quality.csv",
    )
    save(
        pd.DataFrame(
            filtered,
            columns=[
                "panel",
                "min_fraction_arrays",
                "positive",
                "negative",
                "wins",
                "ties",
                "pairs",
                "fraction",
            ],
        ),
        "detected.csv",
    )
