# -*- coding: utf-8 -*-
"""图 2-x：燃机典型退化形式的传导路径与通道响应（机制示意，不含设备几何）。
文字内容严格对应 2.2.3 节正文：压气机积垢/燃烧室结焦/透平蠕变/轴承磨损 ->
效率与通流能力下降 -> 温度、功率、燃油流量与振动通道的响应，且以水平漂移为载体。"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

fig = plt.figure(figsize=(6.1, 3.75))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

C1_F, C1_E = "#F6E6D6", "#C08A55"
C2_F, C2_E = "#DEE7F2", "#5A7FA8"
C3_F, C3_E = "#E1EDE5", "#5F8B6E"
C_NOTE = "#F3F1EA"

# 列标题
heads = [("部件退化形式", 0.145), ("物理后果", 0.435), ("传感通道响应", 0.735)]
for txt, x in heads:
    ax.text(x, 0.935, txt, ha="center", va="center", fontsize=10, fontweight="bold")

rows = [
    ("压气机流道积垢\n与叶片侵蚀", "通流能力下降\n压气机效率降低", "温度类通道抬升\n（排气温度 $T_{50}$）"),
    ("燃烧室喷嘴结焦\n与火焰筒烧蚀", "燃烧组织破坏\n燃烧效率下降", "温度与流量偏移\n（$T_{50}$、燃油流量）"),
    ("透平叶片蠕变\n热疲劳与高温腐蚀", "气动效率下降\n承压能力降低", "温度与功率变化\n（$T_{50}$、电功率）"),
    ("轴承与齿轮箱\n交变载荷磨损", "机械激励增强\n摩擦损耗上升", "振动类通道抬升\n气路参数响应滞后"),
]

ys = [0.795, 0.628, 0.461, 0.294]
H = 0.126
col_x = [(0.014, 0.262, C1_F, C1_E), (0.304, 0.552, C2_F, C2_E), (0.594, 0.862, C3_F, C3_E)]

for y, row in zip(ys, rows):
    for (x0, x1, fc, ec), txt in zip(col_x, row):
        w = x1 - x0
        ax.add_patch(FancyBboxPatch((x0, y - H / 2), w, H,
                                    boxstyle="round,pad=0.006,rounding_size=0.018",
                                    linewidth=0.9, edgecolor=ec, facecolor=fc, zorder=2))
        ax.text((x0 + x1) / 2, y, txt, ha="center", va="center", fontsize=8.4,
                color="#222222", zorder=3, linespacing=1.45)
    # 跨列箭头
    for x_from, x_to in ((0.266, 0.300), (0.556, 0.590)):
        ax.add_patch(FancyArrowPatch((x_from, y), (x_to, y), arrowstyle="-|>",
                                     mutation_scale=9, linewidth=0.9, color="#8A8A8A", zorder=1))

# 底部传导顺序条
ax.add_patch(FancyBboxPatch((0.014, 0.040), 0.968, 0.162,
                            boxstyle="round,pad=0.006,rounding_size=0.018",
                            linewidth=0.9, edgecolor="#B7AE96", facecolor=C_NOTE, zorder=2))
ax.text(0.030, 0.174, "气路类退化的传导顺序", ha="left", va="center",
        fontsize=8.8, fontweight="bold", color="#5A5240")
ax.text(0.030, 0.108,
        "效率下降 $\\rightarrow$ 温度类通道抬升 $\\rightarrow$ 功率与燃油流量变化     （小时至月级累积，早期与正常波动难以区分）",
        ha="left", va="center", fontsize=8.2, color="#333333")
ax.text(0.030, 0.064,
        "机械类退化以振动为载体，气路参数响应滞后且幅度更小；两类足迹的共同表现在于均值水平漂移，而非方差或波形突变",
        ha="left", va="center", fontsize=7.6, color="#555555")

fig.savefig("fig-degradation-chain.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("mechanism fig done")
