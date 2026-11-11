"""生成图 2-2：N-CMAPSS 十四通道的物理类型构成与气路截面分布。
按真实实验输入（14 个原始物理测点，不含派生量）绘制，四类横排、组内通道横向排列。
运行后在本目录生成 fig-sensor-channels.png。
"""
import matplotlib
matplotlib.use("Agg")
import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig-sensor-channels.png")

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

# (类型名, 主色, 通道列表, 截面位置说明)
groups = [
    ("温度", "#DD8452", ["T24", "T30", "T48", "T50"], "压气机与涡轮各出口总温"),
    ("压力", "#55A868", ["P2", "P15", "P21", "P24", "Ps30", "P40", "P50"], "沿气路逐级静压"),
    ("转速", "#4C72B0", ["Nf", "Nc"], "风扇与核心机转速"),
    ("流量", "#8172B3", ["Wf"], "燃油供给量"),
]

BW, BH = 0.58, 0.50      # 通道块宽高
GAP = 0.07               # 块间距
X0 = 1.12                # 块起始横坐标
ROW_H = 0.72             # 行距
YTOP = 2.62              # 首行基线

fig, ax = plt.subplots(figsize=(6.4, 3.0), dpi=300)
ax.set_xlim(0, 5.95)
ax.set_ylim(0, 3.15)
ax.axis("off")

for i, (name, color, items, desc) in enumerate(groups):
    y = YTOP - i * ROW_H
    # 左侧类型标签
    ax.add_patch(FancyBboxPatch((0.02, y), 0.20, BH,
                                boxstyle="round,pad=0,rounding_size=0.05",
                                facecolor=color, edgecolor="none"))
    ax.text(0.34, y + BH / 2 + 0.06, name, ha="left", va="center",
            color=color, fontsize=11)
    ax.text(0.34, y + BH / 2 - 0.16, "{} 路".format(len(items)), ha="left",
            va="center", color="#6B6B6B", fontsize=8.2)
    # 右侧通道块
    for j, ch in enumerate(items):
        x = X0 + j * (BW + GAP)
        ax.add_patch(FancyBboxPatch((x, y), BW, BH,
                                    boxstyle="round,pad=0,rounding_size=0.07",
                                    facecolor=color, edgecolor="none"))
        ax.text(x + BW / 2, y + BH / 2, ch, ha="center", va="center",
                color="white", fontsize=9.5)
    # 行末截面说明
    xend = X0 + len(items) * (BW + GAP)
    ax.text(xend + 0.08, y + BH / 2, desc, ha="left", va="center",
            color="#7A7A7A", fontsize=8.2)

# 底部注：全部为物理测点
ax.text(0.02, 0.16, "十四路均为布置在气路与转子上的物理测点，不含由测点换算得到的派生量",
        ha="left", va="center", color="#3A3A3A", fontsize=8.5)

fig.tight_layout(pad=0.3)
fig.savefig(OUT, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("done ->", OUT)
