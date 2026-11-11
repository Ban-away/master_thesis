# -*- coding: utf-8 -*-
"""核对 C-MAPSS FD001 / FD004 的真实 F1 与综合得分（容错版）。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, encoding="utf-8") as f:
    d = json.load(f)

for key in ("cross_dataset_gpu0.json", "cross_dataset_gpu1.json",
            "cross_dataset_gpu2.json", "cross_full_gpu2.json"):
    sub = d.get(key, {})
    if not isinstance(sub, dict):
        continue
    print("\n" + "=" * 58)
    print("[", key, "]")
    for k, v in sub.items():
        if not isinstance(v, dict):
            continue
        print("\n  ", k)
        cfg = v.get("config")
        if isinstance(cfg, dict):
            print("   W=%s STR=%s EP=%s" % (cfg.get("W"), cfg.get("STR"), cfg.get("EP")))
        print("   composite =", v.get("best_composite"))
        bm = v.get("best_metrics")
        if isinstance(bm, dict):
            print("   f1=%s auc_late=%s auc_full=%s acc=%s fpr=%s"
                  % (bm.get("f1"), bm.get("auc_late"), bm.get("auc_full"),
                     bm.get("acc"), bm.get("fpr")))
        else:
            for kk, vv in v.items():
                if kk != "config" and not isinstance(vv, (dict, list)):
                    print("   ", kk, "=", vv)
