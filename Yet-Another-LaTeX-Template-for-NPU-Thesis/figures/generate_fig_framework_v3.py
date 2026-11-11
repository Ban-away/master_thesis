"""图 3-1：Chronos-FRD 检测框架总体架构（v3）。
相对 v2 的改动：五个主模块之间留出完整箭头间隙（0.024 画布宽），框宽按内容重新分配，
框内文字精简到 3--5 行并放大到 9 pt，底部协议区压缩为两行正文。运行后覆盖 fig-framework-arch.png。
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
FS_TITLE, FS_BAND, FS_BOX, FS_BODY, FS_NOTE = 13.0, 10.2, 10.8, 9.0, 8.6

fig = plt.figure(figsize=(7.8, 5.0), dpi=300)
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


ax.text(0.5, 0.955, "Chronos-FRD 总体架构", ha="center", va="center",
        fontsize=FS_TITLE, fontweight="bold")

band(0.006, 0.888, 0.188, 0.036, C_IN, "模型外部 · 输入")
band(0.200, 0.888, 0.404, 0.036, C_MID, "模型内部 · Chronos-FRD")
band(0.610, 0.888, 0.384, 0.036, C_OUT, "模型外部 · 检测决策")

rbox(0.002, 0.392, 0.196, 0.478, C_IN, "#F2F5FA", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.200, 0.392, 0.406, 0.478, C_MID, "#F1F7F4", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.608, 0.392, 0.388, 0.478, C_OUT, "#FBF2F2", lw=0.9, ls=(0, (4, 2)), r=0.010)

# ---- 五个主模块 ----
BW = [0.180, 0.170, 0.188, 0.158, 0.188]
GAP = 0.024
X0 = 0.010
xs = []
cx = X0
for w in BW:
    xs.append(cx)
    cx += w + GAP
TOPY, BOTY = 0.848, 0.408

# 框1 输入
x = xs[0]
rbox(x, BOTY, BW[0], TOPY - BOTY, C_IN, "white", lw=1.6)
ax.text(x + BW[0] / 2, TOPY - 0.030, "原始输入窗口", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
ax.text(x + 0.010, 0.775, "多通道传感器", fontsize=FS_NOTE, color="#333333")
ax.text(x + 0.010, 0.740, "14 通道 × $W$ 时刻", fontsize=FS_BODY)
ax.text(x + 0.010, 0.700, "工况变量", fontsize=FS_NOTE, color="#333333")
ax.text(x + 0.010, 0.664, "alt / Mach / TRA / T2", fontsize=FS_BODY)
ax.plot([x + 0.010, x + BW[0] - 0.010], [0.628, 0.628], color="#9AA6B2", lw=0.9, ls=(0, (3, 2)))
ax.text(x + BW[0] / 2, 0.596, "归一化（训练集统计）", ha="center", va="center",
        fontsize=FS_NOTE, color="#333333")
ax.text(x + BW[0] / 2, 0.548, "每通道按均值 / 方差标准化", ha="center", va="center",
        fontsize=FS_NOTE)
ax.text(x + BW[0] / 2, 0.452, "输出 $(B,14,W)$", ha="center", va="center",
        fontsize=FS_BODY, color="#444444")

# 框2 编码器
x = xs[1]
rbox(x, BOTY, BW[1], TOPY - BOTY, C_MID, "white", lw=1.6)
ax.text(x + BW[1] / 2, TOPY - 0.030, "Chronos-2 编码器", ha="center", va="center",
        fontsize=9.6, fontweight="bold")
ax.text(x + BW[1] / 2, 0.762, "全解冻微调", ha="center", va="center", fontsize=FS_BODY)
ax.text(x + BW[1] / 2, 0.726, "patch + group attention", ha="center", va="center",
        fontsize=FS_NOTE, color="#333333")
band(x + 0.008, 0.652, BW[1] - 0.016, 0.040, C_MID, "① 移除 InstanceNorm", fs=8.6)
ax.text(x + BW[1] / 2, 0.598, "→ 恒等归一化 IdentityNorm", ha="center", va="center",
        fontsize=FS_NOTE, color="#333333")
ax.text(x + BW[1] / 2, 0.512, "输出 768 维表征", ha="center", va="center",
        fontsize=FS_BODY, color="#444444")

# 框3 头部
x = xs[2]
rbox(x, BOTY, BW[2], TOPY - BOTY, C_OR, "white", lw=1.6)
ax.text(x + BW[2] / 2, TOPY - 0.030, "UnifiedHead", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
ax.text(x + 0.010, 0.772, "② VAE：采样 $z$ (64)", fontsize=FS_BODY)
ax.text(x + 0.010, 0.732, "重参数化 $z=\\mu+\\sigma\\odot\\varepsilon$", fontsize=FS_BODY)
ax.text(x + 0.010, 0.692, "③ FiLM：工况 → $\\gamma,\\ \\beta$", fontsize=FS_BODY)
band(x + 0.008, 0.640, BW[2] - 0.016, 0.040, C_OR, "$z'=z\\odot(1+\\gamma)+\\beta$", fs=9.4)
ax.text(x + BW[2] / 2, 0.512, "输出 $z'$ (64)", ha="center", va="center",
        fontsize=FS_BODY, color="#444444")

# 框4 解码器
x = xs[3]
rbox(x, BOTY, BW[3], TOPY - BOTY, C_MID, "white", lw=1.6)
ax.text(x + BW[3] / 2, TOPY - 0.030, "Decoder", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
ax.text(x + BW[3] / 2, 0.762, "④ 重构目标", ha="center", va="center", fontsize=FS_BODY)
ax.text(x + BW[3] / 2, 0.722, "MAE", ha="center", va="center", fontsize=FS_BODY)
ax.text(x + BW[3] / 2, 0.664, "输入 $z'$", ha="center", va="center", fontsize=FS_NOTE, color="#333333")
ax.text(x + BW[3] / 2, 0.512, "输出重构窗口", ha="center", va="center",
        fontsize=FS_BODY, color="#444444")

# 框5 检测决策
x = xs[4]
rbox(x, BOTY, BW[4], TOPY - BOTY, C_OUT, "white", lw=1.6)
ax.text(x + BW[4] / 2, TOPY - 0.030, "重构误差（逐窗）", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
ax.annotate("", xy=(x + BW[4] / 2, 0.772), xytext=(x + BW[4] / 2, 0.796),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.3), zorder=5)
ax.text(x + BW[4] / 2, 0.744, "阈值判定", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
ax.text(x + BW[4] / 2, 0.704, "验证集健康段标定", ha="center", va="center", fontsize=FS_NOTE)
ax.annotate("", xy=(x + BW[4] / 2, 0.648), xytext=(x + BW[4] / 2, 0.672),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.3), zorder=5)
ax.text(x + BW[4] / 2, 0.620, "连续 $k$ 窗越线 → 确认", ha="center", va="center", fontsize=FS_BODY)
ax.annotate("", xy=(x + BW[4] / 2, 0.560), xytext=(x + BW[4] / 2, 0.584),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.3), zorder=5)
ax.text(x + BW[4] / 2, 0.536, "告警输出", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
ax.text(x + BW[4] / 2, 0.478, "告警时点 → 检测延迟", ha="center", va="center", fontsize=FS_NOTE)

# 模块间箭头
for i in range(4):
    x0 = xs[i] + BW[i] + 0.003
    x1 = xs[i + 1] - 0.003
    ax.annotate("", xy=(x1, 0.660), xytext=(x0, 0.660),
                arrowprops=dict(arrowstyle="-|>", color="#7A8794", lw=1.5), zorder=6)

# 底部协议区
rbox(0.002, 0.020, 0.994, 0.330, "#9AA6B2", "#F7F8FA", lw=1.0, r=0.010)
ax.text(0.016, 0.312, "训练与评测协议", ha="left", va="center", fontsize=10.0, fontweight="bold")
ax.text(0.016, 0.268,
        "训练目标：$L=\\mathrm{MAE}+\\beta\\cdot\\mathrm{KL}$，$\\beta$ 取极小值，正则主要来自重参数化随机性",
        ha="left", va="center", fontsize=8.8)
ax.text(0.016, 0.226,
        "$\\mathrm{KL}=-0.5\\sum(1+\\log\\sigma^2-\\mu^2-\\sigma^2)$",
        ha="left", va="center", fontsize=8.6, color="#333333")
ax.text(0.016, 0.168,
        "评测协议：训练机组健康段按 80/20 划分训练与验证，阈值由验证集健康段标定；测试机组全段仅评估一次；",
        ha="left", va="center", fontsize=8.4, color="#333333")
ax.text(0.016, 0.130,
        "多随机种子重复训练与统计检验，全程不依赖异常标注。",
        ha="left", va="center", fontsize=8.4, color="#333333")
ax.text(0.016, 0.072,
        "数据流：原始窗口 → 标准化 → 编码 → 调制 → 重构 → 误差 → 阈值 → 告警，逐窗在线计算",
        ha="left", va="center", fontsize=8.2, color="#666666")

fig.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("done ->", OUT)
