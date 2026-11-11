"""生成图 3-1：Chronos-FRD 检测框架总体架构（v2）。
按最终宽度 7.8 英寸设计，缩小版心后字号仍可读；公式用 mathtext 渲染，避免缺字。
运行后在本目录生成 fig-framework-arch.png。
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["mathtext.fontset"] = "dejavusans"
plt.rcParams["axes.unicode_minus"] = False

C_IN = "#3B6DA8"
C_MID = "#1F7A5C"
C_OUT = "#B23A48"
C_OR = "#C98A00"
FS_TITLE, FS_BAND, FS_BOX, FS_BODY, FS_NOTE = 12.5, 9.6, 10.5, 8.5, 8.0

fig = plt.figure(figsize=(7.8, 4.6), dpi=300)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")


def rbox(x, y, w, h, ec, fc, lw=1.2, ls="-", r=0.008):
    ax.add_patch(patches.FancyBboxPatch(
        (x, y), w, h, boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=r),
        ec=ec, fc=fc, lw=lw, ls=ls, zorder=2))


def band(x, y, w, h, fc, text):
    ax.add_patch(patches.FancyBboxPatch(
        (x, y), w, h, boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=0.006),
        ec="none", fc=fc, zorder=3))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=FS_BAND, color="white", zorder=4)


def lines(x, ytop, items, dy=0.050, fs=FS_BODY, color="#222222", ha="left"):
    for i, s in enumerate(items):
        ax.text(x, ytop - i * dy, s, ha=ha, va="center", fontsize=fs, color=color, zorder=5)


ax.text(0.5, 0.960, "Chronos-FRD 总体架构", ha="center", va="center",
        fontsize=FS_TITLE, fontweight="bold")

band(0.014, 0.885, 0.182, 0.038, C_IN, "模型外部 · 输入")
band(0.204, 0.885, 0.492, 0.038, C_MID, "模型内部 · Chronos-FRD")
band(0.708, 0.885, 0.280, 0.038, C_OUT, "模型外部 · 检测决策")

rbox(0.008, 0.390, 0.192, 0.475, C_IN, "#F2F5FA", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.200, 0.390, 0.500, 0.475, C_MID, "#F1F7F4", lw=0.9, ls=(0, (4, 2)), r=0.010)
rbox(0.704, 0.390, 0.288, 0.475, C_OUT, "#FBF2F2", lw=0.9, ls=(0, (4, 2)), r=0.010)

# 框1
rbox(0.014, 0.420, 0.182, 0.425, C_IN, "white", lw=1.6)
ax.text(0.105, 0.812, "原始输入窗口", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
lines(0.022, 0.770, ["多通道传感器：", "14 通道 × $W$ 时刻", "工况变量：", "alt / Mach / TRA / T2"], dy=0.044)
ax.plot([0.022, 0.188], [0.605, 0.605], color="#9AA6B2", lw=0.9, ls=(0, (3, 2)))
ax.text(0.105, 0.578, "归一化（训练集统计）", ha="center", va="center",
        fontsize=9.2, fontweight="bold")
lines(0.022, 0.538, ["每通道按训练集", "均值 / 方差标准化"], dy=0.044)
ax.text(0.105, 0.446, "输出：窗口 $(B,14,W)$", ha="center", va="center",
        fontsize=FS_NOTE, color="#555555")

# 框2
rbox(0.204, 0.420, 0.148, 0.425, C_MID, "white", lw=1.6)
ax.text(0.278, 0.812, "Chronos-2 编码器", ha="center", va="center",
        fontsize=9.8, fontweight="bold")
lines(0.212, 0.766, ["全解冻微调", "patch + group", "attention"], dy=0.046)
ax.add_patch(patches.FancyBboxPatch(
    (0.210, 0.610), 0.126, 0.038, boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=0.004),
    ec="none", fc=C_MID, zorder=4))
ax.text(0.273, 0.629, "① 移除 InstanceNorm", ha="center", va="center",
        fontsize=6.8, color="white", zorder=5)
lines(0.212, 0.570, ["→ 恒等归一化", "IdentityNorm"], dy=0.040)
ax.text(0.278, 0.490, "输入：标准化窗口", ha="center", va="center", fontsize=FS_NOTE, color="#555555")
ax.text(0.278, 0.452, "输出：768 维表征", ha="center", va="center", fontsize=FS_NOTE, color="#555555")

# 框3
rbox(0.360, 0.420, 0.188, 0.425, C_OR, "white", lw=1.6)
ax.text(0.454, 0.812, "UnifiedHead", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
lines(0.368, 0.772, [
    "② VAE：采样 $z$ (64)",
    "reparam：$z=\\mu+\\sigma\\varepsilon$",
    "③ FiLM：工况 → $\\gamma,\\ \\beta$",
], dy=0.048)
ax.add_patch(patches.FancyBboxPatch(
    (0.368, 0.612), 0.172, 0.036, boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=0.004),
    ec="none", fc=C_OR, zorder=4))
ax.text(0.454, 0.630, "$z'=z\\odot(1+\\gamma)+\\beta$", ha="center", va="center",
        fontsize=8.6, color="white", zorder=5, fontweight="bold")
ax.text(0.454, 0.548, "输入：768 维表征", ha="center", va="center", fontsize=FS_NOTE, color="#555555")
ax.text(0.454, 0.508, "输出：调制潜变量 $z'$ (64)", ha="center", va="center",
        fontsize=FS_NOTE, color="#555555")

# 框4
rbox(0.556, 0.420, 0.132, 0.425, C_MID, "white", lw=1.6)
ax.text(0.622, 0.812, "Decoder", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
lines(0.564, 0.766, ["④ 重构目标：", "MAE", "输入：$z'$", "输出：重构窗口"], dy=0.050)

# 框5
rbox(0.712, 0.420, 0.272, 0.425, C_OUT, "white", lw=1.6)
ax.text(0.848, 0.800, "重构误差（逐窗）", ha="center", va="center",
        fontsize=FS_BOX, fontweight="bold")
ax.annotate("", xy=(0.848, 0.744), xytext=(0.848, 0.768),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.2), zorder=5)
ax.text(0.848, 0.722, "阈值判定", ha="center", va="center", fontsize=FS_BOX, fontweight="bold")
ax.text(0.848, 0.684, "验证集标定阈值", ha="center", va="center", fontsize=FS_BODY)
ax.text(0.848, 0.650, "连续多窗越线 → 确认异常", ha="center", va="center", fontsize=FS_BODY)
ax.annotate("", xy=(0.848, 0.596), xytext=(0.848, 0.620),
            arrowprops=dict(arrowstyle="-|>", color=C_OUT, lw=1.2), zorder=5)
ax.text(0.848, 0.572, "告警输出", ha="center", va="center", fontsize=FS_BOX, fontweight="bold")
ax.text(0.848, 0.522, "告警时刻 → 检测延迟", ha="center", va="center", fontsize=FS_BODY)
ax.text(0.848, 0.488, "（提前周期）", ha="center", va="center", fontsize=FS_BODY)

# 箭头（无标签，避免压框）
for x0, x1 in [(0.196, 0.202), (0.352, 0.358), (0.548, 0.554), (0.688, 0.710)]:
    ax.annotate("", xy=(x1, 0.640), xytext=(x0, 0.640),
                arrowprops=dict(arrowstyle="-|>", color="#7A8794", lw=1.3), zorder=6)

# 底部协议区
rbox(0.008, 0.020, 0.984, 0.325, "#9AA6B2", "#F7F8FA", lw=1.0, r=0.010)
ax.text(0.022, 0.312, "训练与评测协议", ha="left", va="center",
        fontsize=9.6, fontweight="bold")
ax.text(0.022, 0.272, "训练目标：$L=\\mathrm{MAE}+\\beta\\cdot\\mathrm{KL}$（$\\beta$ 取极小值，正则主要来自重参数化随机性）",
        ha="left", va="center", fontsize=8.4)
ax.text(0.022, 0.232, "KL 项：$\\mathrm{KL}=-0.5\\sum(1+\\log\\sigma^2-\\mu^2-\\sigma^2)$",
        ha="left", va="center", fontsize=8.2, color="#333333")
ax.text(0.022, 0.168,
        "评测协议：训练机组健康段按 80/20 划分训练与验证；阈值由验证集健康段标定；",
        ha="left", va="center", fontsize=7.8, color="#333333")
ax.text(0.022, 0.130,
        "测试机组全段仅评估一次；多随机种子重复训练与统计检验；全程不依赖异常标注。",
        ha="left", va="center", fontsize=7.8, color="#333333")
ax.text(0.022, 0.068,
        "数据流：原始窗口 → 标准化 → 编码 → 调制 → 重构 → 误差 → 阈值 → 告警，逐窗在线计算",
        ha="left", va="center", fontsize=7.6, color="#666666")

fig.savefig("fig-framework-arch.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)
