# -*- coding: utf-8 -*-
import json
base = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\方案设计\V5\实验数据"
sd = json.load(open(base + r"\seed_results_9seeds.json", encoding="utf-8"))
print("=== seed_results_9seeds.json ===")
print(json.dumps(sd, ensure_ascii=False, indent=1)[:2500])

big = json.load(open(base + r"\all_experiment_data.json", encoding="utf-8"))
print("\n=== all_experiment_data 顶层结构 ===")
def walk(o, depth=0):
    if depth > 2:
        return
    if isinstance(o, dict):
        for k, v in o.items():
            print("  " * depth + f"{k}  ({type(v).__name__})")
            walk(v, depth + 1)
walk(big)
