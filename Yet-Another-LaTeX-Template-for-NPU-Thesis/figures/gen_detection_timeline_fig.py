# -*- coding: utf-8 -*-
# 退化识别时序图(论文风格,仿gen_ea_eb_figs.py):全寿命百分比轴,早/晚段划分+RUL标注。
import numpy as np, glob, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
root = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文"
f = [x for x in glob.glob(os.path.join(root, "**", "attn_eval_data.npz"), recursive=True) if "site-packages" not in x][0]
d = np.load(f, allow_pickle=True)
vs = d["val_scores_max"]; ts = d["test_scores_max"]; y = d["test_y"]; yl = d["test_yl"]; u = d["test_units"]
thr = np.percentile(vs, 99)
plt.rcParams["font.family"] = ["SimHei", "DejaVu Sans"]; plt.rcParams["axes.unicode_minus"] = False
DPI = 330
C_SCORE, C_THR, C_ON, C_LATE = "#1f4b52", "#c08a3e", "#4a7a4a", "#9a4a4a"
def style(ax):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    for s in ("left", "bottom"): ax.spines[s].set_color("#8a8a8a"); ax.spines[s].set_linewidth(0.7)
    ax.grid(axis="y", color="#eaeaea", lw=0.6, zorder=0); ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=3.5, width=0.7, color="#8a8a8a", pad=4, labelsize=10.4)
units = [11, 14, 15, 20]
fig, axes = plt.subplots(4, 1, figsize=(1750/DPI, 1620/DPI), dpi=DPI)
fig.patch.set_facecolor("white")
for ax, un in zip(axes, units):
    m = u == un; s = ts[m]; yy = y[m]; ll = yl[m]; n = len(s)
    pct = np.arange(n) / n * 100; early = yy & ~ll
    onset = int(np.argmax(yy)); late = int(np.argmax(ll))
    on_pct = onset/n*100; late_pct = late/n*100
    ax.fill_between(pct, 1e-5, s.max()*2, where=~yy, color="#e8f0e8", alpha=0.6, zorder=0)
    ax.fill_between(pct, 1e-5, s.max()*2, where=early, color="#fff3cd", alpha=0.75, zorder=0)
    ax.fill_between(pct, 1e-5, s.max()*2, where=ll, color="#f8d7da", alpha=0.75, zorder=0)
    ax.plot(pct, np.maximum(s, 1e-5), color=C_SCORE, lw=0.8, zorder=3)
    ax.axhline(thr, color=C_THR, ls="--", lw=1.3, zorder=4)
    ax.axvline(on_pct, color=C_ON, ls=":", lw=1.4, zorder=5)
    ax.axvline(late_pct, color=C_LATE, ls=":", lw=1.4, zorder=5)
    ax.text(on_pct+0.6, s.max()*1.4, f"退化起点 {on_pct:.0f}%", fontsize=9.4, color=C_ON, va="top")
    ax.text(late_pct+0.6, s.max()*1.4, f"晚段起点 {late_pct:.0f}%（RUL 减半）", fontsize=9.4, color=C_LATE, va="top")
    ax.set_yscale("log"); ax.set_xlim(0, 100); ax.set_ylim(1e-4, s.max()*2.6)
    ax.set_ylabel(f"机组 {un} 异常分数", fontsize=11.6); style(ax)
    er = (s[early] >= thr).mean() if early.any() else 0
    ax.set_title(f"机组 {un}：早期越线率 {er:.0%}，晚期 100%", fontsize=10.4, loc="left", color="#333333")
axes[-1].set_xlabel("全寿命进度（%）", fontsize=11.6)
handles = [Patch(color="#e8f0e8", label="健康段"), Patch(color="#fff3cd", label="早期退化"),
           Patch(color="#f8d7da", label="晚期退化"),
           plt.Line2D([], [], color=C_THR, ls="--", lw=1.3, label=f"P99 阈值={thr:.4f}"),
           plt.Line2D([], [], color=C_ON, ls=":", lw=1.4, label="退化起点"),
           plt.Line2D([], [], color=C_LATE, ls=":", lw=1.4, label="晚段起点")]
fig.legend(handles=handles, loc="lower center", ncol=6, fontsize=10.6, frameon=False, bbox_to_anchor=(0.5, -0.004))
fig.suptitle("退化识别时序：晚期为退化后半程（RUL 低于退化跨度一半），早期部分检出", fontsize=12, color="#222222")
fig.tight_layout(rect=[0, 0.035, 1, 0.965])
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig-detection-timeline.png")
fig.savefig(out, dpi=DPI, facecolor="white", bbox_inches="tight", pad_inches=0.06)
print("saved", out)
