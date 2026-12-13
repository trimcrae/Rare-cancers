"""Plot the published line and conditional minima without imputing patient outcomes."""

import csv
from fractions import Fraction
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
with (HERE / "readings.csv").open() as f:
    g = {float(r["month"]): float(r["figure_height"]) for r in csv.DictReader(f)}
with (HERE / "bounds.csv").open() as f:
    row = next(
        r for r in csv.DictReader(f) if r["starting"] == "11" and r["censored"] == "2"
    )
weak = float(Fraction(row["low"]))
strong = (11 - 4) / 11  # Four possible events before the surgical censors.
assert g[5.5] == g[6] == g[6.5] < weak < strong
ink, muted, orange, teal = "#112D43", "#516878", "#AB4323", "#006E66"
fig = plt.figure(figsize=(9.6, 4.15))


def label(x, y, words, size=11, color=ink, weight="normal"):
    fig.text(x, y, words, fontsize=size, color=color, weight=weight)


label(0.027, 0.897, "What can the six-month curve show?", 18, weight="bold")
label(
    0.027,
    0.815,
    "Progression-free survival   /   Italian chemotherapy series   /   11 patients",
    11,
    muted,
)
ax = fig.add_axes([0.072, 0.258, 0.399, 0.432])
ax.set_xlim(3.22, 6.9)
ax.set_ylim(0.398, 0.87)
ax.set_xticks([4, 5, 6])
ax.set_yticks([0.4, 0.5, 0.6, 0.7, 0.8], ["40%", "50%", "60%", "70%", "80%"])
ax.tick_params(length=0, pad=7, labelsize=10, colors=muted)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.grid(axis="y", color="#DCE5EA", lw=0.8)
ax.axvspan(4.942, 5.058, color="#FDEBDC", zorder=0)
ax.step(
    [3.35, 4, 5, 6.73],
    [g[t] for t in (3.5, 4.5, 5.5, 6.5)],
    where="post",
    color=orange,
    linewidth=2.6,
)
ax.scatter([6], [g[6]], s=40, c=orange, zorder=3)
ax.set_xlabel("Months", color=muted, fontsize=10, labelpad=2)
ax.text(5.09, 0.819, "Two surgical censors", color=ink, fontsize=10)
ax.text(5.09, 0.764, "at month 5", color=ink, fontsize=10)
label(0.51, 0.695, "SIX MONTHS", 9, muted, "bold")
for y, num, desc, sub, color in [
    (
        0.568,
        f"≈{g[6]:.0%}",
        "Published curve",
        "Approximate reading of Figure 2",
        orange,
    ),
    (
        0.418,
        f"{weak:.1%}",
        "Minimum using the risk count",
        "Five remain after at least two censors",
        teal,
    ),
    (
        0.268,
        f"{strong:.1%}",
        "Minimum using the listed times",
        "Four possible events, then two censors",
        teal,
    ),
]:
    label(0.508, y - 0.015, num, 15.5, color, "bold")
    label(0.633, y + 0.016, desc, 10.2, weight="bold")
    label(0.633, y - 0.041, sub, 9.1, muted)
label(
    0.027,
    0.061,
    "Stacchiotti et al. (2013), Table 2 and Figure 2. Minima are conditional bounds, not confidence limits.",
    9.5,
    muted,
)
fig.savefig(HERE / "comparison.png", dpi=220, facecolor="white")
