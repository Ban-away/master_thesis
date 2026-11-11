# -*- coding: utf-8 -*-
"""列出各实验 json 的配置键名与综合得分，用于核对超参敏感性表。"""
import io, json

V5 = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\方案设计\V5"
d = json.load(io.open(V5 + r"\实验数据\all_experiment_data.json", encoding="utf-8"))

for key in ["chronos_universal_gpu0_full.json", "chronos_universal_gpu1_full.json", "chronos_universal_gpu2_full.json", "chronos_universal_gpu1.json"]:
    o = d.get(key, {})
    print("\n=====", key, type(o).__name__, len(o) if hasattr(o, "__len__") else "")
    if isinstance(o, dict):
        for k, v in list(o.items())[:80]:
            if isinstance(v, dict):
                print(f"   {k} | comp={v.get('best_composite')}")
            else:
                print(f"   {k} = {str(v)[:80]}")
