"""图 3-1：Chronos-FRD 检测框架总体架构（v5，终版）。
关键修正：画布按版面最终宽度 5.9 in 设计（0.98\\textwidth），字号即为 PDF 中实际字号，
不再因缩放而变小；五个模块等距排布，箭头有独立通道，框内文字全部居中且不触框线。
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["mathtext.fontset"] = "dejavusans"
plt.rcParams["axes.unicode_minus"] = False

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig-framework-arch.png")

C_IN = "#3B6DA8"
C_MID = "#1F7A5C"
C_OUT = "#B23A48"
C_OR = "#C98A00"
FS_TITLE, FS_BAND, FS_BOX, FS_BODY, FS_NOTE = 10.5, 8.4, 8.8, 7.8, 7.4

fig = plt.figure(figsize=(5.9, 3.95), dpi=300)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")


def rbox(x, y, w, h, ec, fc, lw=1.2, ls="-", r=0.008):
    ax.add_patch(patches.FancyBboxPatch(
        (x, y), w, h, boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=r),
        ec=ec, fc=fc, lw=lw, ls=ls, zorder=2))


def band(x, y, w, h, fc, text, fs=FS_BAND):
    ax.add_patch(patches.FancyBboxPatch(
        (x, y), w, h, boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=0.006),
        ec="none", fc=fc, zorder=4))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color="white", zorder=5)


def ctext(x, y, s, fs=FS_BODY, color="#222222", bold=False, z=6):
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, color=color,
            zorder=z, fontweight="bold" if bold else "normal")


ax.text(0.5, 0.960, "Chronos-FRD 总体架构", ha="center", va="center",
        fontsize=FS_TITLE, fontweight="bold")

band(0.006, 0.895, 0.190, 0.036, C_IN, "模型外部 · 输入")
band(0.202, 0.895, 0.400, 0.036, C_MID, "模型内部 · Chronos-FRD")
band(0.608, 0.895, 0.386, 0.036, C_OUT, "模型外部 · 检测决策")

rbox(0.002, 0.520, 0.198, 0.362, C_IN, "#F2F5FA", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.202, 0.520, 0.400, 0.362, C_MID, "#F1F7F4", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.606, 0.520, 0.392, 0.362, C_OUT, "#FBF2F2", lw=0.9, ls=(0, (4, 2)), r=0.010)

BW = [0.182, 0.168, 0.190, 0.156, 0.186]
GAP = 0.026
X0 = 0.010
xs = []
cx = X0
for w in BW:
    xs.append(cx)
    cx += w + GAP
TOPY, BOTY = 0.856, 0.532
HGT = TOPY - BOTY

# 框1
x, w, c = xs[0], BW[0], xs[0] + BW[0] / 2
rbox(x, BOTY, w, HGT, C_IN, "white", lw=1.5)
ctext(c, TOPY - 0.028, "原始输入窗口", FS_BOX, bold=True)
ctext(c, 0.780, "多通道传感器", FS_NOTE, "#333333")
ctext(c, 0.748, "14 通道 × $W$ 时刻", FS_BODY)
ctext(c, 0.712, "工况变量", FS_NOTE, "#333333")
ctext(c, 0.680, "alt / Mach / TRA / T2", FS_BODY)
ax.plot([x + 0.014, x + w - 0.014], [0.650, 0.650], color="#9AA6B2", lw=0.8, ls=(0, (3, 2)))
ctext(c, 0.622, "归一化（训练集统计）", FS_NOTE, "#333333")
ctext(c, 0.594, "按均值 / 方差标准化", FS_NOTE, "#333333")
ctext(c, 0.556, "输出 $(B,14,W)$", FS_BODY, "#444444")

# 框2
x, w, c = xs[1], BW[1], xs[1] + BW[1] / 2
rbox(x, BOTY, w, HGT, C_MID, "white", lw=1.5)
ctext(c, TOPY - 0.028, "Chronos-2 编码器", 8.6, bold=True)
ctext(c, 0.780, "全解冻微调", FS_BODY)
ctext(c, 0.748, "patch + group attn", FS_NOTE, "#333333")
band(x + 0.010, 0.690, w - 0.020, 0.034, C_MID, "① 移除 InstanceNorm", fs=7.2)
ctext(c, 0.654, "→ 恒等归一化", FS_NOTE, "#333333")
ctext(c, 0.556, "输出 768 维表征", FS_BODY, "#444444")

# 框3
x, w, c = xs[2], BW[2], xs[2] + BW[2] / 2
rbox(x, BOTY, w, HGT, C_OR, "white", lw=1.5)
ctext(c, TOPY - 0.028, "UnifiedHead", FS_BOX, bold=True)
ctext(c, 0.782, "② VAE：采样 $z$ (64)", FS_BODY)
ctext(c, 0.750, "$z=\\mu+\\sigma\\odot\\varepsilon$", FS_BODY)
ctext(c, 0.714, "③ FiLM：工况 → $\\gamma,\\ \\beta$", FS_BODY)
band(x + 0.010, 0.664, w - 0.020, 0.034, C_OR, "$z'=z\\odot(1+\\gamma)+\\beta$", fs=8.2)
ctext(c, 0.556, "输出 $z'$ (64)", FS_BODY, "#444444")

# 框4
x, w, c = xs[3], BW[3], xs[3] + BW[3] / 2
rbox(x, BOTY, w, HGT, C_MID, "white", lw=1.5)
ctext(c, TOPY - 0.028, "Decoder", FS_BOX, bold=True)
ctext(c, 0.780, "④ 重构目标", FS_BODY)
ctext(c, 0.748, "MAE", FS_BODY)
ctext(c, 0.702, "输入 $z'$", FS_NOTE, "#333333")
ctext(c, 0.556, "输出重构窗口", FS_BODY, "#444444")

# 框5
x, w, c = xs[4], BW[4], xs[4] + BW[4] / 2
rbox(x, BOTY, w, HGT, C_OUT, "white", lw=1.5)
ctext(c, TOPY - 0.028, "重构误差（逐窗）", FS_BOX, bold=True)
ax.annotate("", xy=(c, 0.786), xytext=(c, 0.806),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.1), zorder=5)
ctext(c, 0.764, "阈值判定", FS_BOX, bold=True)
ctext(c, 0.732, "验证集健康段标定", FS_NOTE, "#333333")
ax.annotate("", xy=(c, 0.702), xytext=(c, 0.722),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.1), zorder=5)
ctext(c, 0.680, "连续 $k$ 窗越线确认", FS_BODY)
ax.annotate("", xy=(c, 0.650), xytext=(c, 0.670),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.1), zorder=5)
ctext(c, 0.628, "告警输出", FS_BOX, bold=True)
ctext(c, 0.586, "告警时点 → 检测延迟", FS_NOTE, "#333333")

for i in range(4):
    x0 = xs[i] + BW[i] + 0.004
    x1 = xs[i + 1] - 0.004
    ax.annotate("", xy=(x1, 0.700), xytext=(x0, 0.700),
                arrowprops=dict(arrowstyle="-|>", color="#7A8794", lw=1.4), zorder=8)

# 底部协议区
rbox(0.002, 0.020, 0.994, 0.462, "#9AA6B2", "#F7F8FA", lw=1.0, r=0.010)
ax.text(0.016, 0.430, "训练与评测协议", ha="left", va="center", fontsize=8.6, fontweight="bold")
ax.text(0.016, 0.390,
        "训练目标：$L=\\mathrm{MAE}+\\beta\\cdot\\mathrm{KL}$，$\\beta$ 取极小值，正则主要来自重参数化随机性",
        ha="left", va="center", fontsize=7.6)
ax.text(0.016, 0.352,
        "$\\mathrm{KL}=-0.5\\sum(1+\\log\\sigma^2-\\mu^2-\\sigma^2)$",
        ha="left", va="center", fontsize=7.4, color="#333333")
ax.text(0.016, 0.300,
        "评测协议：训练机组健康段按 80/20 划分训练与验证，阈值由验证集健康段标定；",
        ha="left", va="center", fontsize=7.4, color="#333333")
ax.text(0.016, 0.268,
        "测试机组全段仅评估一次；多随机种子重复训练与统计检验，全程不依赖异常标注。",
        ha="left", va="center", fontsize=7.4, color="#333333")
ax.text(0.016, 0.200,
        "数据流：原始窗口 → 标准化 → 编码 → 调制 → 重构 → 误差 → 阈值 → 告警，逐窗在线计算",
        ha="left", va="center", fontsize=7.2, color="#666666")
ax.text(0.016, 0.150,
        "表征：编码器输出经 VAE 采样与 FiLM 调制后进入解码器，检测判据只作用于重构误差，不依赖异常标注。",
        ha="left", va="center", fontsize=7.2, color="#666666")

fig.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("done ->", OUT)
