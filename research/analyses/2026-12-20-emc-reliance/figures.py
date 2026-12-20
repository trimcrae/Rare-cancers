"""Draw two analytic displays from aggregate data. No individual records are reconstructed."""

import csv
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib import rcParams

rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
D = Path(__file__).parent
ink = "#173145"
teal = "#066D69"
rust = "#923F1B"
sub = "#3C5565"
muted = "#E8EFF2"


def page(h):
    fig = plt.figure(figsize=(10, h), facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 1000), ylim=(100 * h, 0))
    ax.axis("off")
    return fig, ax


def label(ax, x, y, s, size=12, c=ink, weight="normal", align="left"):
    ax.text(
        x,
        y,
        str(s),
        fontsize=size,
        ha=align,
        va="center",
        color=c,
        fontweight=weight,
        linespacing=1.34,
    )


def line(ax, x, y, b, color=muted, stroke=1):
    ax.plot([x, b], [y, y], lw=stroke, color=color)


def save(f, name):
    f.savefig(D / (name + ".png"), dpi=300, facecolor="white")
    plt.close(f)


def grid():
    data = list(csv.DictReader((D / "bounds.csv").open()))
    fig, ax = page(6.95)
    label(ax, 24, 29, "01     /     SIX-MONTH DECISION RULE", 10.5, teal, "bold")
    label(
        ax, 24, 73, "Which groups necessarily clear both thresholds?", 18, ink, "bold"
    )
    label(
        ax,
        24,
        115,
        "Each row puts every possible failure first. The two numbers are minimum success counts.",
        12,
        sub,
    )
    label(ax, 24, 165, "Population and assumption", 11, sub, "bold")
    for mid, txt in [
        (565, "First 20  •  need 13"),
        (756, "First 22  •  need 15"),
        (915, "Guaranteed?"),
    ]:
        label(ax, mid, 165, txt, 10.5, sub, "bold", "center")
    notes = [
        "Month 10 risk table alone",
        "Earlier timing of one step",
        "Later timing of one step",
        "Earlier step, all starters",
        "Later step, all starters",
        "Evaluable participants",
        "All enrolled",
    ]
    for i, r in enumerate(data):
        y = 208 + i * 53 + int(i >= 5) * 24
        if i == 5:
            line(ax, 24, y - 39, 970, ink, 1.2)
        color = teal if r["always_clears"] == "Yes" else rust
        shade = "#E1F2EF" if color == teal else "#F8E9DC"
        label(ax, 24, y, r["study"], 10.5, ink, "bold")
        label(ax, 111, y, notes[i], 11)
        label(
            ax,
            443,
            y,
            r["known_successes"] + " / " + r["pool"],
            11.5,
            sub,
            "bold",
            "right",
        )
        for x, col in ((565, "min20"), (756, "min22")):
            ax.add_patch(
                FancyBboxPatch(
                    (x - 84, y - 21),
                    168,
                    42,
                    boxstyle="round,pad=0,rounding_size=5",
                    fc=shade,
                    ec="none",
                )
            )
            label(ax, x, y, r[col], 14, color, "bold", "center")
        label(ax, 915, y, r["always_clears"], 12, color, "bold", "center")
    line(ax, 24, 591, 970)
    label(
        ax,
        24,
        626,
        "GEIS-32 tested pazopanib. GEIS-52 tested sunitinib plus nivolumab. Unplotted or unknown",
        11,
        sub,
    )
    label(
        ax,
        24,
        653,
        "outcomes count as failures here. “No” means the thresholds can be missed in some orderings.",
        11,
        sub,
    )
    save(fig, "decision")


def example():
    fig, ax = page(5.25)
    label(
        ax, 24, 27, "02     /     WORKED EXAMPLE   •   HYPOTHETICAL", 10.5, teal, "bold"
    )
    label(ax, 24, 70, "How 16 of 23 and 77% can coexist", 19, ink, "bold")
    label(
        ax,
        24,
        111,
        "One possible ordering before month six. The trial abstract does not supply the actual ordering.",
        11,
        sub,
    )
    for i, (n, action, step) in enumerate(
        [
            (23, "Enter follow-up", "100%"),
            (22, "One censored", "100%"),
            (17, "Five events", "17/22"),
            (16, "One censored", "17/22"),
        ]
    ):
        x = 24 + i * 244
        ax.add_patch(Rectangle((x, 149), 216, 146, fc="#E9F1F3", ec="none"))
        label(ax, x + 108, 174, action, 11, sub, "bold", "center")
        label(ax, x + 108, 214, n, 22, ink, "bold", "center")
        label(ax, x + 108, 242, "still observed", 10, sub, "normal", "center")
        label(ax, x + 108, 274, "Survival  " + step, 11, teal, "bold", "center")
        if i < 3:
            label(ax, x + 230, 221, "→", 16, sub, "bold", "center")
    label(ax, 24, 337, "Observed event-free fraction", 12, ink, "bold")
    label(ax, 24, 374, "16 / 23  =  69.6%", 17, ink, "bold")
    label(ax, 523, 337, "Kaplan–Meier estimate", 12, teal, "bold")
    label(ax, 523, 374, "17 / 22  =  77.3%", 17, teal, "bold")
    line(ax, 24, 406, 970)
    label(
        ax,
        24,
        441,
        "Only an event lowers the curve. Censoring preserves the time observed and reduces the number",
        11,
        sub,
    )
    label(
        ax,
        24,
        469,
        "at risk for later events. With both withdrawals before six months, 21 binary outcomes are known.",
        11,
        sub,
    )
    save(fig, "censoring")


if __name__ == "__main__":
    grid()
    example()
