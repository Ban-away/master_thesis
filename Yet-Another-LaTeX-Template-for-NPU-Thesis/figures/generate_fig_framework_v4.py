"""图 3-1：Chronos-FRD 检测框架总体架构（v4）。
在 v3 基础上修正：框内文字一律水平居中并缩短到框宽以内，字号下调到 8.2--8.6 pt，
橙色强调条文字同步缩小，底部协议区收窄。运行后覆盖 fig-framework-arch.png。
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
FS_TITLE, FS_BAND, FS_BOX, FS_BODY, FS_NOTE = 12.6, 9.8, 10.2, 8.6, 8.0

fig = plt.figure(figsize=(7.8, 4.9), dpi=300)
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


def ctext(x, y, s, fs=FS_BODY, color="#222222", bold=False):
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, color=color,
            zorder=6, fontweight="bold" if bold else "normal")


ax.text(0.5, 0.962, "Chronos-FRD 总体架构", ha="center", va="center",
        fontsize=FS_TITLE, fontweight="bold")

band(0.006, 0.898, 0.188, 0.034, C_IN, "模型外部 · 输入")
band(0.200, 0.898, 0.404, 0.034, C_MID, "模型内部 · Chronos-FRD")
band(0.610, 0.898, 0.384, 0.034, C_OUT, "模型外部 · 检测决策")

rbox(0.002, 0.408, 0.196, 0.472, C_IN, "#F2F5FA", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.200, 0.408, 0.406, 0.472, C_MID, "#F1F7F4", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.608, 0.408, 0.388, 0.472, C_OUT, "#FBF2F2", lw=0.9, ls=(0, (4, 2)), r=0.010)

BW = [0.180, 0.170, 0.188, 0.158, 0.188]
GAP = 0.024
X0 = 0.010
xs = []
cx = X0
for w in BW:
    xs.append(cx)
    cx += w + GAP
TOPY, BOTY = 0.852, 0.422
HGT = TOPY - BOTY

# 框1 输入
x, w, cx0 = xs[0], BW[0], xs[0] + BW[0] / 2
rbox(x, BOTY, w, HGT, C_IN, "white", lw=1.6)
ctext(cx0, TOPY - 0.032, "原始输入窗口", FS_BOX, bold=True)
ctext(cx0, 0.776, "多通道传感器", FS_NOTE, "#333333")
ctext(cx0, 0.742, "14 通道 × $W$ 时刻", FS_BODY)
ctext(cx0, 0.702, "工况变量", FS_NOTE, "#333333")
ctext(cx0, 0.668, "alt / Mach / TRA / T2", FS_BODY)
ax.plot([x + 0.014, x + w - 0.014], [0.634, 0.634], color="#9AA6B2", lw=0.9, ls=(0, (3, 2)))
ctext(cx0, 0.604, "归一化（训练集统计）", FS_NOTE, "#333333")
ctext(cx0, 0.566, "按均值 / 方差标准化", FS_NOTE, "#333333")
ctext(cx0, 0.478, "输出 $(B,14,W)$", FS_BODY, "#444444")

# 框2 编码器
x, w, cx1 = xs[1], BW[1], xs[1] + BW[1] / 2
rbox(x, BOTY, w, HGT, C_MID, "white", lw=1.6)
ctext(cx1, TOPY - 0.032, "Chronos-2 编码器", 9.4, bold=True)
ctext(cx1, 0.770, "全解冻微调", FS_BODY)
ctext(cx1, 0.734, "patch + group attn", FS_NOTE, "#333333")
band(x + 0.010, 0.664, w - 0.020, 0.036, C_MID, "① 移除 InstanceNorm", fs=8.0)
ctext(cx1, 0.616, "→ 恒等归一化", FS_NOTE, "#333333")
ctext(cx1, 0.478, "输出 768 维表征", FS_BODY, "#444444")

# 框3 头部
x, w, cx2 = xs[2], BW[2], xs[2] + BW[2] / 2
rbox(x, BOTY, w, HGT, C_OR, "white", lw=1.6)
ctext(cx2, TOPY - 0.032, "UnifiedHead", FS_BOX, bold=True)
ctext(cx2, 0.776, "② VAE：采样 $z$ (64)", FS_BODY)
ctext(cx2, 0.738, "重参数化 $z=\\mu+\\sigma\\odot\\varepsilon$", FS_BODY)
ctext(cx2, 0.700, "③ FiLM：工况 → $\\gamma,\\ \\beta$", FS_BODY)
band(x + 0.010, 0.644, w - 0.020, 0.036, C_OR, "$z'=z\\odot(1+\\gamma)+\\beta$", fs=9.0)
ctext(cx2, 0.478, "输出 $z'$ (64)", FS_BODY, "#444444")

# 框4 解码器
x, w, cx3 = xs[3], BW[3], xs[3] + BW[3] / 2
rbox(x, BOTY, w, HGT, C_MID, "white", lw=1.6)
ctext(cx3, TOPY - 0.032, "Decoder", FS_BOX, bold=True)
ctext(cx3, 0.772, "④ 重构目标", FS_BODY)
ctext(cx3, 0.736, "MAE", FS_BODY)
ctext(cx3, 0.690, "输入 $z'$", FS_NOTE, "#333333")
ctext(cx3, 0.478, "输出重构窗口", FS_BODY, "#444444")

# 框5 检测决策
x, w, cx4 = xs[4], BW[4], xs[4] + BW[4] / 2
rbox(x, BOTY, w, HGT, C_OUT, "white", lw=1.6)
ctext(cx4, TOPY - 0.032, "重构误差（逐窗）", FS_BOX, bold=True)
ax.annotate("", xy=(cx4, 0.768), xytext=(cx4, 0.792),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.2), zorder=5)
ctext(cx4, 0.742, "阈值判定", FS_BOX, bold=True)
ctext(cx4, 0.708, "验证集健康段标定", FS_NOTE, "#333333")
ax.annotate("", xy=(cx4, 0.664), xytext=(cx4, 0.688),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.2), zorder=5)
ctext(cx4, 0.640, "连续 $k$ 窗越线确认", FS_BODY)
ax.annotate("", xy=(cx4, 0.596), xytext=(cx4, 0.620),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.2), zorder=5)
ctext(cx4, 0.572, "告警输出", FS_BOX, bold=True)
ctext(cx4, 0.520, "告警时点 → 检测延迟", FS_NOTE, "#333333")

# 模块间箭头
for i in range(4):
    x0 = xs[i] + BW[i] + 0.003
    x1 = xs[i + 1] - 0.003
    ax.annotate("", xy=(x1, 0.670), xytext=(x0, 0.670),
                arrowprops=dict(arrowstyle="-|>", color="#7A8794", lw=1.5), zorder=8)

# 底部协议区
rbox(0.002, 0.020, 0.994, 0.326, "#9AA6B2", "#F7F8FA", lw=1.0, r=0.010)
ax.text(0.018, 0.306, "训练与评测协议", ha="left", va="center", fontsize=9.8, fontweight="bold")
ax.text(0.018, 0.262,
        "训练目标：$L=\\mathrm{MAE}+\\beta\\cdot\\mathrm{KL}$，$\\beta$ 取极小值，正则主要来自重参数化随机性",
        ha="left", va="center", fontsize=8.6)
ax.text(0.018, 0.222,
        "$\\mathrm{KL}=-0.5\\sum(1+\\log\\sigma^2-\\mu^2-\\sigma^2)$",
        ha="left", va="center", fontsize=8.4, color="#333333")
ax.text(0.018, 0.166,
        "评测协议：训练机组健康段按 80/20 划分训练与验证，阈值由验证集健康段标定，测试机组全段仅评估一次；",
        ha="left", va="center", fontsize=8.2, color="#333333")
ax.text(0.018, 0.130,
        "多随机种子重复训练与统计检验，全程不依赖异常标注。",
        ha="left", va="center", fontsize=8.2, color="#333333")
ax.text(0.018, 0.076,
        "数据流：原始窗口 → 标准化 → 编码 → 调制 → 重构 → 误差 → 阈值 → 告警，逐窗在线计算",
        ha="left", va="center", fontsize=8.0, color="#666666")

fig.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("done ->", OUT)
