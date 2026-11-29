# -*- coding: utf-8 -*-
"""图 5-15：四台机组早/晚段划分；保持原始分数与阶段定义不变。"""
import glob
import os
from pathlib import Path
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

HERE = Path(__file__).resolve().parent
STYLE_DIR = HERE / "style_unified_2026-11-28"
sys.path.insert(0, str(STYLE_DIR))
from thesis_figure_style import TEAL, OCHRE, RED, LIGHT, PAPER, use_style

OUT = Path(os.environ.get("THESIS_FIGURE_DIR", str(HERE)))
OUT.mkdir(parents=True, exist_ok=True)
DPI = 400
C_ONSET = "#4A7A4A"
C_HEALTH = "#E8F0E8"
C_EARLY = "#FFF3CD"
C_LATE = "#F8D7DA"

ROOT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文"
DATA = [
    x for x in glob.glob(os.path.join(ROOT, "**", "attn_eval_data.npz"), recursive=True)
    if "site-packages" not in x
][0]


def finish_axes(ax):
    ax.grid(axis="y", color=LIGHT, lw=0.55, linestyle=":", zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=3, width=0.6, pad=3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def main():
    data = np.load(DATA, allow_pickle=True)
    val_scores = data["val_scores_max"]
    test_scores = data["test_scores_max"]
    test_y = data["test_y"]
    test_yl = data["test_yl"]
    test_units = data["test_units"]
    threshold = np.percentile(val_scores, 99)

    use_style(9.2)
    units = [11, 14, 15, 20]
    fig, axes = plt.subplots(
        4, 1, sharex=True, figsize=(13.5 / 2.54, 12.2 / 2.54), dpi=DPI
    )
    fig.patch.set_facecolor(PAPER)

    for index, (ax, unit) in enumerate(zip(axes, units)):
        mask = test_units == unit
        scores = test_scores[mask]
        degradation = test_y[mask].astype(bool)
        late_mask = test_yl[mask].astype(bool)
        count = len(scores)
        progress = np.arange(count) / count * 100
        early_mask = degradation & ~late_mask
        onset = int(np.argmax(degradation))
        late = int(np.argmax(late_mask))
        onset_pct = onset / count * 100
        late_pct = late / count * 100
        upper = scores.max() * 1.8

        # 三段底色只表示既有健康/早期/晚段定义，不改变逐窗分数。
        ax.axvspan(0, onset_pct, color=C_HEALTH, alpha=0.60, zorder=0)
        ax.axvspan(onset_pct, late_pct, color=C_EARLY, alpha=0.75, zorder=0)
        ax.axvspan(late_pct, 100, color=C_LATE, alpha=0.75, zorder=0)
        ax.plot(progress, np.maximum(scores, 1e-5), color=TEAL, lw=0.65, zorder=3)
        ax.axhline(threshold, color=OCHRE, ls="--", lw=1.2, zorder=4)
        ax.axvline(onset_pct, color=C_ONSET, ls=":", lw=1.2, zorder=5)
        ax.axvline(late_pct, color=RED, ls=":", lw=1.2, zorder=5)

        # 百分比集中放入子图标题，避免任何说明文字覆盖分数曲线。
        early_rate = (scores[early_mask] >= threshold).mean() if early_mask.any() else 0
        late_rate = (scores[late_mask] >= threshold).mean() if late_mask.any() else 0
        ax.set_title(
            f"机组 {unit}　退化/晚段起点 {onset_pct:.0f}% / {late_pct:.0f}%　"
            f"早期/晚期越线率 {early_rate:.0%} / {late_rate:.0%}",
            loc="left", fontsize=9.2, color="#333333", pad=3,
        )
        ax.set_yscale("log")
        ax.set_xlim(0, 100)
        ax.set_ylim(1e-4, upper)
        ax.set_ylabel("")
        finish_axes(ax)
        if index < len(axes) - 1:
            ax.tick_params(labelbottom=False)

    axes[-1].set_xlabel("全寿命进度（%）")
    fig.text(0.025, 0.55, "异常分数", rotation=90, ha="center", va="center", fontsize=9.2)
    handles = [
        Patch(color=C_HEALTH, label="健康段"),
        plt.Line2D([], [], color=OCHRE, ls="--", lw=1.2,
                   label=f"$P_{{99}}$ 阈值={threshold:.4f}"),
        Patch(color=C_EARLY, label="早期退化"),
        plt.Line2D([], [], color=C_ONSET, ls=":", lw=1.2, label="退化起点"),
        Patch(color=C_LATE, label="晚期退化"),
        plt.Line2D([], [], color=RED, ls=":", lw=1.2, label="晚段起点"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=3,
               bbox_to_anchor=(0.5, 0.012), handlelength=2.0, columnspacing=1.8)
    fig.subplots_adjust(left=0.115, right=0.965, bottom=0.19, top=0.94, hspace=0.55)

    for suffix in ("pdf", "png"):
        target = OUT / f"fig-detection-timeline.{suffix}"
        fig.savefig(target, dpi=DPI, facecolor=PAPER)
        print("saved", target)
    plt.close(fig)


if __name__ == "__main__":
    main()
