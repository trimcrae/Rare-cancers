"""Overlay independently ranked Figure S6B dot heights and reconstructed signals."""

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from replay import BASE, read

ink, gray, teal, red = "#142942", "#435B70", "#00667C", "#D34617"
data = [r for r in read("comparison.csv") if r["panel"] == "B"]
assert len(data) == 234
fig, axes = plt.subplots(nrows=3, ncols=2, figsize=(10, 8.9), width_ratios=[0.36, 0.64])
fig.subplots_adjust(
    left=0.105, right=0.965, bottom=0.175, top=0.744, wspace=0.12, hspace=0.34
)


def label(x, y, text, size=11, color=ink, weight="normal", **kw):
    fig.text(x, y, text, fontsize=size, color=color, fontweight=weight, **kw)


label(
    0.043,
    0.953,
    "EXTRASKELETAL MYXOID CHONDROSARCOMA    /    FIGURE S6B",
    10,
    teal,
    "bold",
)
label(0.043, 0.902, "The 19 samples plotted as EMC match liposarcoma", 21, ink, "bold")
label(
    0.043,
    0.86,
    "All 234 expression values align within 0.15 pixel of the corresponding published dots.",
    13,
    gray,
)
for x, color, fill, text in [
    (0.055, teal, "white", "Measured from the published figure"),
    (0.52, red, red, "Reconstructed from GSE6481"),
]:
    fig.add_artist(
        Line2D(
            [x],
            [0.817],
            transform=fig.transFigure,
            marker="o",
            markersize=10 if fill == "white" else 6,
            markeredgecolor=color,
            markerfacecolor=fill,
            markeredgewidth=1.6,
        )
    )
    label(x + 0.019, 0.811, text, 11, ink)
for a, text in zip(
    axes[0], ("19 myxoid liposarcomas", "59 other soft-tissue sarcomas")
):
    a.set_title(text, fontsize=12, fontweight="bold", color=teal, pad=9)
for row, (gene, ticks) in enumerate(
    [("PXN", [5, 6, 7, 8, 9]), ("TYMS", [6, 7, 8, 9, 10]), ("H1FX", [5, 6, 7, 8, 9])]
):
    for col, group in enumerate(["case", "control"]):
        ax = axes[row, col]
        d = [r for r in data if r["gene"] == gene and r["group"] == group]
        x = [int(r["rank"]) for r in d]
        ax.set_xlim(0, len(d) + 1)
        ax.set_yticks(ticks)
        ax.set_ylim(ticks[0] - 0.48, ticks[-1] + 0.92)
        ax.set_xticks([1, 5, 10, 15, 19] if not col else [1, 10, 20, 30, 40, 50, 59])
        ax.spines[:].set_visible(False)
        ax.grid(axis="y", color="#D4E0E6", lw=0.75, zorder=0)
        ax.set_axisbelow(True)
        ax.tick_params(length=0, labelsize=9, colors=gray)
        if not col:
            ax.set_ylabel(gene, color=ink, fontweight="bold", fontsize=13, labelpad=9)
        ax.scatter(
            x,
            [float(r["figure"]) for r in d],
            s=76 if not col else 30,
            linewidth=1.4 if not col else 1,
            edgecolor=teal,
            facecolor="white",
        )
        ax.scatter(
            x,
            [float(r["geo"]) for r in d],
            s=17 if not col else 7,
            color=red,
            linewidth=0,
        )
label(
    0.5,
    0.110,
    "Rank from lowest to highest expression within each group and gene",
    11,
    ink,
    "bold",
    ha="center",
)
label(
    0.043,
    0.068,
    "Vertical axis shows log₂ expression. Each series is sorted separately. Ranks do not link samples across genes.",
    10,
    gray,
)
label(
    0.043,
    0.032,
    "Chaiboonchoe et al., PeerJ 14, e21497, Fig. S6B  •  Nakayama et al., GSE6481  •  AI reconstruction, 21 Dec 2026",
    9,
    gray,
)
fig.savefig(BASE / "overlay.png", dpi=190)
