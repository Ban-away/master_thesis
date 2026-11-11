# -*- coding: utf-8 -*-
"""核验 DL 基线（调参版）与文档口径是否与论文一致。"""
import io, json

V5 = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\方案设计\V5"
d = json.load(io.open(V5 + r"\实验数据\all_experiment_data.json", encoding="utf-8"))

for key in ["baseline_dl_tuned_gpu0.json", "baseline_dl_tuned_gpu1.json", "baseline_dl_tuned_gpu2.json", "baseline_tuned.json", "baseline_tuned_v2.json"]:
    print("\n=====", key)
    o = d.get(key, {})
    if not isinstance(o, dict):
        print(" (not dict)", str(o)[:200])
        continue
    for k, v in o.items():
        if isinstance(v, dict):
            m = v.get("best_metrics", {})
            print(f"  {k:28s} comp={v.get('best_composite')} f1={m.get('f1')} late={m.get('auc_late')} full={m.get('auc_full')} cfg={v.get('config')}")
