# -*- coding: utf-8 -*-
"""列出所有实验配置名与综合得分，定位 A1/A3/C1/C2 等判据层改进实验。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

rk = d["corrected_ranking.json"]
print("corrected_ranking 条目数:", len(rk))
print()
for it in rk:
    name = it.get("name", "?")
    comp = it.get("composite_5", it.get("composite_8", it.get("composite")))
    print("  %-34s %s" % (name, ("%.4f" % comp) if isinstance(comp, (int, float)) else comp))
