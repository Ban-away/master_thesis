# -*- coding: utf-8 -*-
# 满血 FiLM 跨数据集增益森林图：D(开FiLM)-A(关FiLM) 配对均值±std，方案A 实测。
import os, shutil
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\fig-film-gain.png"

# 数据集, D-A均值, std, n, p, 任务
ROWS = [
    ("NCM-DS04（退化）", 0.0642, 0.0120, 5, 0.00028),
    ("NCM-DS07（退化）", 0.0666, 0.0122, 4, 0.00165),
    ("FDI-DS04（传感器故障）", 0.0159, 0.0076, 5, 0.00954),
]
DS02_REF = 0.0445  # 主线 DS02 D-A, p=0.001

WB, HB, DPI = 1750, 900, 330
fig = plt.figure(figsize=(WB / DPI, HB / DPI), dpi=DPI)
fig.patch.set_facecolor("white")
plt.rcParams["font.family"] = ["SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
ax = fig.add_axes([0.30, 0.16, 0.62, 0.72])

ys = np.arange(len(ROWS))[::-1]
ax.axvline(0.0, color="#bbbbbb", lw=0.9, ls="-", zorder=1)
ax.axvline(DS02_REF, color="#c08a3e", lw=1.2, ls="--", zorder=2)
ax.text(DS02_REF + 0.0015, ys[0] + 0.42, "主线 DS02 +0.0445", fontsize=9.8,
        color="#c08a3e", ha="left", va="center")

for y, (name, m, sd, n, p) in zip(ys, ROWS):
    ax.errorbar(m, y, xerr=sd, fmt="o", ms=9, mfc="#1f4b52", mec="white",
                mew=1.0, ecolor="#1f4b52", elinewidth=1.6, capsize=4, zorder=4)
    ptxt = "p=%.5f" % p if p < 0.001 else "p=%.4f" % p
    ax.text(m + sd + 0.004, y, "+%.4f±%.4f (n=%d, %s)" % (m, sd, n, ptxt),
            fontsize=10.2, va="center", ha="left", color="#222222",
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5))

ax.set_yticks(ys)
ax.set_yticklabels([r[0] for r in ROWS], fontsize=11.2)
ax.set_xlabel("FiLM 增益 D−A（paper5_full）", fontsize=11.6)
ax.set_xlim(-0.012, 0.115)
ax.set_ylim(-0.6, len(ROWS) - 0.3)
ax.tick_params(axis="both", length=3.5, width=0.7, color="#8a8a8a", pad=4, labelsize=10.4)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color("#8a8a8a"); ax.spines[s].set_linewidth(0.7)
ax.grid(axis="x", color="#eaeaea", lw=0.6, zorder=0)
ax.set_axisbelow(True)

if os.path.exists(OUT):
    bak = OUT + ".bak_filmgain"
    if not os.path.exists(bak):
        shutil.copyfile(OUT, bak)
fig.savefig(OUT, dpi=DPI, facecolor="white", bbox_inches="tight", pad_inches=0.06)
print("写出:", OUT, os.path.getsize(OUT), "bytes")
