# -*- coding: utf-8 -*-
"""验证 best_metrics_5 现算五项是否等于 best_composite_5，判定 p06 该用哪个字段。"""
import json

D = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"
with open(D + r"\all_experiment_data.json", encoding="utf-8") as f:
    g0 = json.load(f)["ablation_gpu0.json"]

def c5(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5

print("%-10s %12s %12s %12s %10s" % ("配置", "bms5现算c5", "best_composite_5", "差值", "best_score_5"))
print("-" * 62)
for name in ("full", "noVAE", "noRecon", "noFiLM", "restoreIN"):
    b = g0[name]
    m5 = b.get("best_metrics_5")
    cc5 = b.get("best_composite_5")
    if isinstance(m5, dict):
        try:
            v = c5(m5)
            print("%-10s %12.6f %12.6f %12.2e %10s" % (name, v, cc5, v - cc5,
                  b.get("best_score_5")))
        except KeyError as e:
            print("%-10s 缺字段 %s" % (name, e))
    else:
        print("%-10s best_metrics_5 不存在" % name)

# 顺便确认 best_metrics_5 的关键指标，用于和图核对
print("\n=== best_metrics_5 明细 ===")
for name in ("full", "noVAE", "noRecon", "noFiLM", "restoreIN"):
    m5 = g0[name].get("best_metrics_5")
    if isinstance(m5, dict):
        keys = ("f1", "auc_late", "auc_full", "acc", "fpr", "prec", "rec")
        print("%-10s %s" % (name, {k: round(m5[k], 6) for k in keys if k in m5}))
        print("           阈值源: %s" % g0[name].get("threshold_source"))
