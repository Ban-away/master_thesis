# -*- coding: utf-8 -*-
"""新增数据效率与学习率鲁棒性图：统一字体、配色和13.5 cm矢量图幅。"""
from pathlib import Path
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator

HERE = Path(__file__).resolve().parent
STYLE = HERE.parent / "style_unified_2026-11-28"
sys.path.insert(0, str(STYLE))
from thesis_figure_style import MM, INK, TEAL, OCHRE, RED, LIGHT, PAPER, use_style

OUT = Path(os.environ.get("THESIS_FIGURE_DIR", str(HERE / "output")))
OUT.mkdir(parents=True, exist_ok=True)
use_style(9.2)


def finish_axes(ax):
    ax.grid(axis="y", color=LIGHT, lw=0.55, linestyle=":", zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=3, width=0.6, pad=3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def save(fig, stem):
    for suffix in ("pdf", "svg", "png"):
        kwargs = {"facecolor": PAPER}
        if suffix == "png":
            kwargs["dpi"] = 400
        fig.savefig(OUT / f"{stem}.{suffix}", **kwargs)
    plt.close(fig)
    print("saved", stem)


# 数据效率：数值与原图一致。
fig = plt.figure(figsize=(135 * MM, 70 * MM))
ax = fig.add_subplot(111)
w = np.array([300, 600, 1715])
ft = [0.877, 0.899, 0.922]
fz = [0.852, 0.862, 0.842]
rd = [0.717, 0.653, 0.675]
ax.plot(w, ft, "o-", color=TEAL, ms=5.0, lw=1.5, label="微调", mfc="white", mew=1.2)
ax.plot(w, fz, "s--", color=OCHRE, ms=4.7, lw=1.35, label="冻结", mfc="white", mew=1.1)
ax.plot(w, rd, "^:", color=RED, ms=5.0, lw=1.35, label="随机", mfc="white", mew=1.1)
for x, y in zip(w, ft):
    ax.text(x, y + 0.008, f"{y:.3f}", ha="center", va="bottom", fontsize=8.8, color=TEAL)
ax.set_xscale("log")
ax.set_xticks(w)
ax.set_xticklabels(["300", "600", "1715（C0）"])
ax.xaxis.set_minor_locator(NullLocator())
ax.set_xlim(260, 1950)
ax.set_ylim(0.59, 0.96)
ax.set_xlabel("训练窗预算")
ax.set_ylabel("综合得分（paper5_full）")
finish_axes(ax)
fig.legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, 0.99),
           handlelength=2.2, columnspacing=2.0)
fig.subplots_adjust(left=0.135, right=0.98, bottom=0.19, top=0.79)
save(fig, "fig-data-efficiency")

# 学习率鲁棒性：数值与收敛种子数均与原图一致，错开高学习率端的近重合标注。
fig = plt.figure(figsize=(135 * MM, 70 * MM))
ax = fig.add_subplot(111)
xs = np.arange(3)
ft = [0.912, 0.899, 0.889]
rd = [0.626, 0.515, 0.887]
rd_n = [2, 1, 3]
ax.plot(xs, ft, "o-", color=TEAL, ms=5.0, lw=1.5, label="微调", mfc="white", mew=1.2)
ax.plot(xs, rd, "^:", color=RED, ms=5.0, lw=1.35, label="随机", mfc="white", mew=1.1)
fz_ref = 0.8885
ax.axhline(fz_ref, color=OCHRE, ls="--", lw=1.35, label="冻结")
ax.text(0.0, fz_ref - 0.025, "冻结 0.889", ha="center", va="top", fontsize=8.5, color=OCHRE)
for x, y in zip(xs, ft):
    ax.text(x, y + 0.011, f"{y:.3f}", ha="center", va="bottom", fontsize=8.8, color=TEAL)
for x, y, n in zip(xs, rd, rd_n):
    ax.text(x, y - 0.018, f"{y:.3f}（{n}/3）", ha="center", va="top", fontsize=8.5, color=RED)
ax.set_xticks(xs)
ax.set_xticklabels([r"$10^{-3}$", r"$5\times10^{-4}$", r"$10^{-4}$"])
ax.set_xlim(-0.22, 2.22)
ax.set_ylim(0.44, 0.975)
ax.set_xlabel("编码器学习率")
ax.set_ylabel("综合得分（paper5，EP100）")
finish_axes(ax)
fig.legend(handles=[ax.lines[0], ax.lines[2], ax.lines[1]],
           loc="upper center", ncol=3, bbox_to_anchor=(0.5, 0.99),
           handlelength=2.2, columnspacing=2.0)
fig.subplots_adjust(left=0.15, right=0.98, bottom=0.19, top=0.79)
save(fig, "fig-lr-robustness")
