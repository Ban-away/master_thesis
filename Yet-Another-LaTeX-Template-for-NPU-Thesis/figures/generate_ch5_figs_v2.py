# -*- coding: utf-8 -*-
"""第 5 章结果图升级版（三面板分组条形 / 消融显著性双面板 / 子集三指标面板）。
数据严格取自论文表 5-2、表 5-4、表 5-5 与 5.1.5、5.2、5.3 节正文，不引入任何新数值。"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.size"] = 10
plt.rcParams["axes.linewidth"] = 0.8
plt.rcParams["xtick.major.width"] = 0.8
plt.rcParams["ytick.major.width"] = 0.8

C_TRAD = "#8FA6C4"   # 传统统计与距离方法
C_DL = "#DD8452"     # 深度自编码器
C_OURS = "#B5444A"   # 本文
C_GREY = "#9A9A9A"

# ============================================================
# 图 5-2：十一方法 × 三指标（三面板水平条形）
# ============================================================
methods = ["KNN", "LOF", "IQR", "z-score", "IForest", "OCSVM",
           "CNN-AE", "LSTM-VAE", "LSTM-AE", "MLP-AE", "本文"]
comp = [0.656, 0.636, 0.546, 0.537, 0.534, 0.532, 0.696, 0.550, 0.543, 0.533, 0.901]
f1 = [0.502, 0.503, 0.262, 0.238, 0.235, 0.194, 0.555, 0.255, 0.255, 0.260, 0.890]
aucl = [0.726, 0.679, 0.515, 0.505, 0.504, 0.508, 0.790, 0.540, 0.517, 0.485, 0.986]

# 按综合得分升序排（本文置顶）
order = np.argsort(comp)
methods = [methods[i] for i in order]
comp = [comp[i] for i in order]
f1 = [f1[i] for i in order]
aucl = [aucl[i] for i in order]

colors = []
for m in methods:
    if m == "本文":
        colors.append(C_OURS)
    elif m in ("CNN-AE", "LSTM-VAE", "LSTM-AE", "MLP-AE"):
        colors.append(C_DL)
    else:
        colors.append(C_TRAD)

y = np.arange(len(methods))
fig, axes = plt.subplots(1, 3, figsize=(7.2, 4.9), sharey=True)
panels = [(comp, "(a) 综合得分"), (f1, "(b) $F_1$ 分数"), (aucl, "(c) 晚段 AUC")]

for ax, (vals, ttl) in zip(axes, panels):
    ax.barh(y, vals, height=0.66, color=colors, edgecolor="white", linewidth=0.5)
    for yi, v in zip(y, vals):
        ax.text(v + 0.012, yi, "%.3f" % v, va="center", ha="left", fontsize=8)
    ax.set_xlim(0, 1.18)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_title(ttl, fontsize=10.5, pad=6)
    ax.grid(axis="x", linestyle=":", linewidth=0.6, alpha=0.55)
    ax.set_axisbelow(True)
    # 族分界
    ax.axhline(5.5, color="#B0B0B0", linestyle="--", linewidth=0.7)
    ax.axhline(9.5, color="#B0B0B0", linestyle="--", linewidth=0.7)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

axes[0].set_yticks(y)
axes[0].set_yticklabels(methods, fontsize=9)
axes[1].set_xlabel("指标值", fontsize=9.5, labelpad=6)
fig.subplots_adjust(wspace=0.10, left=0.13, right=0.985, top=0.90, bottom=0.13)
fig.savefig("fig-method-compare.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# ============================================================
# 图 5-4：消融（左：得分与种子波动；右：相对降幅与显著性）
# ============================================================
names = ["完整\n配置", "去重构\n目标", "去变分\n正则", "去工况\n调制", "恢复实例\n归一化"]
means = [0.886, 0.875, 0.870, 0.831, 0.724]
errs = [0.018, 0.017, 0.022, 0.0, 0.0]
bar_col = [C_OURS, C_GREY, C_GREY, C_DL, "#6E8B74"]

fig = plt.figure(figsize=(7.2, 3.5))
gs = fig.add_gridspec(1, 2, width_ratios=[1.45, 1.0], wspace=0.42)

ax1 = fig.add_subplot(gs[0, 0])
x = np.arange(len(names))
ax1.bar(x, means, width=0.58, color=bar_col, edgecolor="white", linewidth=0.6,
        yerr=[e if e > 0 else 0 for e in errs], capsize=3.5,
        error_kw={"elinewidth": 0.9, "ecolor": "#444444"})
for xi, m, e in zip(x, means, errs):
    ax1.text(xi, m + (e if e > 0 else 0) + 0.009, "%.3f" % m,
             ha="center", va="bottom", fontsize=8)
ax1.axhline(0.886, color=C_OURS, linestyle="--", linewidth=0.8, alpha=0.65)
ax1.set_xticks(x)
ax1.set_xticklabels(names, fontsize=9)
ax1.set_ylabel("综合得分", fontsize=9.5)
ax1.set_ylim(0.685, 0.930)
ax1.set_title("(a) 五个配置的综合得分", fontsize=10.5, pad=6)
ax1.grid(axis="y", linestyle=":", linewidth=0.6, alpha=0.55)
ax1.set_axisbelow(True)
for s in ("top", "right"):
    ax1.spines[s].set_visible(False)

# (b) 相对完整配置的降幅
drops = [0.177, 0.070, 0.016, 0.010]
dlabels = ["恢复实例归一化", "去除工况调制", "去除变分正则", "去除重构目标"]
sig = [True, True, False, False]
pv = ["", "", "p=0.24", "p=0.41"]
dcol = [C_DL if s else C_GREY for s in sig]

ax2 = fig.add_subplot(gs[0, 1])
yy = np.arange(len(dlabels))
ax2.barh(yy, drops, height=0.55, color=dcol, edgecolor="white", linewidth=0.5)
for yi, d, p in zip(yy, drops, pv):
    lab = "-%.3f" % d if not p else "-%.3f  (%s)" % (d, p)
    ax2.text(d + 0.006, yi, lab, va="center", ha="left", fontsize=8)
ax2.set_yticks(yy)
ax2.set_yticklabels(dlabels, fontsize=9)
ax2.invert_yaxis()
ax2.set_xlim(0, 0.245)
ax2.set_xlabel("相对完整配置的降幅", fontsize=9.5)
ax2.set_title("(b) 各组件移除后的得分损失", fontsize=10.5, pad=6)
ax2.grid(axis="x", linestyle=":", linewidth=0.6, alpha=0.55)
ax2.set_axisbelow(True)
for s in ("top", "right"):
    ax2.spines[s].set_visible(False)
ax2.text(0.238, 3.35, "灰：差异未达显著（$p>0.05$）", ha="right", va="center",
         fontsize=7.5, color="#666666")

fig.savefig("fig-ablation.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# ============================================================
# 图 5-3：八子集 × 三指标（三面板，共享横轴）
# ============================================================
subsets = ["DS01", "DS02", "DS03", "DS05", "DS06", "DS07", "DS08a", "DS08c"]
s_comp = [0.866, 0.901, 0.858, 0.846, 0.836, 0.850, 0.777, 0.849]
s_f1 = [0.818, 0.890, 0.810, 0.803, 0.788, 0.781, 0.663, 0.864]
s_aucl = [0.980, 0.986, 0.977, 0.975, 0.970, 0.978, 0.936, 0.976]

x = np.arange(len(subsets))
fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.75), sharex=True)
series = [(s_comp, "(a) 综合得分", "#3B6FA8", 0.762, 0.918),
          (s_f1, "(b) $F_1$ 分数", "#C07A45", 0.640, 0.918),
          (s_aucl, "(c) 晚段 AUC", "#4B8B62", 0.925, 0.997)]

for ax, (vals, ttl, col, ylo, yhi) in zip(axes, series):
    ax.axvspan(5.6, 6.4, color="#E8E2D4", alpha=0.55, zorder=0)   # DS08a 区间提示
    ax.plot(x, vals, "o-", color=col, markersize=3.6, linewidth=1.1, zorder=3)
    ax.set_title(ttl, fontsize=10.5, pad=5)
    ax.set_ylim(ylo, yhi)
    ax.set_xlim(-0.55, len(subsets) - 0.45)
    ax.grid(linestyle=":", linewidth=0.6, alpha=0.55)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=8.5)

axes[0].set_xticks(x)
axes[0].set_xticklabels(subsets, rotation=28, ha="right", fontsize=8.5)

# DS08a 最低点标注
axes[1].annotate("0.663", xy=(6, 0.663), xytext=(6.5, 0.700),
                 fontsize=8, color="#8C3B2E",
                 arrowprops=dict(arrowstyle="-", color="#8C3B2E", linewidth=0.7))
axes[0].annotate("0.777", xy=(6, 0.777), xytext=(6.5, 0.815),
                 fontsize=8, color="#8C3B2E",
                 arrowprops=dict(arrowstyle="-", color="#8C3B2E", linewidth=0.7))

fig.subplots_adjust(wspace=0.22, left=0.075, right=0.985, top=0.87, bottom=0.22)
fig.savefig("fig-subsets.png", dpi=300, bbox_inches="tight")
plt.close(fig)

print("chapter5 figs done")
