"""Shared quality review scoring and numeric replay helpers."""

import sys

import numpy as np
import pandas as pd
from source import DRUG, HERE


def save(name, table):
    payload = table.to_csv(index=False, lineterminator="\n", float_format="%.9g")
    if "--write" in sys.argv:
        (HERE / name).write_text(payload)
    elif payload != (HERE / name).read_text():
        raise AssertionError("Replay differs: " + name)


def pairs(x, samples):
    a = samples.index[samples.label.eq("R")]
    b = samples.index[samples.label.eq("NR")]
    diff = np.round(x.loc[a].to_numpy()[:, None] - x.loc[b].to_numpy(), 12)
    same = (
        samples.file_slide_id.loc[a].to_numpy()[:, None]
        == samples.file_slide_id.loc[b].to_numpy()
    )
    good = (diff > 0) + 0.5 * (diff == 0)
    return {
        "wins": int((diff > 0).sum()),
        "ties": int((diff == 0).sum()),
        "pairs": diff.size,
        "fraction": good.mean(),
        "slide_credit": good[same].sum(),
        "slide_pairs": int(same.sum()),
    }


def rho(a, b):
    return a.rank().corr(b.rank())


def quantile(frame):
    # Use the across-array mean for each ordered log intensity, averaging the
    # corresponding reference quantiles over each exact tie block.
    ref = np.sort(frame.values, axis=0).mean(axis=1)
    sums = np.r_[0.0, np.cumsum(ref)]
    lo = frame.rank(method="min").to_numpy(dtype=int) - 1
    hi = frame.rank(method="max").to_numpy(dtype=int)
    return pd.DataFrame(
        (sums[hi] - sums[lo]) / (hi - lo), index=frame.index, columns=frame.columns
    )


def panel_defs():
    m = pd.read_csv(DRUG / "mapping.csv")
    return {
        name: g.set_index("gene").direction
        for name, g in m[m.scored].groupby("panel", sort=True)
        if name in {"broad", "broad_no_lung", "Figure2C"}
    }
