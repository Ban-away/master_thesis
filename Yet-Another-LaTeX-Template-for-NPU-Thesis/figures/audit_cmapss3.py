# -*- coding: utf-8 -*-
"""定位 FD001/FD004 条目并复算综合得分；同时找 noFiLM 变体。"""
import json, os

DATA = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"
with open(os.path.join(DATA, "all_experiment_data.json"), encoding="utf-8") as f:
    d = json.load(f)


def c5(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5


for key in ("cross_dataset_gpu0.json", "cross_dataset_gpu1.json", "cross_dataset_gpu2.json"):
    v = d[key]
    print("\n===== %s (%d 条) =====" % (key, len(v)))
    for k, e in v.items():
        if not isinstance(e, dict):
            continue
        ds = e.get("dataset", "")
        cfg = e.get("config", "")
        print("  %-14s dataset=%-8s config=%-22s best=%s composite=%.4f" % (
            k, ds, cfg, e.get("best_score"), e.get("best_composite", -1)))
        if str(ds) in ("FD001", "FD004"):
            m = e.get("best_metrics", {})
            if m:
                print("      best_metrics -> c5 = %.4f  (f1 %.4f acc %.4f fpr %.4f auc_late %.4f auc_full %.4f)" % (
                    c5(m), m["f1"], m["acc"], m["fpr"], m["auc_late"], m["auc_full"]))
