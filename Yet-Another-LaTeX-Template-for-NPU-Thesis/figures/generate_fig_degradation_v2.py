# -*- coding: utf-8 -*-
"""图 2-5：燃机典型退化形式的传导路径与通道响应（v2）。
相对 v1 的改动：删去底部通栏说明条，三列改为等宽等距，整体呈规整的 3×4 矩阵；
原先写在图内的两句说明移入图注。运行后在本目录生成 fig-degradation-chain.png。
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig-degradation-chain.png")

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

fig = plt.figure(figsize=(6.4, 3.15), dpi=300)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

C1_F, C1_E = "#F6E6D6", "#C08A55"
C2_F, C2_E = "#DEE7F2", "#5A7FA8"
C3_F, C3_E = "#E1EDE5", "#5F8B6E"

COL_W = 0.280
GAP = 0.035
X0 = 0.045
COLS = [
    (X0, C1_F, C1_E),
    (X0 + COL_W + GAP, C2_F, C2_E),
    (X0 + 2 * (COL_W + GAP), C3_F, C3_E),
]
H = 0.145
YS = [0.755, 0.580, 0.405, 0.230]

heads = ["部件退化形式", "物理后果", "传感通道响应"]
for i, txt in enumerate(heads):
    ax.text(X0 + i * (COL_W + GAP) + COL_W / 2, 0.910, txt,
            ha="center", va="center", fontsize=10.5, fontweight="bold", color="#333333")

rows = [
    ("压气机流道积垢\n与叶片侵蚀", "通流能力下降\n压气机效率降低", "温度类通道抬升\n（排气温度 $T_{50}$）"),
    ("燃烧室喷嘴结焦\n与火焰筒烧蚀", "燃烧组织破坏\n燃烧效率下降", "温度与流量偏移\n（$T_{50}$、燃油流量）"),
    ("透平叶片蠕变\n热疲劳与高温腐蚀", "气动效率下降\n承压能力降低", "温度与功率变化\n（$T_{50}$、电功率）"),
    ("轴承与齿轮箱\n交变载荷磨损", "机械激励增强\n摩擦损耗上升", "振动类通道抬升\n气路参数响应滞后"),
]

for y, row in zip(YS, rows):
    for (x, fc, ec), txt in zip(COLS, row):
        ax.add_patch(FancyBboxPatch((x, y - H / 2), COL_W, H,
                                    boxstyle="round,pad=0.006,rounding_size=0.018",
                                    linewidth=0.9, edgecolor=ec, facecolor=fc, zorder=2))
        ax.text(x + COL_W / 2, y, txt, ha="center", va="center", fontsize=9.2,
                color="#222222", zorder=3, linespacing=1.5)
    for k in range(2):
        x_from = X0 + k * (COL_W + GAP) + COL_W + 0.006
        x_to = X0 + (k + 1) * (COL_W + GAP) - 0.006
        ax.add_patch(FancyArrowPatch((x_from, y), (x_to, y), arrowstyle="-|>",
                                     mutation_scale=10, linewidth=0.9, color="#8A8A8A", zorder=1))

fig.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("done ->", OUT)
