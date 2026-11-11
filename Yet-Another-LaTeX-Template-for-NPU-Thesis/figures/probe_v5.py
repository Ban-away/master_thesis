# -*- coding: utf-8 -*-
"""导出 V5 权威实验数值，供逐项与 tex 比对。"""
import io, json

V5 = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\方案设计\V5"
J = V5 + r"\实验数据\all_experiment_data.json"
d = json.load(io.open(J, encoding="utf-8"))


def brief(name, obj, depth=0):
    print("\n==========", name, "==========")
    if isinstance(obj, dict):
        for k, v in list(obj.items())[:40]:
            if isinstance(v, (dict, list)):
                s = json.dumps(v, ensure_ascii=False)
                print(f"  {k}: {s[:300]}")
            else:
                print(f"  {k}: {v}")
    else:
        print(str(obj)[:800])


brief("corrected_ranking", d["corrected_ranking.json"])
brief("holdout_u20", d["holdout_u20_gpu0.json"])

print("\n========== ablation ==========")
ab = d["ablation_gpu0.json"]
for k, v in ab.items():
    if isinstance(v, dict):
        m = v.get("best_metrics", v)
        print(k, "| composite", v.get("best_composite"), "| f1", (m or {}).get("f1"),
              "| auc_late", (m or {}).get("auc_late"), "| auc_full", (m or {}).get("auc_full"),
              "| seed", v.get("seed"))

print("\n========== baselines ==========")
for key in ["baseline_traditional.json", "baseline_dl_gpu0.json", "tsfm_comparison_gpu0.json"]:
    print("--", key)
    o = d[key]
    for k, v in o.items():
        if isinstance(v, dict):
            m = v.get("best_metrics", {})
            print("  ", k, "| comp", v.get("best_composite"), "| f1", m.get("f1"), "| late", m.get("auc_late"), "| full", m.get("auc_full"))

print("\n========== cross_dataset ==========")
for key in ["cross_dataset_gpu0.json", "cross_dataset_gpu1.json", "cross_dataset_gpu2.json"]:
    o = d[key]
    for k, v in o.items():
        if isinstance(v, dict):
            m = v.get("best_metrics", {})
            print(key, k, "| comp", v.get("best_composite"), "| f1", m.get("f1"), "| late", m.get("auc_late"))

print("\n========== cross_full FD001/FD004 ==========")
o = d["cross_full_gpu2.json"]
print(json.dumps(o, ensure_ascii=False)[:1200])
