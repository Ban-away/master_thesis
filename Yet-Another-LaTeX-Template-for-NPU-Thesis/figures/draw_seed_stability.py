# -*- coding: utf-8 -*-
"""重绘 fig-seed-stability.png：综合得分列改用五项口径（0.845-0.901），
其余四列口径无关保持不变。行序 seed 42 在顶、666 在底，与原图一致。"""
import json, os, shutil, statistics
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle

DATA = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\03_实验数据\seed_results_9seeds.json"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\fig-seed-stability.png"

with open(DATA, encoding="utf-8") as f:
    sd = json.load(f)

def c5(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5

ORDER = ("42", "123", "456", "789", "2024", "999", "111", "314", "666")
rows = []
for k in ORDER:
    r = sd[k]
    rows.append({"seed": int(k), "comp": c5(r), "f1": r["f1"],
                 "auc": r["auc_late"], "acc": r["acc"], "fpr": r["fpr"]})

COLS = [("comp", "综合"), ("f1", "F1"), ("auc", "AUC(late)"),
        ("acc", "准确率"), ("fpr", "FPR")]

mat = np.zeros((len(rows), len(COLS)))
for j, (key, _) in enumerate(COLS):
    v = np.array([r[key] for r in rows], dtype=float)
    sign = -1.0 if key == "fpr" else 1.0
    mat[:, j] = np.clip(sign * (v - v.mean()) / v.std(ddof=0), -2.2, 2.2)

WB, HB, DPI = 1958, 1123, 350
fig = plt.figure(figsize=(WB / DPI, HB / DPI), dpi=DPI)
fig.patch.set_facecolor("white")

plt.rcParams["font.family"] = ["SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

CMAP = LinearSegmentedColormap.from_list(
    "teal_ochre",
    ["#9d6b2f", "#c9a878", "#f4efe6", "#ffffff", "#e8eeec", "#b3c6c1", "#7e9d96", "#1f4b52"],
    N=256)

ax_h = fig.add_axes([0.118, 0.175, 0.550, 0.695])
ax_b = fig.add_axes([0.762, 0.175, 0.210, 0.695])

nR, nC = mat.shape
ypos = np.array([nR - 1 - i for i in range(nR)])          # seed 42 -> 最上一格

for i in range(nR):
    y = ypos[i]
    for j in range(nC):
        t = (mat[i, j] + 2.2) / 4.4
        ax_h.add_patch(Rectangle((j, y), 1, 1, facecolor=CMAP(t),
                                 edgecolor="white", linewidth=0.8))
        val = rows[i][COLS[j][0]]
        dark = (t < 0.22) or (t > 0.80)
        ax_h.text(j + 0.5, y + 0.5, "%.3f" % val, ha="center", va="center",
                  fontsize=8.0, color="white" if dark else "#1b1b1b")

ax_h.set_xlim(0, nC)
ax_h.set_ylim(0, nR)
ax_h.set_xticks(np.arange(nC) + 0.5)
ax_h.set_xticklabels([c[1] for c in COLS], fontsize=9.6)
ax_h.set_yticks(ypos + 0.5)
ax_h.set_yticklabels(["seed %d" % r["seed"] for r in rows], fontsize=9.6)
ax_h.tick_params(length=0, pad=5)
for sp in ax_h.spines.values():
    sp.set_visible(False)

ax_h.set_title("(a) 9 个种子的指标指纹（格内原值，按列 z 值着色）",
               fontsize=9.6, pad=15, loc="left")

vals = [r["comp"] for r in rows]
AVG = statistics.mean(vals)
# 点图：位置编码数值，横轴截断不夸大差异（条形图截断基线会把 1.07 倍读成 3 倍）
ax_b.axvline(AVG, color="#8a8a8a", ls=":", lw=0.9, zorder=1)
for y, v in zip(ypos + 0.5, vals):
    ax_b.plot([v], [y], "o", ms=4.6, mfc="#1f4b52", mec="white",
              mew=0.7, zorder=3)
    ax_b.text(v + 0.0022, y, "%.3f" % v, va="center", ha="left", fontsize=8.4)
ax_b.text(AVG, nR - 0.06, "均值 %.3f" % AVG, fontsize=7.2, color="#666666",
          ha="left", va="bottom", rotation=0)
ax_b.set_xlim(0.82, 0.932)
ax_b.set_ylim(0, nR)
ax_b.set_yticks([])
ax_b.set_xticks([0.82, 0.85, 0.88, 0.91])
ax_b.set_xticklabels(["0.82", "0.85", "0.88", "0.91"], fontsize=8.2)
ax_b.tick_params(axis="x", length=3.0, width=0.6, color="#8a8a8a", pad=3)
for s in ("top", "right", "left"):
    ax_b.spines[s].set_visible(False)
ax_b.spines["bottom"].set_color("#8a8a8a")
ax_b.spines["bottom"].set_linewidth(0.6)
ax_b.set_title("(b) 综合", fontsize=10.0, pad=15, loc="left")

BAKP = OUT + ".bak_seedcal"
if not os.path.exists(BAKP):
    shutil.copyfile(OUT, BAKP)
fig.savefig(OUT, dpi=DPI, facecolor="white", bbox_inches="tight", pad_inches=0.05)
print("写出:", OUT, os.path.getsize(OUT), "bytes")
print("综合列 %.4f–%.4f 均值 %.4f" % (min(vals), max(vals), statistics.mean(vals)))
