"""图 2-2：N-CMAPSS 十四通道的物理类型构成（重绘）。
按版面最终宽度 5.9 in 绘制；四条色带等宽等高、右缘对齐，通道名写在色带内，
物理含义置于固定说明列；原图底部的通栏说明句移入 LaTeX 图注。
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig-sensor-channels.png")

FIG_W, FIG_H = 5.9, 1.98
fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=300)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

COLORS = ["#D2762B", "#4C8C4A", "#3B6DA8", "#7B5AA6"]
GROUPS = [
    ("温度", "4 路", "T24 · T30 · T48 · T50", "压气机与涡轮各出口总温"),
    ("压力", "7 路", "P2 · P15 · P21 · P24 · Ps30 · P40 · P50", "沿气路逐级静压，反映通流能力与流阻"),
    ("转速", "2 路", "Nf · Nc", "风扇与核心机转速，刻画运行点"),
    ("流量", "1 路", "Wf", "燃油供给量，反映负荷需求"),
]

LAB_X0, LAB_X1 = 0.018, 0.158
BAR_X0, BAR_X1 = 0.170, 0.672
NOTE_X = 0.692
BAR_H = 0.150
YS = [0.808, 0.588, 0.368, 0.148]

CHECKS = []

for (name, cnt, chans, note), color, y in zip(GROUPS, COLORS, YS):
    ax.add_patch(patches.FancyBboxPatch(
        (LAB_X0, y - BAR_H / 2), LAB_X1 - LAB_X0, BAR_H,
        boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=0.012),
        ec="none", fc=color, alpha=0.14, zorder=1))
    ax.text((LAB_X0 + LAB_X1) / 2, y + 0.032, name, ha="center", va="center",
            fontsize=9.2, color=color, fontweight="bold", zorder=3)
    ax.text((LAB_X0 + LAB_X1) / 2, y - 0.036, cnt, ha="center", va="center",
            fontsize=7.4, color="#444444", zorder=3)

    ax.add_patch(patches.FancyBboxPatch(
        (BAR_X0, y - BAR_H / 2), BAR_X1 - BAR_X0, BAR_H,
        boxstyle=patches.BoxStyle("Round", pad=0, rounding_size=0.012),
        ec="none", fc=color, zorder=2))
    t = ax.text((BAR_X0 + BAR_X1) / 2, y, chans, ha="center", va="center",
                fontsize=7.8, color="white", zorder=3)
    CHECKS.append((t, BAR_X0 + 0.010, BAR_X1 - 0.010, f"带:{name}"))

    t = ax.text(NOTE_X, y, note, ha="left", va="center",
                fontsize=7.2, color="#555555", zorder=3)
    CHECKS.append((t, NOTE_X, 0.995, f"注:{name}"))

fig.canvas.draw()
renderer = fig.canvas.get_renderer()
bad = []
for t, x0, x1, tag in CHECKS:
    bb = t.get_window_extent(renderer=renderer)
    if bb.width / fig.dpi > (x1 - x0) * FIG_W:
        bad.append((tag, round(bb.width / fig.dpi, 3), round((x1 - x0) * FIG_W, 3)))

print(f"宽度校验：{len(CHECKS)} 条")
if bad:
    for b in bad:
        print("   !!", b)
    plt.close(fig)
    sys.exit(1)
print("全部在界内")

fig.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("done ->", OUT)
