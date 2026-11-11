# -*- coding: utf-8 -*-
"""汇总所有跨数据集子集的综合得分，与论文表逐行对照。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

print("论文表 tab:cross-dataset 八行预期：")
print("  .866  .901  .858  .846  .836  .850  .777  .849   均值 0.840 / 0.848\n")

found = {}
for k, v in d.items():
    if not k.startswith("cross"):
        continue
    for sk, sv in v.items():
        if not isinstance(sv, dict):
            continue
        bm = sv.get("best_metrics")
        if isinstance(bm, dict) and "composite" in bm:
            found[sk] = bm["composite"]
        elif "best_composite" in sv:
            found[sk] = sv["best_composite"]

print("结果文件中的子集：")
for sk, val in sorted(found.items()):
    print("  %-18s %.4f" % (sk, val))

print("\n与论文八行最近邻匹配：")
paper = [0.866, 0.901, 0.858, 0.846, 0.836, 0.850, 0.777, 0.849]
for pv in paper:
    best = min(found.items(), key=lambda kv: abs(kv[1] - pv))
    print("  论文 %.3f  ->  %-18s %.4f   差 %.4f" % (pv, best[0], best[1], abs(best[1] - pv)))
