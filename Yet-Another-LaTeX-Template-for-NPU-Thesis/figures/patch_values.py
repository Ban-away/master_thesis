# -*- coding: utf-8 -*-
"""统一 3 处超参数值到 corrected_ranking.json 的 composite_5，并修正 β 段落的方向逻辑。"""
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_ars2"

with open(TEX, "r", encoding="utf-8") as f:
    s = f.read()

shutil.copyfile(TEX, BAK)

PATCHES = [
    # 1. Huber 0.885 -> 0.892（loss_huber composite_5 = 0.8919）
    ("在统一配置下，MSE 重构的综合得分为 0.896，Huber 为 0.885，MAE 取得最优综合得分 0.901。",
     "在统一配置下，MSE 重构的综合得分为 0.896，Huber 为 0.892，MAE 取得最优综合得分 0.901。"),

    # 2. 正文第二处 Huber 0.885 -> 0.892
    ("实测综合得分为 0.885，低于 MAE 的 0.901。",
     "实测综合得分为 0.892，低于 MAE 的 0.901。"),

    # 3. β 段：数值 0.813 -> 0.804，并修正方向逻辑（5e-4 是更弱正则，下降说明过弱也不好）
    ("对照实验显示 $\\beta = 5 \\times 10^{-4}$ 时综合得分降至 0.813，说明在本文框架中 KL 正则并非越强越好，弱正则配合重参数化随机性是更优的组合。",
     "对照实验显示 $\\beta$ 偏离该取值时两侧均下降：降至 $5 \\times 10^{-4}$ 时为 0.804，升至 $10^{-2}$ 时为 0.874，说明 KL 正则存在最优区间，过弱则隐空间缺少必要约束、过强则挤压重构保真。"),

    # 4. 循环退火 0.888 -> 0.892（kl_anneal_cyclical composite_5 = 0.8924；线性 0.885）
    ("在统一配置下，循环退火取得 0.888 的综合得分，为有效策略，优于线性退火与无退火配置。",
     "在统一配置下，循环退火取得 0.892 的综合得分，优于线性退火的 0.885，是有效策略。"),
]

for old, new in PATCHES:
    cnt = s.count(old)
    if cnt != 1:
        print("!! 原串出现 %d 次，非 1：%s" % (cnt, old[:60]))
        sys.exit(1)
    s = s.replace(old, new)

with open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已应用 %d 处替换" % len(PATCHES))
print("备份:", BAK)
