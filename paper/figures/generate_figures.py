from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

OUT = Path(__file__).resolve().parent
BLUE = "#0072B2"
VERMILION = "#D55E00"
INK = "#252525"
GRID = "#D9DEE5"

plt.rcParams.update(
    {
        "font.family": "DejaVu Serif",
        "font.size": 9,
        "axes.labelsize": 9,
        "axes.titlesize": 10,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "axes.edgecolor": INK,
        "text.color": INK,
        "axes.labelcolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
    }
)


def spectrum_comparison():
    # Exact E1 data from paper/main.tex, Table 2 (tab:cex).
    e1 = ((Fraction(1, 10), Fraction(590, 599)), (Fraction(60), Fraction(9, 599)))
    einstein = ((Fraction(1), Fraction(1)),)

    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    for u, mass in e1:
        ax.vlines(float(u), 0, float(mass), color=BLUE, linewidth=2.2, zorder=2)
        ax.scatter(float(u), float(mass), color=BLUE, edgecolor="white", linewidth=0.6, s=48, zorder=3)
    for u, mass in einstein:
        ax.vlines(float(u), 0, float(mass), color=VERMILION, linewidth=2.2, zorder=2)
        ax.scatter(float(u), float(mass), color=VERMILION, edgecolor="white", linewidth=0.6, s=48, zorder=3)

    ax.annotate(r"$590/599$", xy=(0.1, float(e1[0][1])), xytext=(2, 6), textcoords="offset points", color=BLUE)
    ax.annotate(r"$1$", xy=(1, 1), xytext=(2, 6), textcoords="offset points", color=VERMILION)
    ax.annotate(
        r"$9/599$",
        xy=(60, float(e1[1][1])),
        xytext=(25, 0.18),
        textcoords="data",
        ha="center",
        color=BLUE,
        arrowprops={"arrowstyle": "-", "color": BLUE, "linewidth": 0.8},
    )

    ax.set_xscale("log")
    ax.set_xlim(0.06, 120)
    ax.set_ylim(0, 1.12)
    ax.set_xticks([0.1, 1, 10, 60], labels=["0.1", "1", "10", "60"])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel(r"Support coordinate $u=\omega^2/\Omega_E^2$ (log scale)")
    ax.set_ylabel("Probability mass at support point")
    ax.set_title("Same first moment, different spectral support", loc="left", pad=9)
    ax.legend(
        handles=[
            Line2D([0], [0], color=VERMILION, marker="o", linewidth=2, markersize=5, label="Einstein line"),
            Line2D([0], [0], color=BLUE, marker="o", linewidth=2, markersize=5, label="E1 two-line spectrum"),
        ],
        loc="upper right",
        frameon=False,
    )
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "spectrum-comparison.pdf")
    plt.close(fig)


def certified_gains():
    # Printed lower bounds and parameters from paper/main.tex, Tables 2 and 5.
    labels = [
        "E1\nλ=3",
        "E2\nλ=2",
        "E3\nλ=4",
        "λ=25.6",
        "λ=26",
        "λ=27",
        "λ=28",
    ]
    lower_bounds = [2.59, 29.09, 82.57, 2.353, 1.878, 10.326, 9.055]
    colors = [BLUE, BLUE, BLUE, VERMILION, VERMILION, VERMILION, VERMILION]

    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    positions = list(range(len(labels)))
    bars = ax.bar(positions, lower_bounds, color=colors, width=0.68, zorder=3)
    for bar, value in zip(bars, lower_bounds):
        ax.annotate(
            rf"$\geq {value:g}\%$",
            (bar.get_x() + bar.get_width() / 2, bar.get_height()),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=8,
            color=INK,
        )

    ax.set_xticks(positions, labels=labels)
    ax.set_xlabel("Parameter set")
    ax.set_ylabel("Certified lower bound on gain (%)")
    ax.set_title("The Einstein ceiling can remain valid while its optimizer changes", loc="left", pad=9)
    ax.set_ylim(0, 115)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax.set_axisbelow(True)
    ax.legend(
        handles=[
            Patch(facecolor=BLUE, label=r"$\mu^*/\lambda\geq1/2$"),
            Patch(facecolor=VERMILION, label=r"$\mu^*/\lambda<1/2$"),
        ],
        loc="upper left",
        frameon=False,
        ncols=2,
    )
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.subplots_adjust(left=0.12, right=0.99, top=0.87, bottom=0.23)
    fig.savefig(OUT / "certified-gains.pdf")
    fig.savefig(OUT / "certified-gains.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    spectrum_comparison()
    certified_gains()
