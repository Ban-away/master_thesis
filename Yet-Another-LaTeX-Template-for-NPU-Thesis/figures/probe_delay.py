# -*- coding: utf-8 -*-
import io, json, os

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\方案设计\V5\实验数据\all_experiment_data.json"
d = json.load(io.open(P, encoding="utf-8"))
print("TOP KEYS:", list(d.keys())[:30])
for k in d:
    if "delay" in k.lower() or "warm" in k.lower():
        print("\n===", k, "===")
        print(str(d[k])[:1500])
