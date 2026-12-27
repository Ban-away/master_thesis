"""Reproduce the two DS01 figures in Chapter 2 from the archived NPZ summaries.

Run python figures/public_signal_plots.py [--source <redesign directory>].
The source archives nc_cruise.npz and nc_corr.npz are the DS01 development
partition summaries from prep_nc3.py and prep_nc5.py. No model is fitted.
The page width is the final 153.5 mm LaTeX width.
"""
from pathlib import Path
import argparse

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Rectangle
import numpy as np


ROOT = Path(__file__).resolve().parent
SOURCE = Path(r"D:\Development\paper\data\main\N-CMAPSS\data_set\redesign")
WIDTH = 153.5 * 72 / 25.4
INK = "#162932"
BLUE = "#204d71"
BROWN = "#99451e"
GRID = "#d2dbe1"
CHANNELS = "T24 T30 T48 T50 P15 P2 P21 P24 Ps30 P40 P50 Nf Nc Wf".split()


def style():
    mpl.rcParams.update({
        "font.family": ["Times New Roman", "SimSun", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "pdf.fonttype": 42,
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "text.color": INK,
        "axes.labelcolor": INK,
        "axes.edgecolor": INK,
        "axes.linewidth": .65,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
        "axes.unicode_minus": True,
        "xtick.color": INK,
        "ytick.color": INK,
        "xtick.major.size": 2.3,
        "ytick.major.size": 2.3,
        "xtick.major.width": .65,
        "ytick.major.width": .65,
        "grid.linewidth": .5,
        "grid.color": GRID,
        "legend.frameon": False,
        "legend.fontsize": 9.5,
    })


def box(fig, x, y, w, h):
    """Absolute placement in final printed points."""
    height = fig.get_figheight() * 72
    return fig.add_axes([x / WIDTH, y / height, w / WIDTH, h / height])


def save(fig, name, directory):
    fig.savefig(directory / f"layout-{name}.pdf", metadata={
        "Title": f"N-CMAPSS DS01 {name}", "CreationDate": None,
        "ModDate": None})
    plt.close(fig)


def correlation(source, directory):
    with np.load(source / "nc_corr.npz") as z:
        R, C, names = z["R"], z["C"], z["names"].tolist()
    assert names == CHANNELS and R.shape == (14, 4)
    assert np.allclose(C, C.T) and np.allclose(C.diagonal(), 1)
    pairs = np.argwhere(np.tril(C, -1) >= .999)
    assert {(names[j], names[i]) for i, j in pairs} == {
        ("T30", "Nc"), ("P15", "P21"), ("Ps30", "P40")}
    assert np.count_nonzero((np.tril(C, -1) >= .95) & (C < .999)) == 19
    palette = LinearSegmentedColormap.from_list(
        "correlation", [BROWN, "#e1b599", "#f7f8f8", "#a9c5d6", BLUE], N=512)
    norm = Normalize(-1, 1)
    fig = plt.figure(figsize=(WIDTH / 72, 245 / 72))
    left = box(fig, 25, 29, 116, 196)
    right = box(fig, 175, 29, 257, 196)
    for ax, data, columns, title in (
            (left, R, ["alt", "Mach", "TRA", "T2"], "(a) 传感通道与工况变量"),
            (right, C, names, "(b) 传感通道之间的相关性")):
        ax.set_xlim(-.5, len(columns) - .5)
        ax.set_ylim(len(names) - .5, -.5)
        ax.set_yticks(range(14), names)
        ax.set_xticks(range(len(columns)), columns)
        if ax is right:
            ax.tick_params(axis="x", labelrotation=55)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=3, axis="both", labelsize=9.4)
        ax.set_title(title, pad=7.0)
        for (i, j), r in np.ndenumerate(data):
            if ax is right and j > i:
                continue
            rgb = palette(norm(r))
            ink = "white" if np.dot(rgb[:3], [.2126, .7152, .0722]) < .52 else INK
            ax.add_patch(Rectangle((j-.5, i-.5), 1, 1, facecolor=rgb,
                                   edgecolor="white", linewidth=.68))
            if ax is left:
                ax.text(j, i, f"{r:.2f}".replace("-", "−"), ha="center",
                        va="center", color=ink, fontsize=9.3)
            elif r < 0:
                ax.text(j, i, "−", ha="center", va="center", color=INK, fontsize=10)
    for i, j in pairs:
        for edge, lw in (("white", 2.7), ("#111111", 1.25)):
            right.add_patch(Rectangle((j-.45, i-.44), .90, .88, fill=False,
                                      edgecolor=edge, linewidth=lw, zorder=5))
    # A vector colour scale above the diagonal leaves room for horizontal labels.
    scale = box(fig, 304, 193, 118, 7.5)
    scale.set(xlim=(-1, 1), ylim=(0, 1))
    steps = 128
    for i in range(steps):
        scale.add_patch(Rectangle((-1 + 2*i/steps, 0), 3.30/steps, 1,
                                  facecolor=palette((i+.5)/steps),
                                  edgecolor="none", antialiased=False))
    scale.set_xticks([-1, -.5, 0, .5, 1], ["−1", "−0.5", "0", "0.5", "1"])
    scale.set_yticks([])
    scale.tick_params(pad=2, labelsize=9.3)
    scale.spines[:].set_visible(False)
    scale.set_title("Pearson 相关系数 r", fontsize=9.5, pad=5)
    right.text(.96, .725, "负号标明负相关", ha="right", va="center",
               transform=right.transAxes, fontsize=9.4)
    save(fig, "correlation", directory)


