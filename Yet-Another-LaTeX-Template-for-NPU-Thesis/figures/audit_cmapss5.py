# -*- coding: utf-8 -*-
"""复算 C-MAPSS FD001 / FD004 的综合得分：完整配置与 noFiLM。"""
import json, os

DATA = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"
with open(os.path.join(DATA, "all_experiment_data.json"), encoding="utf-8") as f:
    d = json.load(f)


def c5(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5


for name in ("cross_full_FD001", "cross_full_FD004"):
    e = d["cross_full_gpu2.json"][name]
    print("\n===== %s (dataset=%s) =====" % (name, e.get("dataset")))
    for cfg in ("full", "noFiLM"):
        body = e.get(cfg)
        if not isinstance(body, dict):
            print("  %s: 非 dict (%s)" % (cfg, type(body).__name__)); continue
        print("  %s keys:" % cfg, list(body.keys())[:12])
        comp = body.get("composite")
        print("    composite 字段 = %s" % comp)
        m = body.get("best_metrics")
        if isinstance(m, dict):
            print("    best_metrics -> c5 = %.4f" % c5(m))
            print("      f1=%.4f acc=%.4f fpr=%.4f auc_late=%.4f auc_full=%.4f" % (
                m["f1"], m["acc"], m["fpr"], m["auc_late"], m["auc_full"]))
        else:
            print("    无 best_metrics；顶层数值字段：", {k: v for k, v in body.items() if isinstance(v, (int, float))})
    print("  film_contribution =", e.get("film_contribution"))
