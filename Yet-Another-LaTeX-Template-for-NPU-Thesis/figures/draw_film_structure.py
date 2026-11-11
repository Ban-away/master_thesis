# -*- coding: utf-8 -*-
"""重绘工况条件化调制结构图：把平移参数由 β 改为 δ，与论文第 4 章符号一致。

原图见 ...\1-中期考核\图表\专业绘图\p02_工况条件化调制结构.png（该目录不修改）。
本脚本只渲染这一张，输出到论文 figures 目录。
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib import rcParams

WORK = os.path.dirname(os.path.abspath(__file__))
MM = 1 / 25.4
W_FIG = 182 * MM

TEAL = "#1f4b52"; OCHRE = "#a8763e"; GREY = "#9aa0a6"
EDGE = "#cfccc2"; SUB = "#6b6f68"; INK = "#22262a"
PAPER = "#ffffff"; TINT_TEAL = "#eef3f2"; TINT_OCHRE = "#faf3ea"; TINT_GREY = "#f4f3f0"

LINE_GAP = 3.25


def style(base=8.0):
    rcParams.update({
        "font.family": ["Times New Roman", "Microsoft YaHei", "SimHei", "DejaVu Sans"],
        "font.size": base, "axes.titlesize": base, "axes.labelsize": base,
        "xtick.labelsize": base - 0.9, "ytick.labelsize": base - 0.9,
        "legend.fontsize": base - 1,
        "axes.linewidth": 0.6, "lines.linewidth": 1.0,
        "grid.linewidth": 0.35, "grid.color": "#e2ded4",
        "xtick.major.width": 0.5, "ytick.major.width": 0.5,
        "xtick.major.size": 2.4, "ytick.major.size": 2.4,
        "xtick.direction": "in", "ytick.direction": "in",
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": INK, "axes.labelcolor": INK,
        "xtick.color": INK, "ytick.color": INK, "text.color": INK,
        "legend.frameon": False, "legend.handlelength": 1.2,
        "figure.facecolor": PAPER, "axes.facecolor": PAPER, "savefig.facecolor": PAPER,
        "figure.dpi": 150, "savefig.dpi": 320,
        "savefig.bbox": "tight", "savefig.pad_inches": 0.04,
        "axes.unicode_minus": False, "mathtext.fontset": "dejavusans",
    })


def save(fig, name):
    fig.savefig(os.path.join(WORK, name), facecolor=PAPER)
    plt.close(fig)
    print("  ->", name)


def h_for(n, formula=False, extra=0.0):
    return 4.2 + n * LINE_GAP + (4.6 if formula else 0.0) + extra


def card(ax, x, y, w, h, title, lines=(), formula=None, edge=EDGE, lw=0.75,
         tsize=7.3, lsize=6.3, num=None, tint=None):
    for s in lines:
        assert "$" not in s, "卡片内勿混排 LaTeX：" + s
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0,rounding_size=%.3f" % (min(w, h) * 0.06),
                                facecolor=(tint or PAPER), edgecolor=edge, linewidth=lw, zorder=2))
    if num is not None:
        ax.text(x + w * 0.05, y + h - 0.9, num, fontsize=lsize + 0.6, color=edge,
                ha="left", va="top", zorder=3)
    ty = y + h - 1.6
    ax.text(x + w * 0.5, ty, title, fontsize=tsize, color=INK, ha="center", va="top", zorder=3)
    ly = ty - 3.3
    for s in lines:
        ax.text(x + w * 0.5, ly, s, fontsize=lsize, color=SUB, ha="center", va="top", zorder=3)
        ly -= LINE_GAP
    if formula:
        ax.text(x + w * 0.5, y + 2.3, formula, fontsize=lsize - 0.3, color=INK,
                ha="center", va="center", zorder=3)


def flow(ax, p1, p2, color=INK, lw=0.7, ls="-", rad=0.0, head=4.4):
    ax.add_patch(FancyArrowPatch(p1, p2,
                                 arrowstyle="-|>,head_length=%.1f,head_width=%.1f" % (head, head * 0.5),
                                 connectionstyle="arc3,rad=%.3f" % rad, linestyle=ls,
                                 color=color, linewidth=lw, zorder=4))


def layer_tag(ax, x0, x1, name, sub=None, y=100.0, color=TEAL, fs=7.1, subs=5.9):
    ax.text((x0 + x1) / 2, y, name, fontsize=fs, color=color, ha="center", va="bottom", zorder=5)
    if sub:
        ax.text((x0 + x1) / 2, y - 2.2, sub, fontsize=subs, color=GREY, ha="center", va="bottom", zorder=5)
    ax.plot([x0, x1], [y - 4.2, y - 4.2], color=EDGE, lw=0.6, zorder=1, solid_capstyle="butt")


def fig_film():
    fig = plt.figure(figsize=(W_FIG, 104 * MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 100); ax.set_ylim(0, 76); ax.axis("off")

    layer_tag(ax, 1.5, 65.0, "CONDITIONAL PATH", sub="工况支路：由操作条件生成调制参数",
              y=73.5, color=OCHRE)

    Hb = h_for(2, formula=True)
    yb = 55.0
    card(ax, 1.5, yb, 19.5, Hb, "工况向量",
         ["4 维操作条件", "训练集统计标准化"],
         formula=r"$c\in\mathbb{R}^{4}$", edge=OCHRE, lw=0.9, num="①", tint=TINT_OCHRE)
    card(ax, 23.5, yb, 19.5, Hb, "线性嵌入",
         ["4 维 → 64 维", "与主模型联合训练"],
         formula=r"$\mathbb{R}^{4}\rightarrow\mathbb{R}^{64}$", edge=OCHRE, lw=0.9, num="②", tint=TINT_OCHRE)
    card(ax, 45.5, yb, 19.5, Hb, "调制参数",
         ["缩放与平移两支路", "与隐变量逐维对应"],
         formula=r"$\gamma,\ \delta\in\mathbb{R}^{64}$", edge=OCHRE, lw=0.9, num="③", tint=TINT_OCHRE)
    flow(ax, (21.2, yb + Hb * 0.5), (23.3, yb + Hb * 0.5))
    flow(ax, (43.2, yb + Hb * 0.5), (45.3, yb + Hb * 0.5))

    layer_tag(ax, 1.5, 65.0, "LATENT PATH", sub="隐变量支路：编码 → 变分 → 条件化重构",
              y=44.0, color=TEAL)

    yl = 25.5
    card(ax, 1.5, yl, 19.5, Hb, "编码表征",
         ["平均池化后"],
         formula=r"$h\in\mathbb{R}^{B\times(14\cdot D_M)}$", edge=TEAL, lw=0.9, num="Ⅰ")
    card(ax, 23.5, yl, 19.5, Hb, "变分头",
         ["输出均值与对数方差"],
         formula=r"$\mu,\ \log\sigma^{2}\in\mathbb{R}^{64}$", edge=TEAL, lw=0.9, num="Ⅱ")
    card(ax, 45.5, yl, 19.5, Hb, "重参数化",
         ["梯度可回传，与先验解耦"],
         formula=r"$z=\mu+\sigma\odot\varepsilon$", edge=TEAL, lw=0.9, num="Ⅲ")
    flow(ax, (21.2, yl + Hb * 0.5), (23.3, yl + Hb * 0.5))
    flow(ax, (43.2, yl + Hb * 0.5), (45.3, yl + Hb * 0.5))

    big = FancyBboxPatch((68.5, 22.0), 30.0, 45.0,
                         boxstyle="round,pad=0,rounding_size=0.6",
                         facecolor=TINT_TEAL, edgecolor=TEAL, linewidth=1.1, zorder=2)
    ax.add_patch(big)
    ax.text(83.5, 64.6, "④  逐维仿射调制与重构", fontsize=7.2, color=INK, ha="center", va="top", zorder=3)
    ax.plot([70.0, 97.0], [61.6, 61.6], color=EDGE, lw=0.5, zorder=3)
    ax.text(83.5, 59.6, "缩放调节基准尺度，平移调节基准水平", fontsize=6.2, color=SUB,
            ha="center", va="top", zorder=3)
    ax.text(83.5, 56.3, "缩放取 1+γ，γ=0 时退化为恒等", fontsize=6.2, color=SUB,
            ha="center", va="top", zorder=3)
    ax.text(83.5, 51.8, r"$z'=z\odot(1+\gamma)+\delta$", fontsize=7.4, color=INK,
            ha="center", va="center", zorder=3)
    ax.plot([70.0, 97.0], [47.6, 47.6], color=EDGE, lw=0.5, zorder=3)
    ax.text(83.5, 45.4, "解码器重构原始窗口，与输入同形状", fontsize=6.2, color=SUB,
            ha="center", va="top", zorder=3)
    ax.text(83.5, 40.4, r"$\hat{X}=\mathrm{Dec}(z'),\ \ \hat{X}\in\mathbb{R}^{B\times14\times W}$",
            fontsize=7.2, color=INK, ha="center", va="center", zorder=3)
    ax.plot([70.0, 97.0], [35.4, 35.4], color=EDGE, lw=0.5, zorder=3)
    ax.text(83.5, 33.4, "两条输入：隐变量（下）与调制参数（上）", fontsize=6.0, color=GREY,
            ha="center", va="top", zorder=3)
    ax.text(83.5, 30.0, "输出与输入逐元素比对即得重构误差", fontsize=6.0, color=GREY,
            ha="center", va="top", zorder=3)

    flow(ax, (65.2, yb + 4.2), (72.0, 63.5), color=OCHRE, ls=(0, (2.4, 1.5)), rad=0.06, lw=0.75)
    flow(ax, (65.2, yl + Hb * 0.55), (72.0, 34.0), color=INK, rad=-0.04, lw=0.75)

    ax.add_patch(FancyBboxPatch((1.5, 1.6), 62.0, 15.0, boxstyle="round,pad=0,rounding_size=0.4",
                                facecolor=TINT_GREY, edgecolor=EDGE, lw=0.55, zorder=2))
    ax.text(3.2, 15.2, "为什么作用在隐空间，而不是输入侧或骨干表征", fontsize=6.5, color=TEAL,
            ha="left", va="top", zorder=3)
    ax.text(3.2, 11.8,
            "① 隐空间仅 64 维，调制网络只引入 O(L) 量级参数，不显著扩大模型容量；\n"
            "② 工况不进入时序编码器的上下文，避免污染通道动态模式的表征学习；\n"
            "③ 作用在重参数化之后，与变分正则解耦，不改变隐空间先验约束。",
            fontsize=6.1, color=SUB, ha="left", va="top", zorder=3, linespacing=1.75)

    ax.text(66.5, 14.0, "γ = 0 且 δ = 0 时", fontsize=6.2, color=GREY, ha="left", va="top", zorder=3)
    ax.text(66.5, 11.2, "调制退化为恒等映射", fontsize=6.2, color=GREY, ha="left", va="top", zorder=3)
    ax.text(66.5, 8.4, "对应消融配置 noFiLM", fontsize=6.2, color=GREY, ha="left", va="top", zorder=3)

    save(fig, "fig-film-structure.png")


if __name__ == "__main__":
    style()
    fig_film()
