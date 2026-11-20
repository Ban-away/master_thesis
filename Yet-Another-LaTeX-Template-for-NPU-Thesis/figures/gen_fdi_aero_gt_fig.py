import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AUTH = Path(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\03_实验数据")
TSFM = Path(r"D:\Development\paper\code\results\json")
OUT = Path(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\fig-fdi-aero-gt-supplement.png")

formal = json.loads(Path(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\方案与实验\04_实验结果汇总\核心正式实验结果汇总_2026-11-19.json").read_text(encoding="utf-8"))

plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
                     "axes.grid": True, "grid.alpha": 0.25, "axes.grid.axis": "y"})
C1, C2, C3 = "#2166ac", "#d6604d", "#1b9e77"
fig, axes = plt.subplots(1, 3, figsize=(12.6, 3.8), constrained_layout=True)

# (a) FDI 定位
ax = axes[0]
ds = ["DS03", "DS04"]
auc = [formal["fdi_ds03"]["overall"]["auc"], formal["fdi_ds04"]["overall"]["auc"]]
top1 = [formal["fdi_ds03"]["overall"]["top1"], formal["fdi_ds04"]["overall"]["top1"]]
top3 = [formal["fdi_ds03"]["overall"]["top3"], formal["fdi_ds04"]["overall"]["top3"]]
x = np.arange(len(ds)); w = 0.26
for off, vals, c, lab in [(-w, auc, C1, "AUC"), (0, top1, C2, "Top-1"), (w, top3, C3, "Top-3")]:
    b = ax.bar(x + off, vals, w, color=c, label=lab)
    ax.bar_label(b, fmt="%.3f", padding=2, fontsize=7)
ax.set_xticks(x, ds); ax.set_ylim(0, 1.12); ax.set_ylabel("Score")
ax.set_title("(a) FDI obs\u2013truth pairing (oracle upper bound)", loc="left", fontweight="bold")
ax.legend(fontsize=7, loc="upper left", ncols=3)

# (b) Aero 噪声/跨个体
ax = axes[1]
eb = json.loads((TSFM / "AeroEngine" / "engineB_E3_residual.json").read_text(encoding="utf-8"))
ebn3 = json.loads((TSFM / "AeroEngine" / "engineB_noise3_E3_residual.json").read_text(encoding="utf-8"))
conds = ["Noise0", "Noise2", "EngineB", "EngineB\nNoise3"]
win = [formal["aero_noise0"]["window_level"]["auc"], formal["aero_noise2"]["window_level"]["auc"],
       eb["window_level"]["auc"], ebn3["window_level"]["auc"]]
fli = [formal["aero_noise0"]["flight_level"]["auc"], formal["aero_noise2"]["flight_level"]["auc"],
       eb["flight_level"]["auc"], ebn3["flight_level"]["auc"]]
x = np.arange(len(conds)); w = 0.36
b1 = ax.bar(x - w/2, win, w, color=C1, label="Window AUC")
b2 = ax.bar(x + w/2, fli, w, color=C2, label="Flight AUC")
ax.bar_label(b1, fmt="%.3f", padding=2, fontsize=7)
ax.bar_label(b2, fmt="%.3f", padding=2, fontsize=7)
ax.set_xticks(x, conds); ax.set_ylim(0, 1.18); ax.set_ylabel("AUC")
ax.set_title("(b) AeroEngine E3 paired residual robustness", loc="left", fontweight="bold")
ax.legend(fontsize=7, loc="upper left", ncols=2)

# (c) GT 分目标动态增益
ax = axes[2]
gt = pd.read_csv(TSFM / "GT_SysID" / "by_target.csv")
targets = gt["target"].tolist(); gains = gt["gain_no_driver_mean"].tolist()
b = ax.bar(targets, gains, 0.55, color=C3)
ax.bar_label(b, fmt="%.3f", padding=2, fontsize=7)
ax.set_ylim(0, 0.42); ax.set_ylabel("Mean NRMSE gain")
ax.set_title("(c) GT-SysID dynamic-history gain (30 traj.)", loc="left", fontweight="bold")

fig.savefig(OUT, dpi=220, bbox_inches="tight")
print(OUT)
