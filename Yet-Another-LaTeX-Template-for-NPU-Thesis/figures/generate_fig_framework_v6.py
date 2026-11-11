"""图 3-1：Chronos-FRD 检测框架总体架构（v6，终版）。
按版面最终宽度 5.9 in 绘制，字号即 PDF 实际字号；每个框内文字经渲染后实测 bbox 宽度，
超出框内净宽者直接报错，确保不会出现文字压线或越过虚线分区。
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["mathtext.fontset"] = "dejavusans"
plt.rcParams["axes.unicode_minus"] = False

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig-framework-arch.png")

C_IN, C_MID, C_OUT, C_OR = "#3B6DA8", "#1F7A5C", "#B23A48", "#C98A00"
FS_TITLE, FS_BAND, FS_BOX, FS_BODY, FS_NOTE = 10.0, 8.2, 8.6, 7.6, 7.2

FIG_W, FIG_H = 5.9, 4.05
fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=300)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

CHECKS = []       # (Text 对象, 所属框左, 右, 说明)


def rbox(x, y, w, h, ec, fc, lw=1.2, ls="-", r=0.008):
    ax.add_patch(patches.FancyBboxPatch(
        (x, y), w, h, boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=r),
        ec=ec, fc=fc, lw=lw, ls=ls, zorder=2))


def band(x, y, w, h, fc, text, fs=FS_BAND):
    ax.add_patch(patches.FancyBboxPatch(
        (x, y), w, h, boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=0.006),
        ec="none", fc=fc, zorder=4))
    t = ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                fontsize=fs, color="white", zorder=5)
    CHECKS.append((t, x, x + w, f"带:{text}"))


def ctext(x, y, s, fs=FS_BODY, color="#222222", bold=False, box=None, tag=""):
    t = ax.text(x, y, s, ha="center", va="center", fontsize=fs, color=color,
                zorder=6, fontweight="bold" if bold else "normal")
    if box is not None:
        CHECKS.append((t, box[0], box[1], tag or s))
    return t


ax.text(0.5, 0.958, "Chronos-FRD 总体架构", ha="center", va="center",
        fontsize=FS_TITLE, fontweight="bold")

band(0.006, 0.893, 0.190, 0.034, C_IN, "模型外部 · 输入")
band(0.202, 0.893, 0.400, 0.034, C_MID, "模型内部 · Chronos-FRD")
band(0.608, 0.893, 0.386, 0.034, C_OUT, "模型外部 · 检测决策")

rbox(0.002, 0.518, 0.198, 0.362, C_IN, "#F2F5FA", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.202, 0.518, 0.400, 0.362, C_MID, "#F1F7F4", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.606, 0.518, 0.392, 0.362, C_OUT, "#FBF2F2", lw=0.9, ls=(0, (4, 2)), r=0.010)

BW = [0.182, 0.168, 0.190, 0.156, 0.186]
GAP = 0.026
X0 = 0.010
xs = []
cx = X0
for w in BW:
    xs.append(cx)
    cx += w + GAP
TOPY, BOTY = 0.852, 0.530
HGT = TOPY - BOTY

# 框1 输入
x, w, c = xs[0], BW[0], xs[0] + BW[0] / 2
BX = (x + 0.012, x + w - 0.012)
rbox(x, BOTY, w, HGT, C_IN, "white", lw=1.5)
ctext(c, TOPY - 0.028, "原始输入窗口", FS_BOX, bold=True, box=BX)
ctext(c, 0.780, "多通道传感器", FS_NOTE, "#333333", box=BX)
ctext(c, 0.750, "14 通道 × $W$", FS_BODY, box=BX)
ctext(c, 0.716, "工况变量", FS_NOTE, "#333333", box=BX)
ctext(c, 0.688, "alt / Mach", FS_BODY, box=BX)
ctext(c, 0.660, "TRA / T2", FS_BODY, box=BX)
ax.plot([x + 0.014, x + w - 0.014], [0.634, 0.634], color="#9AA6B2", lw=0.8, ls=(0, (3, 2)))
ctext(c, 0.608, "归一化", FS_NOTE, "#333333", box=BX)
ctext(c, 0.582, "训练集统计", FS_NOTE, "#333333", box=BX)
ctext(c, 0.548, "输出 $(B,14,W)$", FS_BODY, "#444444", box=BX)

# 框2 编码器
x, w, c = xs[1], BW[1], xs[1] + BW[1] / 2
BX = (x + 0.010, x + w - 0.010)
rbox(x, BOTY, w, HGT, C_MID, "white", lw=1.5)
ctext(c, TOPY - 0.026, "Chronos-2", FS_BOX, bold=True, box=BX)
ctext(c, TOPY - 0.056, "编码器", FS_BOX, bold=True, box=BX)
ctext(c, 0.760, "全解冻微调", FS_BODY, box=BX)
ctext(c, 0.732, "patch + group", FS_NOTE, "#333333", box=BX)
band(x + 0.012, 0.694, w - 0.024, 0.032, C_MID, "① 去 InstanceNorm", fs=6.8)
ctext(c, 0.660, "恒等归一化", FS_NOTE, "#333333", box=BX)
ctext(c, 0.560, "输出 768 维", FS_BODY, "#444444", box=BX)

# 框3 头部
x, w, c = xs[2], BW[2], xs[2] + BW[2] / 2
BX = (x + 0.010, x + w - 0.010)
rbox(x, BOTY, w, HGT, C_OR, "white", lw=1.5)
ctext(c, TOPY - 0.028, "UnifiedHead", FS_BOX, bold=True, box=BX)
ctext(c, 0.780, "② VAE 采样 $z$ (64)", FS_BODY, box=BX)
ctext(c, 0.750, "$z=\\mu+\\sigma\\odot\\varepsilon$", FS_BODY, box=BX)
ctext(c, 0.716, "③ FiLM 调制 $\\gamma,\\ \\beta$", FS_BODY, box=BX)
band(x + 0.010, 0.666, w - 0.020, 0.032, C_OR, "$z'=z\\odot(1+\\gamma)+\\beta$", fs=7.4)
ctext(c, 0.560, "输出 $z'$ (64)", FS_BODY, "#444444", box=BX)

# 框4 解码器
x, w, c = xs[3], BW[3], xs[3] + BW[3] / 2
BX = (x + 0.010, x + w - 0.010)
rbox(x, BOTY, w, HGT, C_MID, "white", lw=1.5)
ctext(c, TOPY - 0.028, "Decoder", FS_BOX, bold=True, box=BX)
ctext(c, 0.780, "④ 重构目标", FS_BODY, box=BX)
ctext(c, 0.750, "MAE", FS_BODY, box=BX)
ctext(c, 0.706, "输入 $z'$", FS_NOTE, "#333333", box=BX)
ctext(c, 0.560, "输出重构窗口", FS_BODY, "#444444", box=BX)

# 框5 检测决策
x, w, c = xs[4], BW[4], xs[4] + BW[4] / 2
BX = (x + 0.010, x + w - 0.010)
rbox(x, BOTY, w, HGT, C_OUT, "white", lw=1.5)
ctext(c, TOPY - 0.028, "重构误差（逐窗）", FS_BOX, bold=True, box=BX)
ax.annotate("", xy=(c, 0.790), xytext=(c, 0.808),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.0), zorder=5)
ctext(c, 0.768, "阈值判定", FS_BOX, bold=True, box=BX)
ctext(c, 0.736, "验证集标定", FS_NOTE, "#333333", box=BX)
ax.annotate("", xy=(c, 0.708), xytext=(c, 0.726),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.0), zorder=5)
ctext(c, 0.686, "连续 $k$ 窗越线", FS_BODY, box=BX)
ax.annotate("", xy=(c, 0.658), xytext=(c, 0.676),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.0), zorder=5)
ctext(c, 0.636, "告警输出", FS_BOX, bold=True, box=BX)
ctext(c, 0.594, "告警时点 → 延迟", FS_NOTE, "#333333", box=BX)

for i in range(4):
    x0 = xs[i] + BW[i] + 0.004
    x1 = xs[i + 1] - 0.004
    ax.annotate("", xy=(x1, 0.700), xytext=(x0, 0.700),
                arrowprops=dict(arrowstyle="-|>", color="#7A8794", lw=1.3), zorder=8)

# 底部协议区
rbox(0.002, 0.020, 0.994, 0.462, "#9AA6B2", "#F7F8FA", lw=1.0, r=0.010)
ax.text(0.016, 0.432, "训练与评测协议", ha="left", va="center", fontsize=8.4, fontweight="bold")
ax.text(0.016, 0.392,
        "训练目标：$L=\\mathrm{MAE}+\\beta\\cdot\\mathrm{KL}$，$\\beta$ 取极小值，正则主要来自重参数化随机性",
        ha="left", va="center", fontsize=7.4)
ax.text(0.016, 0.356,
        "$\\mathrm{KL}=-0.5\\sum(1+\\log\\sigma^2-\\mu^2-\\sigma^2)$",
        ha="left", va="center", fontsize=7.2, color="#333333")
ax.text(0.016, 0.306,
        "评测协议：训练机组健康段按 80/20 划分训练与验证，阈值由验证集健康段标定；",
        ha="left", va="center", fontsize=7.2, color="#333333")
ax.text(0.016, 0.274,
        "测试机组全段仅评估一次；多随机种子重复训练与统计检验，全程不依赖异常标注。",
        ha="left", va="center", fontsize=7.2, color="#333333")
ax.text(0.016, 0.208,
        "数据流：原始窗口 → 标准化 → 编码 → 调制 → 重构 → 误差 → 阈值 → 告警，逐窗在线计算",
        ha="left", va="center", fontsize=7.0, color="#666666")
ax.text(0.016, 0.160,
        "判据只作用于重构误差，编码器仅提供表征，检测环节不引入额外的分类头。",
        ha="left", va="center", fontsize=7.0, color="#666666")

fig.canvas.draw()
renderer = fig.canvas.get_renderer()
bad = []
for t, x0, x1, tag in CHECKS:
    bb = t.get_window_extent(renderer=renderer)
    w_in = bb.width / fig.dpi
    limit_in = (x1 - x0) * FIG_W
    if w_in > limit_in:
        bad.append((tag, round(w_in, 3), round(limit_in, 3), round(w_in - limit_in, 3)))

print(f"文字宽度校验：共 {len(CHECKS)} 条")
if bad:
    print("!! 以下文字超框：")
    for b in bad:
        print("   ", b)
    plt.close(fig)
    sys.exit(1)
print("全部在框内")

fig.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("done ->", OUT)
