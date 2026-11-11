# -*- coding: utf-8 -*-
"""打印跨数据集各子集与判据层改进的结果。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

for key in ["cross_dataset_gpu0.json", "cross_full_gpu2.json"]:
    print("=" * 68)
    print(key, " 顶层键:", list(d[key].keys())[:14])
    obj = d[key]
    # 找形如 {子集名: {...}} 的层
    for k, v in obj.items():
        if isinstance(v, dict) and len(v) >= 5:
            print("\n子集容器的键:", k, " 子集数:", len(v))
            for sk, sv in v.items():
                if isinstance(sv, dict):
                    keys = ["composite", "f1", "auc_late", "auc_full"]
                    vals = []
                    for kk in keys:
                        if kk in sv:
                            vals.append("%s=%.4f" % (kk, sv[kk]))
                    print("  %-14s %s" % (sk, "  ".join(vals)))
                else:
                    print("  %-14s %s" % (sk, sv))
    print()
