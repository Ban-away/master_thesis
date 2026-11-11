# -*- coding: utf-8 -*-
"""第 5 章结果图 v3：修正标签重叠、条形截断与假误差棒。数据同论文表格，无新增数值。"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.size"] = 10
plt.rcParams["axes.linewidth"] = 0.8

C_TRAD, C_DL, C_OURS, C_GREY = "#8FA6C4", "#DD8452", "#B5444A", "#8C8C8C"

# ---------------- 图 5-2 ----------------
methods = ["KNN", "LOF", "IQR", "z-score", "IForest", "OCSVM",
           "CNN-AE", "LSTM-VAE", "LSTM-AE", "MLP-AE", "本文"]
comp = [0.656, 0.636, 0.546, 0.537, 0.534, 0.532, 0.696, 0.550, 0.543, 0.533, 0.901]
f1 = [0.502, 0.503, 0.262, 0.238, 0.235, 0.194, 0.555, 0.255, 0.255, 0.260, 0.890]
aucl = [0.726, 0.679, 0.515, 0.505, 0.504, 0.508, 0.790, 0.540, 0.517, 0.485, 0.986]

order = np.argsort(comp)
methods = [methods[i] for i in order]
vals_all = [[v[i] for i in order] for v in (comp, f1, aucl)]

colors = [C_OURS if m == "本文"
          else C_DL if m in ("CNN-AE", "LSTM-VAE", "LSTM-AE", "MLP-AE")
          else C_TRAD for m in methods]

y = np.arange(len(methods))
fig, axes = plt.subplots(1, 3, figsize=(7.2, 4.85), sharey=True)
for ax, vals, ttl in zip(axes, vals_all, ["(a) 综合得分", "(b) $F_1$ 分数", "(c) 晚段 AUC"]):
    ax.barh(y, vals, height=0.64, color=colors, edgecolor="white", linewidth=0.5)
    for yi, v in zip(y, vals):
        ax.text(v + 0.013, yi, "%.3f" % v, va="center", ha="left", fontsize=8)
    ax.set_xlim(0, 1.20)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_title(ttl, fontsize=10.5, pad=6)
    ax.grid(axis="x", linestyle=":", linewidth=0.55, alpha=0.5)
    ax.set_axisbelow(True)
    ax.axhline(9.52, color="#999999", linestyle="--", linewidth=0.7)  # 本文与其他方法分界
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

axes[0].set_yticks(y)
axes[0].set_yticklabels(methods, fontsize=9)
axes[1].set_xlabel("指标值", fontsize=9.5, labelpad=6)
fig.subplots_adjust(wspace=0.10, left=0.13, right=0.985, top=0.90, bottom=0.13)
fig.savefig("fig-method-compare.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# ---------------- 图 5-4 ----------------
names = ["完整\n配置", "去重构\n目标", "去变分\n正则", "去工况\n调制", "恢复实例\n归一化"]
means = [0.886, 0.875, 0.870, 0.831, 0.724]
errs = [0.018, 0.017, 0.022, 0.0, 0.0]        # 0 表示单次运行、无种子波动

fig = plt.figure(figsize=(7.2, 3.45))
gs = fig.add_gridspec(1, 2, width_ratios=[1.5, 1.0], wspace=0.40)

ax1 = fig.add_subplot(gs[0, 0])
x = np.arange(len(names))
for xi, m, e, nm in zip(x, means, errs, names):
    col = C_OURS if "完整" in nm else (C_DL if ("工况" in nm or "归一化" in nm) else C_GREY)
    if e > 0:
        ax1.errorbar(xi, m, yerr=e, fmt="o", color=col, markersize=7.5,
                     capsize=4, elinewidth=1.0, capthick=1.0, zorder=3)
        ax1.text(xi, m + e + 0.006, "%.3f" % m, ha="center", va="bottom", fontsize=8)
    else:
        ax1.plot(xi, m, marker="s", color=col, markersize=6.8, linestyle="none",
                 markerfacecolor="white", markeredgewidth=1.3, zorder=3)
        ax1.text(xi, m + 0.014, "%.3f" % m, ha="center", va="bottom", fontsize=8)

ax1.axhline(0.886, color=C_OURS, linestyle="--", linewidth=0.8, alpha=0.6)
ax1.set_xticks(x)
ax1.set_xticklabels(names, fontsize=9)
ax1.set_ylabel("综合得分", fontsize=9.5)
ax1.set_ylim(0.700, 0.935)
ax1.set_xlim(-0.55, len(names) - 0.45)
ax1.set_title("(a) 五个配置的综合得分与种子波动", fontsize=10.5, pad=6)
ax1.grid(axis="y", linestyle=":", linewidth=0.55, alpha=0.5)
ax1.set_axisbelow(True)
for s in ("top", "right"):
    ax1.spines[s].set_visible(False)

losses = [0.177, 0.070, 0.016, 0.010]
dlabels = ["恢复实例归一化", "去除工况调制", "去除变分正则", "去除重构目标"]
pv = ["", "", "p=0.24", "p=0.41"]
sig = [True, True, False, False]
dcol = [C_DL if s else C_GREY for s in sig]

ax2 = fig.add_subplot(gs[0, 1])
yy = np.arange(len(dlabels))
ax2.barh(yy, losses, height=0.52, color=dcol, edgecolor="white", linewidth=0.5)
for yi, d, p in zip(yy, losses, pv):
    lab = "%.3f" % d if not p else "%.3f (%s)" % (d, p)
    ax2.text(d + 0.007, yi, lab, va="center", ha="left", fontsize=8)
ax2.set_yticks(yy)
ax2.set_yticklabels(dlabels, fontsize=9)
ax2.invert_yaxis()
ax2.set_xlim(0, 0.245)
ax2.set_xlabel("相对各自基准的得分损失", fontsize=9.5)
ax2.set_title("(b) 各组件移除后的得分损失", fontsize=10.5, pad=6)
ax2.text(0.975, 0.045, "基准：前两项 0.901，后两项 0.886",
         transform=ax2.transAxes, ha="right", va="bottom",
         fontsize=7.0, color="#555555")
ax2.grid(axis="x", linestyle=":", linewidth=0.55, alpha=0.5)
ax2.set_axisbelow(True)
for s in ("top", "right"):
    ax2.spines[s].set_visible(False)

fig.savefig("fig-ablation.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# ---------------- 图 5-3 ----------------
subsets = ["DS01", "DS02", "DS03", "DS05", "DS06", "DS07", "DS08a", "DS08c"]
s_comp = [0.866, 0.901, 0.858, 0.846, 0.836, 0.850, 0.777, 0.849]
s_f1 = [0.818, 0.890, 0.810, 0.803, 0.788, 0.781, 0.663, 0.864]
s_aucl = [0.980, 0.986, 0.977, 0.975, 0.970, 0.978, 0.936, 0.976]

x = np.arange(len(subsets))
fig, axes = plt.subplots(1, 3, figsize=(6.2, 2.85), sharex=True)
series = [(s_comp, "(a) 综合得分", "#3B6FA8", 0.745, 0.920),
          (s_f1, "(b) $F_1$ 分数", "#C07A45", 0.628, 0.918),
          (s_aucl, "(c) 晚段 AUC", "#4B8B62", 0.925, 0.997)]

for k, (ax, (vals, ttl, col, ylo, yhi)) in enumerate(zip(axes, series)):
    ax.axvline(6, color="#B08968", linestyle=":", linewidth=0.9, alpha=0.75)
    ax.plot(x, vals, "o-", color=col, markersize=3.8, linewidth=1.1, zorder=3)
    ax.set_title(ttl, fontsize=10.5, pad=5)
    ax.set_ylim(ylo, yhi)
    ax.set_xlim(-0.55, len(subsets) - 0.45)
    ax.grid(linestyle=":", linewidth=0.55, alpha=0.5)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", labelsize=9)
    if k > 0:
        ax.tick_params(labelbottom=False)   # 仅左面板显示子集名，避免重叠

axes[0].set_xticks(x)
axes[0].set_xticklabels(subsets, rotation=45, ha="right", fontsize=8.5)

# 最低点数值标注在点下方，避开折线
axes[1].text(6, 0.650, "0.663", ha="center", va="top", fontsize=9, color="#8C3B2E")
axes[0].text(6, 0.764, "0.777", ha="center", va="top", fontsize=9, color="#8C3B2E")

fig.subplots_adjust(wspace=0.20, left=0.075, right=0.985, top=0.87, bottom=0.21)
fig.savefig("fig-subsets.png", dpi=300, bbox_inches="tight")
plt.close(fig)

print("v3 done")
