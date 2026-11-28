# -*- coding: utf-8 -*-
# E-A数据效率曲线 + E-B学习率鲁棒性曲线，匹配论文风格(SimHei/白底/teal/净脊柱)。
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
FIGDIR = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures"
plt.rcParams["font.family"] = ["SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
DPI = 330
C_FT, C_FZ, C_RD = "#1f4b52", "#c08a3e", "#9a4a4a"

def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#8a8a8a"); ax.spines[s].set_linewidth(0.7)
    ax.grid(axis="y", color="#eaeaea", lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=3.5, width=0.7, color="#8a8a8a", pad=4, labelsize=10.4)

# E-A 数据效率
fig = plt.figure(figsize=(1750/DPI, 820/DPI), dpi=DPI); fig.patch.set_facecolor("white")
ax = fig.add_axes([0.13, 0.18, 0.82, 0.70])
w = [300, 600, 1715]
ft = [0.877, 0.899, 0.922]; fz = [0.852, 0.862, 0.842]; rd = [0.717, 0.653, 0.675]
ax.plot(w, ft, "o-", color=C_FT, ms=8, lw=1.8, label="微调", mfc="white", mew=1.6)
ax.plot(w, fz, "s--", color=C_FZ, ms=7, lw=1.6, label="冻结", mfc="white", mew=1.4)
ax.plot(w, rd, "^:", color=C_RD, ms=8, lw=1.6, label="随机", mfc="white", mew=1.4)
for x, y in zip(w, ft):
    ax.text(x, y+0.006, "%.3f"%y, ha="center", fontsize=9.6, color=C_FT)
ax.set_xscale("log"); ax.set_xticks(w); ax.set_xticklabels(["300", "600", "1715(C0)"], fontsize=10.8)
ax.set_xlabel("训练窗预算", fontsize=11.6); ax.set_ylabel("综合得分 paper5_full", fontsize=11.6)
ax.set_ylim(0.60, 0.96); ax.legend(fontsize=10.6, frameon=False, loc="lower right")
style(ax)
fig.savefig(os.path.join(FIGDIR, "fig-data-efficiency.png"), dpi=DPI, facecolor="white", bbox_inches="tight", pad_inches=0.06)
print("data-efficiency saved")

# E-B 学习率鲁棒性
fig = plt.figure(figsize=(1750/DPI, 820/DPI), dpi=DPI); fig.patch.set_facecolor("white")
ax = fig.add_axes([0.13, 0.18, 0.82, 0.70])
lr = [1e-3, 5e-4, 1e-4]; xlab = ["1e-3", "5e-4", "1e-4"]
ft = [0.912, 0.899, 0.889]; rd = [0.626, 0.515, 0.887]; rd_n = [2, 1, 3]
xs = np.arange(3)
ax.plot(xs, ft, "o-", color=C_FT, ms=8, lw=1.8, label="微调", mfc="white", mew=1.6)
ax.plot(xs, rd, "^:", color=C_RD, ms=8, lw=1.6, label="随机", mfc="white", mew=1.4)
fz_ref = 0.8885
ax.axhline(fz_ref, color=C_FZ, ls="--", lw=1.7, label="冻结")
ax.text(0.0, fz_ref - 0.025, "冻结 0.889", ha="center", va="top", fontsize=9.4, color=C_FZ)
for x, y, n in zip(xs, rd, rd_n):
    ax.text(x, y-0.022, "%.3f (%d/3)"%(y, n), ha="center", fontsize=9.4, color=C_RD)
for x, y in zip(xs, ft):
    ax.text(x, y+0.008, "%.3f"%y, ha="center", fontsize=9.6, color=C_FT)
ax.set_xticks(xs); ax.set_xticklabels(xlab, fontsize=10.8)
ax.set_xlabel("编码器学习率", fontsize=11.6); ax.set_ylabel("综合得分 paper5（EP100）", fontsize=11.6)
ax.set_ylim(0.45, 0.96)
fig.legend(handles=[ax.lines[0], ax.lines[2], ax.lines[1]],
           loc="upper center", ncol=3, bbox_to_anchor=(0.5, 0.99),
           fontsize=10.6, frameon=False, handlelength=2.2, columnspacing=2.0)
style(ax)
fig.savefig(os.path.join(FIGDIR, "fig-lr-robustness.png"), dpi=DPI, facecolor="white", bbox_inches="tight", pad_inches=0.06)
print("lr-robustness saved")
