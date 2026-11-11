# -*- coding: utf-8 -*-
"""核对 ablation_gpu0.json 的 composite 字段与论文表 5-10 是否一致（五项 vs 八项）。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, encoding="utf-8") as f:
    d = json.load(f)

ab = d.get("ablation_gpu0.json", {})
print("[ablation_gpu0.json] 顶层键:", list(ab.keys()))
print()

for name, v in ab.items():
    if not isinstance(v, dict):
        print(name, "->", type(v))
        continue
    keys = [k for k in v.keys()]
    print("---", name)
    print("   字段:", keys)
    for ck in ("composite", "composite_5", "composite_8", "best_composite",
               "best_composite_5", "best_composite_8"):
        if ck in v:
            print("   %s = %r" % (ck, v[ck]))
    m = v.get("metrics") or v.get("best_metrics")
    if isinstance(m, dict):
        vals = {k: m[k] for k in ("f1", "auc_late", "auc_full", "acc", "fpr",
                                  "prec", "rec", "fnr") if k in m}
        print("   metrics:", vals)
        # 五项复算
        try:
            c5 = (vals["auc_late"] + vals["auc_full"] + vals["f1"] + vals["acc"]
                  + (1 - vals["fpr"])) / 5
            print("   五项复算 composite_5 = %.6f" % c5)
        except KeyError:
            pass
        # 八项复算
        try:
            c8 = (vals["auc_late"] + vals["auc_full"] + vals["f1"] + vals["acc"]
                  + vals["prec"] + vals["rec"] + (1 - vals["fpr"]) + (1 - vals["fnr"])) / 8
            print("   八项复算 composite_8 = %.6f" % c8)
        except KeyError:
            pass
    print()
