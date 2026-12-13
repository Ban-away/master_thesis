"""Chronos-FRD framework figure with explicit conditioning and evaluation paths."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

OUT = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "mathtext.fontset": "dejavusans",
    "pdf.fonttype": 42,
})
C = {
    "ink": "#27333B", "muted": "#61717D", "line": "#64737D",
    "input": "#3F7D74", "encode": "#315F86", "latent": "#647B8D",
    "condition": "#A36B16", "error": "#A84444", "alarm": "#873535",
    "train": "#5C6670", "paper": "#FFFFFF", "soft": "#F6F8F9",
}
fig = plt.figure(figsize=(8.25, 7.05), dpi=300)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
fig.patch.set_facecolor(C["paper"])


def box(x, y, w, h, color, fill="#FFFFFF", lw=1.15, dashed=False, radius=0.009):
    p = FancyBboxPatch((x, y), w, h,
                       boxstyle=f"round,pad=0,rounding_size={radius}",
                       ec=color, fc=fill, lw=lw,
                       ls=(0, (4, 2)) if dashed else "-", zorder=2)
    ax.add_patch(p)
    return p


def text(x, y, s, size=8.3, color=None, bold=False, ha="center"):
    return ax.text(x, y, s, ha=ha, va="center", fontsize=size,
                   color=color or C["ink"], fontweight="bold" if bold else "normal",
                   zorder=6)


def arrow(x1, y1, x2, y2, color=None, lw=1.15, dashed=False):
    p = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                        mutation_scale=10, color=color or C["line"], lw=lw,
                        ls=(0, (4, 2)) if dashed else "-", zorder=5,
                        shrinkA=1, shrinkB=1)
    ax.add_patch(p)
    return p


def title_band(x, y, w, label, color):
    box(x, y, w, 0.029, color, color, lw=0, radius=0.004)
    text(x + w / 2, y + 0.0145, label, 7.9, "white", True)


text(0.5, 0.974, "Chronos-FRD 检测框架：主数据流与条件支路", 11.2, bold=True)

# (a) Main data flow
box(0.032, 0.420, 0.440, 0.522, C["line"], "#FAFCFC", dashed=True)
title_band(0.040, 0.916, 0.424, "(a) 检测框架总览", C["encode"])
text(0.252, 0.895, "训练与推理共用前向通路；阈值在部署前标定", 7.0, C["muted"])

# Input window with a compact waveform sketch
box(0.076, 0.786, 0.352, 0.090, C["line"], "#FFFFFF", dashed=True)
rng = np.random.default_rng(4)
t = np.linspace(0, 1, 80)
for j, color in enumerate([C["input"], C["encode"], C["condition"], C["latent"]]):
    y = 0.842 + (j - 1.5) * 0.009 + 0.004 * np.sin(2 * np.pi * (t * (1.4 + j * .18) + j * .2))
    y += rng.normal(0, 0.0011, len(t))
    ax.plot(0.122 + t * 0.254, y, color=color, lw=0.7, zorder=3)
text(0.252, 0.803, "原始输入窗口 $X$（多通道时序）", 8.3, bold=True)

box(0.105, 0.689, 0.294, 0.065, C["input"], "#F0F7F5")
text(0.252, 0.733, "全局统计标准化", 8.4, C["input"], True)
text(0.252, 0.708, "编码器内恒等归一化", 7.4)
arrow(0.252, 0.786, 0.252, 0.754, C["input"])

box(0.105, 0.586, 0.294, 0.068, C["encode"], "#F1F5F9")
text(0.252, 0.634, "Chronos-2 编码器", 8.6, C["encode"], True)
text(0.252, 0.608, "预训练初始化 · 全解冻微调", 7.1)
arrow(0.252, 0.689, 0.252, 0.654, C["encode"])

# Channel representation blocks
for j in range(14):
    box(0.121 + j * 0.0185, 0.536, 0.016, 0.017, C["encode"], C["input"] if j < 5 else "#79A29B", lw=0, radius=0.001)
text(0.252, 0.518, "通道级表征 $h$（变量为 token，时间为特征）", 7.2, C["muted"])
arrow(0.252, 0.586, 0.252, 0.554, C["encode"])

box(0.076, 0.451, 0.352, 0.045, C["condition"], "#FCF7ED")
text(0.252, 0.4735, "变分隐空间 $z$ 与工况调制 $z'$", 8.1, C["condition"], True)
arrow(0.252, 0.536, 0.252, 0.496, C["latent"])
text(0.252, 0.435, "局部结构见图 (b)", 6.9, C["muted"])

# Right: expanded latent space
box(0.510, 0.420, 0.458, 0.522, C["line"], "#FAFBFC", dashed=True)
title_band(0.518, 0.916, 0.442, "(b) 变分隐空间与工况调制（局部展开）", C["latent"])
text(0.739, 0.895, "工况不进入时序编码器，仅调制隐变量", 7.0, C["muted"])

for j in range(12):
    box(0.593 + j * 0.0225, 0.836, 0.019, 0.017, C["latent"], "#91A7B5", lw=0, radius=0.001)
text(0.739, 0.813, "通道级表征 $h$", 7.6, C["muted"])
arrow(0.739, 0.836, 0.739, 0.786, C["latent"])

box(0.575, 0.725, 0.135, 0.051, C["encode"], "#F1F5F9")
box(0.768, 0.725, 0.135, 0.051, C["encode"], "#F1F5F9")
text(0.6425, 0.7505, r"均值 $\mu$", 8.0, bold=True)
text(0.8355, 0.7505, r"$\log\sigma^2$", 8.0, bold=True)
arrow(0.739, 0.786, 0.6425, 0.776, C["encode"])
arrow(0.739, 0.786, 0.8355, 0.776, C["encode"])

sample = Circle((0.739, 0.665), 0.026, ec=C["latent"], fc="white", lw=1.2, zorder=3)
ax.add_patch(sample)
text(0.739, 0.665, r"$z$", 9.0, C["latent"], True)
text(0.589, 0.665, r"$\varepsilon\sim N(0,I)$", 7.4, C["muted"])
text(0.657, 0.646, "重参数化采样", 7.0, C["muted"])
arrow(0.6425, 0.725, 0.720, 0.687, C["latent"])
arrow(0.8355, 0.725, 0.758, 0.687, C["latent"])

for j in range(12):
    box(0.593 + j * 0.0225, 0.603, 0.019, 0.017, C["latent"], "#7892A4", lw=0, radius=0.001)
text(0.739, 0.584, r"隐变量 $z=\mu+\sigma\odot\varepsilon$", 7.4, C["muted"])
arrow(0.739, 0.639, 0.739, 0.621, C["latent"])

# FiLM and explicit condition arrow
film = Circle((0.739, 0.532), 0.036, ec=C["condition"], fc="#FCF7ED", lw=1.25, zorder=3)
ax.add_patch(film)
text(0.739, 0.532, "FiLM", 7.5, C["condition"], True)
arrow(0.739, 0.603, 0.739, 0.569, C["latent"])
box(0.840, 0.510, 0.098, 0.046, C["condition"], "#FCF7ED")
text(0.889, 0.533, "线性层", 7.5, C["condition"], True)
box(0.840, 0.459, 0.098, 0.034, C["condition"], "#FCF7ED")
text(0.889, 0.476, "工况 $c$", 7.7, C["condition"], True)
arrow(0.889, 0.493, 0.889, 0.510, C["condition"])
arrow(0.840, 0.533, 0.776, 0.533, C["condition"])
text(0.809, 0.551, r"$\gamma,\delta$", 7.4, C["condition"], True)
text(0.739, 0.478, r"$z'=z\odot(1+\gamma)+\delta$", 8.2, C["condition"], True)
arrow(0.739, 0.496, 0.739, 0.490, C["condition"])
for j in range(12):
    box(0.593 + j * 0.0225, 0.443, 0.019, 0.014, C["latent"], "#7892A4", lw=0, radius=0.001)

# Bottom decoder, reconstruction and decision
box(0.563, 0.323, 0.148, 0.052, C["encode"], "#F1F5F9")
text(0.637, 0.349, "解码器", 8.3, C["encode"], True)
arrow(0.739, 0.420, 0.637, 0.375, C["latent"])
text(0.687, 0.391, r"$z'$", 7.5, C["latent"], True)

box(0.745, 0.305, 0.200, 0.088, C["line"], "#FFFFFF", dashed=True)
for j, color in enumerate([C["input"], C["encode"], C["condition"], C["latent"]]):
    y = 0.359 + (j - 1.5) * 0.009 + 0.004 * np.sin(2 * np.pi * (t * (1.4 + j * .18) + j * .2 + .04))
    ax.plot(0.765 + t * 0.160, y, color=color, lw=0.7, zorder=3)
text(0.845, 0.320, r"重构窗口 $\hat X$", 7.8, bold=True)
arrow(0.711, 0.349, 0.745, 0.349, C["encode"])

box(0.055, 0.265, 0.386, 0.092, C["error"], "#FCF3F3")
text(0.248, 0.335, "逐元素重构误差", 8.3, C["error"], True)
text(0.248, 0.305, r"$e_{t,i}=(x_{t,i}-\hat{x}_{t,i})^2$", 8.0)
text(0.248, 0.279, r"$s_w=\max_i\left(\frac{1}{W}\sum_{t=1}^{W}e_{t,i}\right)$", 8.0)
arrow(0.745, 0.315, 0.441, 0.315, C["error"])
text(0.585, 0.294, r"$X,\hat X$", 7.3, C["error"])
# Input also contributes to the error
ax.plot([0.076, 0.048, 0.048, 0.055], [0.820, 0.820, 0.311, 0.311], color=C["line"], lw=1.0, zorder=1)
arrow(0.048, 0.311, 0.055, 0.311, C["line"])

box(0.055, 0.143, 0.386, 0.087, C["alarm"], "#FBF2F2")
text(0.248, 0.209, "阈值判定与连续越线确认", 8.2, C["alarm"], True)
text(0.248, 0.180, r"$\tau=P_{99}(s_{\mathrm{val}})$，连续 $k=3$ 窗越线", 7.6)
text(0.248, 0.155, "阈值仅由健康验证集标定", 7.0, C["muted"])
arrow(0.248, 0.265, 0.248, 0.230, C["error"])
arrow(0.248, 0.143, 0.248, 0.108, C["alarm"])
text(0.248, 0.085, "告 警", 10.0, C["alarm"], True)

# Training-only branch, visually distinct from condition branch
box(0.510, 0.143, 0.435, 0.092, C["train"], "#F5F6F7", dashed=True)
text(0.7275, 0.213, "训练阶段：健康窗口端到端优化", 8.0, C["train"], True)
text(0.7275, 0.182, r"$L=L_{\mathrm{MAE}}+\beta D_{\mathrm{KL}},\quad \beta=10^{-3}$", 7.8)
text(0.7275, 0.155, "仅用于参数更新，不属于测试阶段判据", 7.0, C["muted"])
arrow(0.563, 0.235, 0.563, 0.323, C["train"], dashed=True)
text(0.550, 0.274, "反向传播", 6.8, C["train"])

# Legend and protocol note
ax.plot([0.055, 0.945], [0.050, 0.050], color="#D8DEE2", lw=0.8)
text(0.055, 0.028, "实线：前向数据流    虚线：训练或结构说明    金色：工况支路    红色：误差与告警", 6.8, C["muted"], ha="left")

fig.savefig(OUT / "fig-framework-arch.pdf", bbox_inches="tight", pad_inches=0.035, facecolor="white")
fig.savefig(OUT / "fig-framework-arch.png", dpi=300, bbox_inches="tight", pad_inches=0.035, facecolor="white")
print(OUT / "fig-framework-arch.pdf")
