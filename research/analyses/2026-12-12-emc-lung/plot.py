"""Draw one point per specimen from the checked tables. Uses matplotlib 3.10.8."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.ticker import FormatStrFormatter

base = Path(__file__).resolve().parent
ink = "#162f48"
muted = "#455e70"
teal = "#006f70"
rust = "#a64a21"
paper = "#fcfbf7"
fig = plt.figure(figsize=(11.1, 8.25), facecolor=paper)


def label(x, y, t, sz=12, c=ink, b=False):
    fig.text(
        x, y, t, fontsize=sz, color=c, weight="bold" if b else "normal", va="center"
    )


label(0.045, 0.949, "Two questions about the same gene lists", 22, b=True)
label(
    0.045,
    0.899,
    "Each dot represents one tumor. Higher scores mean closer agreement with the published pattern.",
    12,
    muted,
)
trial = pd.read_csv(base / "figure/scores.csv")
trial = trial[trial.contrast == "dimensional"].merge(
    pd.read_csv(base / "figure/labels.csv"), on="sample", validate="one_to_one"
)
assert len(trial) == 10


def row(y, title, axis_label, limits, ticks, groups):
    label(0.045, y, title, 13, b=True)
    ax = fig.add_axes([0.255, y - 0.12, 0.665, 0.097], facecolor=paper)
    ax.set_xlim(*limits)
    ax.set_ylim(-0.5, 1.5)
    ax.set_xticks(ticks)
    ax.xaxis.set_major_formatter(FormatStrFormatter("%.1f"))
    ax.set_yticks([1, 0], [g[0] for g in groups])
    ax.tick_params(axis="both", labelsize=11, pad=10, length=0, colors=muted)
    for side in ax.spines.values():
        side.set_visible(False)
    ax.grid(axis="x", color="#dde3e4", lw=1)
    for pos, (_, vals), color in zip([1, 0], groups, [teal, rust]):
        ax.axhline(pos, color="#c8d3d4", lw=1, zorder=1)
        ax.scatter(
            vals,
            [pos] * len(vals),
            s=84,
            edgecolor=paper,
            linewidth=1,
            color=color,
            zorder=3,
        )
    ax.set_xlabel(axis_label, fontsize=10.5, labelpad=6, color=muted)


label(0.045, 0.824, "A    |    PAZOPANIB TRIAL     /     10 EMC TUMORS", 11, teal, True)
row(
    0.778,
    "The ten vascular genes separated the groups used to select them.",
    "Mean rank across ten genes",
    (0.18, 1.02),
    [0.2, 0.4, 0.6, 0.8, 1.0],
    [
        (name, trial[trial.group_in_contrast == key].mean_percentile_rank)
        for name, key in [
            ("Some shrinkage  (5)", "first"),
            ("No shrinkage  (5)", "second"),
        ]
    ],
)
fig.add_artist(
    Line2D([0.045, 0.956], [0.564, 0.564], transform=fig.transFigure, color="#bbcbce")
)
label(
    0.045,
    0.519,
    "B    |    SEPARATE MET500 BIOPSIES     /     4 EMC TUMORS",
    11,
    teal,
    True,
)
for prefix, y, title, xlabel, lim, ticks in [
    (
        "",
        0.475,
        "The broad list scored higher in both lung samples.",
        "Mean rank difference across 197 genes",
        (-0.24, 0.24),
        [-0.2, -0.1, 0, 0.1, 0.2],
    ),
    (
        "figure_",
        0.259,
        "For the ten vascular genes, a soft tissue biopsy scored highest.",
        "Mean rank across ten genes",
        (0.18, 1.02),
        [0.2, 0.4, 0.6, 0.8, 1.0],
    ),
]:
    samples = pd.read_csv(base / "results" / (prefix + "EMC_scores.csv"))
    assert len(samples) == 4
    row(
        y,
        title,
        xlabel,
        lim,
        ticks,
        [
            (name, samples[samples.site == site].rank_difference)
            for name, site in [
                ("Lung  (2)", "lung"),
                ("Soft tissue  (2)", "soft_tissue"),
            ]
        ],
    )
label(
    0.045,
    0.032,
    "Ranks are relative to each group of samples. These observations have no clinical cutoff or uncertainty interval.",
    10,
    muted,
)
fig.savefig(base / "site.png", dpi=160, facecolor=paper)

# Each dot in both panes comes from the same set of 23 tumors.
cases = pd.read_csv(base / "drug/cases.csv").merge(
    pd.read_csv(base / "drug/raw_sources.csv"), on="code", validate="one_to_one"
)
assert cases.label.value_counts().to_dict() == {"R": 13, "NR": 10}
fig, axes = plt.subplots(1, 2, figsize=(11.1, 5.4), facecolor=paper)
fig.subplots_adjust(left=0.094, right=0.963, top=0.727, bottom=0.235, wspace=0.31)
label(0.042, 0.922, "A promising association has a technical warning", 20, b=True)
label(
    0.042,
    0.846,
    "Other sarcomas treated with pazopanib   /   23 tumors, no identified EMC",
    12,
    muted,
)
for ax, key, title in zip(
    axes, ["broad", "Figure2C"], ["Broad gene list", "Ten vascular genes"]
):
    ax.set_facecolor(paper)
    for group, c, marker, name in [
        ("R", teal, "o", "Responder  (13)"),
        ("NR", rust, "^", "Nonresponder  (10)"),
    ]:
        sub = cases[cases.label == group]
        ax.scatter(
            sub.gNonCtrlNumWellAboveBG / 1000,
            sub[key],
            label=name,
            color=c,
            marker=marker,
            s=65,
            edgecolor=paper,
            lw=0.8,
            zorder=3,
        )
    for side in ax.spines.values():
        side.set_visible(False)
    ax.set_title(title, color=ink, weight="bold", fontsize=13)
    ax.set_xlabel(
        "Signals above background (thousands)", color=muted, fontsize=11, labelpad=7
    )
    ax.set_ylabel(
        "Mean rank difference" if key == "broad" else "Mean rank",
        color=muted,
        fontsize=11,
    )
    ax.set_xticks([40, 45, 50, 55, 60])
    ax.set_xlim(36.8, 60.2)
    ax.set_ylim((-0.17, 0.12) if key == "broad" else (0.26, 0.94))
    ax.tick_params(colors=muted, length=0, pad=6)
    ax.grid(color="#d7dfdf", lw=0.85, zorder=0)
axes[0].legend(loc="lower left", frameon=False, fontsize=10, labelcolor=ink)
label(
    0.045,
    0.065,
    "Each point is a tumor. The study’s response definition includes some cases without shrinkage. The y-axis scales differ.",
    10.2,
    muted,
)
fig.savefig(base / "drug" / "quality.png", dpi=160, facecolor=paper)
