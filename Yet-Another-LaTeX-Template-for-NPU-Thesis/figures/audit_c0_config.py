# -*- coding: utf-8 -*-
"""打印 Chronos-2 主配置的完整 config，确认 W / STR / EP。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, encoding="utf-8") as f:
    d = json.load(f)

for key in ("tsfm_comparison_gpu0.json", "ablation_gpu0.json"):
    sub = d.get(key, {})
    print("\n" + "=" * 60)
    print("[", key, "] 条目:", list(sub.keys())[:8])
    for k, v in sub.items():
        if isinstance(v, dict) and "config" in v:
            cfg = v["config"]
            print("\n ", k)
            print("   config =", cfg)
            print("   composite =", v.get("best_composite"))
            bm = v.get("best_metrics", {})
            if bm:
                print("   auc_late =", bm.get("auc_late"), "| f1 =", bm.get("f1"))
            break
