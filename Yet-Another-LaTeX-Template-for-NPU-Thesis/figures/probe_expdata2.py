# -*- coding: utf-8 -*-
"""定位逐窗分数与机组标签所在字段。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

print("顶层键:", list(d.keys()))

# 找所有 list 长度 > 1000 的字段
hits = []


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            walk(v, path + "/" + k)
    elif isinstance(obj, list):
        if len(obj) > 1000:
            hits.append((path, len(obj), type(obj[0]).__name__))


walk(d)
print("\n长度 >1000 的列表字段：")
for p, n, t in hits[:20]:
    print("  %-58s %8d  %s" % (p, n, t))

# full 的 all_scores 键
if "ablation_gpu0" in d and "full" in d["ablation_gpu0"]:
    a = d["ablation_gpu0"]["full"]["all_scores"]
    print("\nfull/all_scores 键:", list(a.keys()))
    for k, v in a.items():
        print("  %-16s %s  %s" % (k, type(v).__name__, len(v) if isinstance(v, (list, dict)) else v))
