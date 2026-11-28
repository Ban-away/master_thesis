# -*- coding: utf-8 -*-
# 三态头LR鲁棒性曲线(格式仿照图5-6 gen_ea_eb_figs.py E-B段)。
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

fig = plt.figure(figsize=(1750/DPI, 820/DPI), dpi=DPI); fig.patch.set_facecolor("white")
ax = fig.add_axes([0.13, 0.18, 0.82, 0.70])
xlab = ["1e-3", "5e-3", "1e-2"]
ft = [0.8940, 0.8539, 0.8520]; ft_n = [3, 3, 2]
rd = [0.8849, 0.8669, 0.7935]; rd_n = [3, 3, 1]
fz = [0.8938, 0.8885, 0.8961]; fz_n = [3, 3, 3]
xs = np.arange(3)
ax.plot(xs, ft, "o-", color=C_FT, ms=8, lw=1.8, label="微调", mfc="white", mew=1.6)
ax.plot(xs, rd, "^:", color=C_RD, ms=8, lw=1.6, label="从头", mfc="white", mew=1.4)
ax.plot(xs, fz, "s--", color=C_FZ, ms=7, lw=1.6, label="冻结（3/3 全收敛）", mfc="white", mew=1.4)
for x, y, n in zip(xs, rd, rd_n):
    ax.text(x, y-0.022, "%.3f (%d/3)"%(y, n), ha="center", fontsize=9.4, color=C_RD)
for x, y, n in zip(xs, ft, ft_n):
    ax.text(x, y+0.008, "%.3f (%d/3)"%(y, n), ha="center", fontsize=9.6, color=C_FT)
for x, y in zip(xs, fz):
    ax.text(x, y+0.008, "%.3f"%y, ha="center", fontsize=9.6, color=C_FZ)
ax.set_xticks(xs); ax.set_xticklabels(xlab, fontsize=10.8)
ax.set_xlabel("检测头学习率", fontsize=11.6); ax.set_ylabel("综合得分 paper5（EP100）", fontsize=11.6)
ax.set_ylim(0.74, 0.96); ax.legend(fontsize=10.6, frameon=False, loc="lower left")
style(ax)
fig.savefig(os.path.join(FIGDIR, "fig-hlr-threestate.png"), dpi=DPI, facecolor="white", bbox_inches="tight", pad_inches=0.06)
print("hlr-threestate saved")
