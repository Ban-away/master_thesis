# -*- coding: utf-8 -*-
"""打印留出集、跨数据集、gap 分析等结果文件的键与数值。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)


def brief(obj, depth=0, maxd=2):
    pad = "  " * depth
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, (dict, list)) and depth < maxd:
                print("%s%s: %s(%d)" % (pad, k, type(v).__name__, len(v)))
                brief(v, depth + 1, maxd)
            elif isinstance(v, (int, float, str, bool)):
                print("%s%s = %s" % (pad, k, str(v)[:70]))
            else:
                print("%s%s: %s(%d)" % (pad, k, type(v).__name__, len(v)))


for key in ["holdout_u20_gpu0.json", "p0_gap_results.json"]:
    print("=" * 70)
    print(key)
    print("=" * 70)
    brief(d[key], 0, 2)
    print()
