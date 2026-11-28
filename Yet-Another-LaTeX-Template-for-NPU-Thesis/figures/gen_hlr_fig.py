# -*- coding: utf-8 -*-
"""图 5-7：三态检测头学习率鲁棒性；保持实验数据不变，消除标注重叠。"""
import os
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIGDIR = Path(os.environ.get(
    "THESIS_FIGURE_DIR",
    r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures",
))
FIGDIR.mkdir(parents=True, exist_ok=True)
DPI = 400
FIG_WIDTH_CM = 13.5
FIG_HEIGHT_CM = 9.0
BASE_SIZE = 9.2
ANNOTATION_SIZE = 8.8

STYLE_DIR = Path(__file__).resolve().parent / "style_unified_2026-11-28"
sys.path.insert(0, str(STYLE_DIR))
from thesis_figure_style import TEAL, OCHRE, RED, LIGHT, PAPER, use_style

C_FT, C_FZ, C_RD = TEAL, OCHRE, RED


def style(ax):
    """与图 5-5 的 finish_axes 使用相同网格、刻度和脊柱。"""
    ax.grid(axis="y", color=LIGHT, lw=0.55, linestyle=":", zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=3, width=0.6, pad=3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def add_label(ax, x, y, n, color, offset, ha="center", va="bottom"):
    """offset 使用点单位，避免不同图幅下标注间距发生变化。"""
    return ax.annotate(
        f"{y:.3f}（{n}/3）", (x, y), xytext=offset,
        textcoords="offset points", ha=ha, va=va,
        fontsize=ANNOTATION_SIZE, color=color, annotation_clip=False,
    )


def main():
    # 直接复用图 5-5 的共享样式：微软雅黑、坐标 9.2 pt、刻度 8.5 pt、图例 8.4 pt。
    use_style(BASE_SIZE)
    # 保留已确认的 13.5 cm × 9.0 cm 图幅，仅统一图内样式。
    fig = plt.figure(figsize=(FIG_WIDTH_CM / 2.54, FIG_HEIGHT_CM / 2.54), dpi=DPI)
    fig.patch.set_facecolor(PAPER)
    ax = fig.add_axes([0.13, 0.15, 0.82, 0.72])

    xs = np.arange(3)
    ft = [0.8940, 0.8539, 0.8520]
    ft_n = [3, 3, 2]
    rd = [0.8849, 0.8669, 0.7935]
    rd_n = [3, 3, 1]
    fz = [0.8938, 0.8885, 0.8961]
    fz_n = [3, 3, 3]

    line_ft, = ax.plot(xs, ft, "o-", color=C_FT, ms=5.0, lw=1.5,
                       label="微调", mfc="white", mew=1.2, zorder=4)
    line_rd, = ax.plot(xs, rd, "^:", color=C_RD, ms=5.0, lw=1.35,
                       label="随机", mfc="white", mew=1.1, zorder=3)
    line_fz, = ax.plot(xs, fz, "s--", color=C_FZ, ms=4.7, lw=1.35,
                       label="冻结", mfc="white", mew=1.1, zorder=3)

    # 第一档微调与冻结数值几乎相同，分成上下两层；从头置于点下方。
    # 第二档微调置于左下、从头置于右侧，避免三组文字堆叠或压线。
    ft_offsets = [(0, 32), (-23, -20), (0, 12)]
    ft_align = [("center", "bottom"), ("right", "top"), ("center", "bottom")]
    rd_offsets = [(0, -20), (23, 2), (0, -20)]
    rd_align = [("center", "top"), ("left", "bottom"), ("center", "top")]
    fz_offsets = [(0, 11), (0, 12), (0, 12)]

    labels = []
    for x, y, n, offset, (ha, va) in zip(xs, ft, ft_n, ft_offsets, ft_align):
        labels.append(add_label(ax, x, y, n, C_FT, offset, ha, va))
    for x, y, n, offset, (ha, va) in zip(xs, rd, rd_n, rd_offsets, rd_align):
        labels.append(add_label(ax, x, y, n, C_RD, offset, ha, va))
    for x, y, n, offset in zip(xs, fz, fz_n, fz_offsets):
        labels.append(add_label(ax, x, y, n, C_FZ, offset))

    ax.set_xticks(xs)
    ax.set_xticklabels([r"$10^{-3}$", r"$5\times10^{-3}$", r"$10^{-2}$"])
    ax.set_xlabel("检测头学习率")
    ax.set_ylabel("综合得分（EP100）")
    ax.set_xlim(-0.28, 2.28)
    ax.set_ylim(0.74, 0.965)
    ax.set_yticks([0.75, 0.80, 0.85, 0.90, 0.95])
    fig.legend(handles=[line_ft, line_fz, line_rd],
               loc="upper center", ncol=3, bbox_to_anchor=(0.5, 0.985),
               handlelength=2.2, columnspacing=2.0)
    style(ax)

    # 保存前检查数值标注之间是否存在重叠，避免回归。
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    boxes = [label.get_window_extent(renderer=renderer) for label in labels]
    for i, box in enumerate(boxes):
        for j in range(i + 1, len(boxes)):
            other = boxes[j]
            if box.overlaps(other):
                raise RuntimeError(f"数值标注重叠：{labels[i].get_text()} / {labels[j].get_text()}")

    for suffix in ("pdf", "png"):
        target = FIGDIR / f"fig-hlr-threestate.{suffix}"
        # 不使用 tight 裁剪，确保 PDF/PNG 的实际画布严格为 13.5 cm × 9.0 cm。
        fig.savefig(target, dpi=DPI, facecolor="white")
        print(f"saved {target}")
    plt.close(fig)


if __name__ == "__main__":
    main()
