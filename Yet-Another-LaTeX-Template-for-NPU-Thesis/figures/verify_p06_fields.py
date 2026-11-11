# -*- coding: utf-8 -*-
"""核对：fig_p06 改用 best_metrics_5 后，五配置四项指标是否与论文表 5-10 一致。"""
import json, os

DATA = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"
with open(os.path.join(DATA, "ablation_v3_final.json"), encoding="utf-8") as f:
    ab = json.load(f)

ORDER = ["full", "noVAE", "noRecon", "noFiLM", "restoreIN"]
PAPER = {"full": 0.901, "noVAE": 0.891, "noRecon": 0.899, "noFiLM": 0.831, "restoreIN": 0.724}


def c5(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5


print("%-10s %-9s %-9s %-9s %-9s %-9s" % ("配置", "best_metrics", "->c5", "best_metrics_5", "->c5", "论文"))
for k in ORDER:
    a = c5(ab[k]["best_metrics"])
    b = c5(ab[k]["best_metrics_5"])
    print("%-10s %-9.4f %-9.4f %-9.4f %-9.4f %-9.3f  %s" % (
        k, ab[k]["best_metrics"]["f1"], a,
        ab[k]["best_metrics_5"]["f1"], b,
        PAPER[k], "OK" if abs(b - PAPER[k]) < 0.0005 else "MISMATCH"))

print("\n-= 续：best_composite_5 vs best_metrics_5 现算 =")
for k in ORDER:
    print("%-10s %.6f  %.6f  diff=%.2e" % (
        k, ab[k]["best_composite_5"], c5(ab[k]["best_metrics_5"]),
        ab[k]["best_composite_5"] - c5(ab[k]["best_metrics_5"])))