def condition(source, directory):
    with np.load(source / "nc_cruise.npz") as z:
        names = z["names"]
        assert names.tolist() == CHANNELS
        ordering = np.argsort(z["r2"])[::-1]
        r2, fraction = z["r2"][ordering], z["frac"][ordering] * 100
        assert np.allclose(z["frac"], abs(z["late"] - z["early"]) / z["rng"])
        early, late = z["t50_early"], z["t50_late"]
        assert len(early) == z["n_early"] and len(late) == z["n_late"]
    fig = plt.figure(figsize=(WIDTH / 72, 370 / 72))
    left = box(fig, 29, 171, 177, 179)
    right = box(fig, 252, 171, 179, 179)
    bottom = box(fig, 41, 31, 386, 83)
    y = np.arange(len(ordering))
    for ax, values, start, end, marks, title, caption, fmt, colour, marker in (
        (left, r2, .969, 1.005, [.97, .98, .99, 1],
         "(a) 工况回归的判定系数", "判定系数 R²", ".3f", BLUE, "o"),
        (right, fraction, 0, 4.12, [0, 1, 2, 3, 4],
         "(b) 巡航时不同寿命阶段的均值差", "均值差绝对值与通道全距之比 / %",
         ".2f", BROWN, "s")):
        ax.set_title(title, fontsize=10.4, pad=7)
        ax.set(xlim=(start, end), ylim=(13.55, -.55))
        ax.set_xticks(marks)
        ax.set_yticks(y, names[ordering])
        ax.tick_params(pad=3.0, labelsize=9.6)
        ax.tick_params(axis="y", length=0)
        ax.set_xlabel(caption, labelpad=3.5)
        ax.grid(axis="x")
        ax.hlines(y, start, values, lw=.8, color=colour, alpha=.42)
        ax.scatter(values, y, marker=marker, s=14, color=colour, zorder=3,
                   edgecolors="none", clip_on=False)
        for i, v in enumerate(values):
            ax.annotate(format(v, fmt), (v, i), xytext=(4.3, 0),
                        textcoords="offset points", fontsize=9.4,
                        ha="left", va="center", color=INK)
    bottom.set_title("(c) 巡航区间内低压涡轮出口总温的分布", fontsize=10.4, pad=6)
    bins = np.arange(np.floor(min(early.min(), late.min())),
                     np.ceil(max(early.max(), late.max()))+1)
    for sample, name, colour, dash in (
        (early, "剩余寿命 ≥ 80 个循环", BLUE, "-"),
        (late, "剩余寿命 ≤ 20 个循环", BROWN, (0, (4, 2)))):
        counts, _ = np.histogram(sample, bins=bins, density=True)
        assert np.isclose(np.dot(counts, np.diff(bins)), 1) and counts.max() < .075
        bottom.stairs(counts, bins, baseline=None, color=colour, lw=1.0,
                      ls=dash, label=name)
        bottom.axvline(sample.mean(), color=colour, ls=":", lw=1.0, ymax=.82)
    bottom.set_xlabel("低压涡轮出口总温 T50 / °R", labelpad=2.2)
    bottom.set_ylabel("概率密度 / (°R)⁻¹", labelpad=2.1)
    bottom.set(ylim=(0, .079), xlim=(940, 1130))
    bottom.set_xticks(np.arange(950, 1126, 25))
    bottom.set_yticks([0, .02, .04, .06], ["0", "0.02", "0.04", "0.06"])
    bottom.tick_params(labelsize=9.4, pad=2)
    bottom.grid(axis="y")
    bottom.legend(loc="upper left", handlelength=2.2, handletextpad=.6, borderpad=.15)
    bottom.text(.022, .449, "竖虚线表示各组均值", fontsize=9.2,
                transform=bottom.transAxes, ha="left", va="center",
                bbox=dict(facecolor="white", edgecolor="none", pad=0))
    save(fig, "condition", directory)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=ROOT)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    style()
    correlation(args.source, args.output)
    condition(args.source, args.output)
