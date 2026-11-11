"""生成图 2-2：N-CMAPSS 十四通道的物理类型构成与测点来源。
四类分组纵向排列；实心块为剖面直接测点（8 个），虚框浅底为测点换算派生量（6 个）。
通道与类型划分依据 N-CMAPSS 官方说明与图 2-1 剖面标注，不引入任何数值。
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

# (类型名, 主色, [(通道, 是否剖面直接测点), ...])
groups = [
    ("转速", "#4C72B0", [("Nc", 1), ("Nf", 1), ("NRc", 0), ("NRf", 0)]),
    ("压力", "#55A868", [("P30", 1), ("Ps30", 1), ("epr", 0)]),
    ("温度", "#DD8452", [("T24", 1), ("T30", 1), ("T50", 1)]),
    ("流量与热力", "#8172B3", [("W31", 1), ("Bd", 0), ("Bx", 0), ("phi", 0)]),
]


def mix(c, k=0.14):
    """把颜色向白色混合，得到浅底色。"""
    h = c.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return "#%02X%02X%02X" % (int((r * k + (1 - k)) * 255),
                              int((g * k + (1 - k)) * 255),
                              int((b * k + (1 - k)) * 255))


fig, ax = plt.subplots(figsize=(6.4, 2.85), dpi=300)
ax.set_xlim(-0.12, 4.12)
ax.set_ylim(0.26, 4.20)
ax.axis("off")

W, H = 0.80, 0.46
for gi, (name, color, items) in enumerate(groups):
    x0 = gi + 0.10
    ytop = 3.62
    ax.add_patch(FancyBboxPatch((x0, ytop), W, H,
                                boxstyle="round,pad=0,rounding_size=0.07",
                                facecolor=color, edgecolor="none"))
    ax.text(x0 + W / 2, ytop + H / 2, "{}·{}".format(name, len(items)),
            ha="center", va="center", color="white", fontsize=9.5)

    for j, (ch, direct) in enumerate(items):
        y = ytop - 0.20 - (j + 1) * 0.56
        if direct:
            ax.add_patch(FancyBboxPatch((x0, y), W, H,
                                        boxstyle="round,pad=0,rounding_size=0.09",
                                        facecolor=color, edgecolor="none"))
            ax.text(x0 + W / 2, y + H / 2, ch, ha="center", va="center",
                    color="white", fontsize=10)
        else:
            ax.add_patch(FancyBboxPatch((x0, y), W, H,
                                        boxstyle="round,pad=0,rounding_size=0.09",
                                        facecolor=mix(color),
                                        edgecolor=color, linewidth=0.9,
                                        linestyle=(0, (3, 2)))
                       )
            ax.text(x0 + W / 2, y + H / 2, ch, ha="center", va="center",
                    color=color, fontsize=10)

# 图例：实心=直接测点，虚框=派生量
ly = 0.40
ax.add_patch(FancyBboxPatch((0.18, ly), 0.42, 0.26,
                            boxstyle="round,pad=0,rounding_size=0.07",
                            facecolor="#6E6E6E", edgecolor="none"))
ax.text(0.70, ly + 0.13, "实心色块：剖面直接测点（8 个）", ha="left", va="center",
        fontsize=8.5, color="#2B2B2B")
ax.add_patch(FancyBboxPatch((2.16, ly), 0.42, 0.26,
                            boxstyle="round,pad=0,rounding_size=0.07",
                            facecolor=mix("#6E6E6E", 0.10),
                            edgecolor="#6E6E6E", linewidth=0.9,
                            linestyle=(0, (3, 2)))
        )
ax.text(2.68, ly + 0.13, "虚线框：测点换算派生量（6 个）", ha="left", va="center",
        fontsize=8.5, color="#2B2B2B")

fig.tight_layout(pad=0.4)
fig.savefig(OUT, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("done")
