# -*- coding: utf-8 -*-
"""dump p09 所用的 all_scores 结构，确认 4 聚合 × 6 阈值的字段。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, encoding="utf-8") as f:
    d = json.load(f)

g = d["ablation_gpu0.json"]["full"]["all_scores"]
print("type:", type(g))
if isinstance(g, dict):
    print("keys:", list(g.keys()))
    k0 = list(g.keys())[0]
    print("first key:", k0, "type:", type(g[k0]))
    v = g[k0]
    if isinstance(v, dict):
        print("  subkeys:", list(v.keys()))
        k1 = list(v.keys())[0]
        print("  first sub:", k1, "->", v[k1] if not isinstance(v[k1], (dict, list)) else type(v[k1]))
        if isinstance(v[k1], dict):
            print("  fields:", list(v[k1].keys()))
elif isinstance(g, list):
    print("len:", len(g))
    print("elem0 fields:", list(g[0].keys()))
