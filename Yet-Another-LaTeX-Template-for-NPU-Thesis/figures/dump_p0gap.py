# -*- coding: utf-8 -*-
"""打印 p0_gap 与统计检验结果，用于核对判据层/分组差距表。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)


def show(obj, depth=0, maxd=3):
    pad = "  " * depth
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, (dict, list)):
                if depth < maxd:
                    print("%s%s: %s(%d)" % (pad, k, type(v).__name__, len(v)))
                    show(v, depth + 1, maxd)
                else:
                    print("%s%s: %s(%d)" % (pad, k, type(v).__name__, len(v)))
            else:
                print("%s%s = %s" % (pad, k, str(v)[:72]))
    elif isinstance(obj, list):
        for i, v in enumerate(obj[:6]):
            if isinstance(v, dict):
                kv = {kk: (round(vv, 4) if isinstance(vv, float) else vv)
                      for kk, vv in v.items() if not isinstance(vv, (dict, list))}
                print("%s[%d] %s" % (pad, i, str(kv)[:190]))
        if len(obj) > 6:
            print("%s... 共 %d 项" % (pad, len(obj)))


print("=" * 68)
print("p0_gap_results.json")
show(d["p0_gap_results.json"])
