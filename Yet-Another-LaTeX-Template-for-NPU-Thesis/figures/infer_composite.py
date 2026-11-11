# -*- coding: utf-8 -*-
"""反推 composite_5 的加权公式：用 full 配置的 best_metrics_5 逐项验证。"""
import json
import itertools
import numpy as np

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

m = d["ablation_gpu0.json"]["full"]["best_metrics_5"]
print("full best_metrics_5:")
for k, v in m.items():
    print("  %-22s %s" % (k, v))

target = d["ablation_gpu0.json"]["full"]["best_composite_5"]
print("\nbest_composite_5 =", target)

cand = ["f1", "prec", "rec", "auc_late", "auc_full", "acc", "auc", "auc_full_late"]
avail = [k for k in cand if k in m]
print("可用指标:", avail)

# 尝试常见组合：等权均值
vals = {k: float(m[k]) for k in avail}
print("\n各指标值:", {k: round(v, 4) for k, v in vals.items()})

for r in range(2, len(avail) + 1):
    for combo in itertools.combinations(avail, r):
        mean = np.mean([vals[k] for k in combo])
        if abs(mean - target) < 1e-4:
            print("等权均值命中:", combo, "->", round(mean, 4))
