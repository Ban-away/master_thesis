"""生成第 5 章结果图。数据全部取自论文表格（表 5-2、5-3、5-5 与 5.1.5/5.1.6 节），
不引入任何新数值。运行后在当前目录生成四张 png。"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.size"] = 9

# ---------------- 图 1：十一方法对比 ----------------
methods = ["KNN", "LOF", "IQR", "z-score", "IForest", "OCSVM",
           "CNN-AE", "LSTM-VAE", "LSTM-AE", "MLP-AE", "本文"]
comp = [0.656, 0.636, 0.546, 0.537, 0.534, 0.532, 0.696, 0.550, 0.543, 0.533, 0.901]
f1 = [0.502, 0.503, 0.262, 0.238, 0.235, 0.194, 0.555, 0.255, 0.255, 0.260, 0.890]
aucl = [0.726, 0.679, 0.515, 0.505, 0.504, 0.508, 0.790, 0.540, 0.517, 0.485, 0.986]

x = np.arange(len(methods))
w = 0.26
fig, ax = plt.subplots(figsize=(7.4, 3.2), dpi=300)
ax.bar(x - w, comp, w, label="综合得分", color="#4C72B0")
ax.bar(x, f1, w, label="$F_1$", color="#DD8452")
ax.bar(x + w, aucl, w, label="AUC(late)", color="#55A868")
ax.set_xticks(x)
ax.set_xticklabels(methods, rotation=35, ha="right")
ax.set_ylabel("指标值")
ax.set_ylim(0, 1.08)
ax.grid(axis="y", linestyle=":", alpha=0.6)
ax.set_axisbelow(True)
ax.legend(ncol=3, frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig("fig-method-compare.png", bbox_inches="tight")
plt.close(fig)

# ---------------- 图 2：消融对比（5 种子） ----------------
names = ["完整配置", "去重构目标", "去变分正则", "去工况调制", "恢复实例归一化"]
means = [0.886, 0.875, 0.870, 0.831, 0.724]
errs = [0.018, 0.017, 0.022, 0, 0]
colors = ["#55A868", "#8C8C8C", "#8C8C8C", "#DD8452", "#C44E52"]

fig, ax = plt.subplots(figsize=(5.4, 2.9), dpi=300)
bars = ax.bar(names, means, color=colors, width=0.55,
              yerr=[e if e > 0 else 0 for e in errs], capsize=4,
              error_kw={"elinewidth": 0.9, "ecolor": "#333333"})
for b, m in zip(bars, means):
    ax.text(b.get_x() + b.get_width() / 2, m + 0.012, f"{m:.3f}",
            ha="center", va="bottom", fontsize=8)
ax.set_ylabel("综合得分")
ax.set_ylim(0.65, 0.95)
ax.axhline(0.886, color="#55A868", linestyle="--", linewidth=0.8, alpha=0.7)
ax.grid(axis="y", linestyle=":", alpha=0.6)
ax.set_axisbelow(True)
plt.setp(ax.get_xticklabels(), rotation=15, ha="right")
fig.tight_layout()
fig.savefig("fig-ablation.png", bbox_inches="tight")
plt.close(fig)

# ---------------- 图 3：八子集泛化 ----------------
subsets = ["DS01", "DS02", "DS03", "DS05", "DS06", "DS07", "DS08a", "DS08c"]
s_comp = [0.866, 0.901, 0.858, 0.846, 0.836, 0.850, 0.777, 0.849]
s_f1 = [0.818, 0.890, 0.810, 0.803, 0.788, 0.781, 0.663, 0.864]
s_aucl = [0.980, 0.986, 0.977, 0.975, 0.970, 0.978, 0.936, 0.976]

x = np.arange(len(subsets))
fig, ax = plt.subplots(figsize=(6.4, 2.9), dpi=300)
ax.plot(x, s_comp, "o-", label="综合得分", color="#4C72B0", markersize=4, linewidth=1.2)
ax.plot(x, s_f1, "s-", label="$F_1$", color="#DD8452", markersize=4, linewidth=1.2)
ax.plot(x, s_aucl, "^-", label="AUC(late)", color="#55A868", markersize=4, linewidth=1.2)
ax.set_xticks(x)
ax.set_xticklabels(subsets)
ax.set_ylabel("指标值")
ax.set_ylim(0.62, 1.02)
ax.grid(linestyle=":", alpha=0.6)
ax.set_axisbelow(True)
ax.legend(ncol=3, frameon=False, loc="lower left")
fig.tight_layout()
fig.savefig("fig-subsets.png", bbox_inches="tight")
plt.close(fig)

# ---------------- 图 4：训练轮数与预热 ----------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.7), dpi=300)

ep = [300, 400, 500]
ep_score = [0.901, 0.898, 0.833]
ax1.plot(ep, ep_score, "o-", color="#4C72B0", markersize=5, linewidth=1.2)
for e, s in zip(ep, ep_score):
    ax1.annotate(f"{s:.3f}", (e, s), textcoords="offset points", xytext=(0, 7),
                 ha="center", fontsize=8)
ax1.set_xlabel("训练轮数")
ax1.set_ylabel("综合得分")
ax1.set_ylim(0.80, 0.93)
ax1.set_xticks(ep)
ax1.grid(linestyle=":", alpha=0.6)
ax1.set_axisbelow(True)
ax1.set_title("(a) 训练轮数的作用", fontsize=9)

warm = [10, 50]
warm_score = [0.834, 0.846]
ax2.plot(warm, warm_score, "s-", color="#DD8452", markersize=5, linewidth=1.2)
for w_, s in zip(warm, warm_score):
    ax2.annotate(f"{s:.3f}", (w_, s), textcoords="offset points", xytext=(0, 7),
                 ha="center", fontsize=8)
ax2.axhline(0.901, color="#55A868", linestyle="--", linewidth=0.8)
ax2.text(12, 0.905, "无预热 0.901", fontsize=8, color="#55A868")
ax2.set_xlabel("预热轮数")
ax2.set_ylabel("综合得分")
ax2.set_ylim(0.80, 0.93)
ax2.set_xticks(warm)
ax2.grid(linestyle=":", alpha=0.6)
ax2.set_axisbelow(True)
ax2.set_title("(b) 学习率预热的作用", fontsize=9)

fig.tight_layout()
fig.savefig("fig-training.png", bbox_inches="tight")
plt.close(fig)

print("done")
