# -*- coding: utf-8 -*-
"""图 5-8：四台机组早/晚段划分。

样式与图 5-7（fig-n01-evidence）对齐：同一画布比例、字体字号、配色、细线原始分数与
121 窗滚动中位数粗线。现有实验数据、阶段定义、阈值口径和越线率标签保持不变。
"""
import os
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

HERE = Path(__file__).resolve().parent
DATA_DIR = Path(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\03_实验数据")
DATA = DATA_DIR / "attn_eval_data.npz"
DPI = 300

INK = "#1F4B52"
OCHRE = "#A8763E"
RED = "#A8382C"
HEALTH_FILL = "#DCE5E9"
EARLY_FILL = "#F1E6D7"
LATE_FILL = "#D9B48E"
BOX = dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.86)

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.size"] = 9.6
plt.rcParams["pdf.fonttype"] = 42
plt.rcParams["ps.fonttype"] = 42
plt.rcParams["svg.fonttype"] = "none"

z = np.load(DATA, allow_pickle=False)
S = z["test_scores_max"].astype(float)
Y = z["test_y"].astype(bool)
YL = z["test_yl"].astype(bool)
U = z["test_units"]
threshold = float(np.percentile(z["val_scores_max"].astype(float), 99))
units = [11, 14, 15, 20]


def rolling_median(values, k=121):
    n = len(values)
    half = k // 2
    return np.array([
        np.median(values[max(0, i - half):min(n, i + half + 1)])
        for i in range(n)
    ])


fig, axes = plt.subplots(4, 1, figsize=(7.0, 6.6), sharex=False)

for index, (ax, unit) in enumerate(zip(axes, units)):
    mask = U == unit
    scores = S[mask]
    degradation = Y[mask]
    late_mask = YL[mask]
    n = len(scores)
    progress = np.arange(n) / n * 100.0

    onset = int(np.argmax(degradation))
    late = int(np.argmax(late_mask))
    onset_pct = onset / n * 100.0
    late_pct = late / n * 100.0
    early_mask = degradation & ~late_mask
    early_rate = float((scores[early_mask] >= threshold).mean()) if early_mask.any() else 0.0
    late_rate = float((scores[late_mask] >= threshold).mean()) if late_mask.any() else 0.0

    ax.axvspan(0, onset_pct, color=HEALTH_FILL, lw=0, alpha=0.55)
    ax.axvspan(onset_pct, late_pct, color=EARLY_FILL, lw=0, alpha=0.55)
    ax.axvspan(late_pct, 100, color=LATE_FILL, lw=0, alpha=0.45)

    pos = scores > 0
    raw_log = np.log10(np.where(pos, scores, np.nan))
    median = rolling_median(scores)
    med_log = np.log10(np.where(median > 0, median, np.nan))

    ax.plot(progress, raw_log, color=INK, lw=0.45, alpha=0.30)
    ax.plot(progress, med_log, color=INK, lw=1.0)

    ax.axhline(np.log10(threshold), color=OCHRE, ls="--", lw=0.9)
    ax.axvline(onset_pct, color="#3A3A3A", ls="-", lw=0.9)
    ax.axvline(late_pct, color=RED, ls=":", lw=1.2)

    lo = np.nanmin(raw_log)
    hi = np.nanmax(raw_log)
    lo = min(lo, np.log10(threshold)) - 0.45
    hi = max(hi, np.log10(threshold)) + 0.35
    ax.set_ylim(lo, hi)

    label = (
        f"u{unit}　退化/晚段起点 {onset_pct:.1f}% / {late_pct:.1f}%\n"
        f"早期/晚期越线率 {early_rate:.0%} / {late_rate:.0%}"
    )
    ax.text(0.012, 0.93, label, transform=ax.transAxes, ha="left", va="top",
            fontsize=9.3, color="#333333", bbox=BOX, zorder=6, linespacing=1.6)

    ax.set_ylabel("log$_{10}$ 分数", fontsize=9.1)
    ax.tick_params(labelsize=8.6, length=2.4)
    ax.set_xlim(0, 100)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.grid(axis="y", color="#E5E5E5", lw=0.5)
    if index < len(axes) - 1:
        ax.tick_params(labelbottom=False)

axes[-1].set_xlabel("归一化寿命 / %", fontsize=9.3)

handles = [
    Patch(facecolor=HEALTH_FILL, label="健康段"),
    Patch(facecolor=EARLY_FILL, label="早期退化"),
    Patch(facecolor=LATE_FILL, label="晚期退化"),
    plt.Line2D([], [], color="#3A3A3A", lw=0.9, label="退化起点"),
    plt.Line2D([], [], color=RED, ls=":", lw=1.2, label="晚段起点"),
    plt.Line2D([], [], color=OCHRE, ls="--", lw=0.9,
               label=f"全局 $P_{{99}}$ 阈值（{threshold:.4f}）"),
]
fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False,
           fontsize=8.8, bbox_to_anchor=(0.5, -0.008),
           handlelength=1.6, columnspacing=1.2)
fig.subplots_adjust(left=0.085, right=0.985, top=0.985, bottom=0.155, hspace=0.16)

for suffix in ("pdf", "png", "svg"):
    target = HERE / f"fig-detection-timeline.{suffix}"
    fig.savefig(target, dpi=DPI, facecolor="white",
                bbox_inches="tight", pad_inches=0.04)
    print("saved", target)
plt.close(fig)
