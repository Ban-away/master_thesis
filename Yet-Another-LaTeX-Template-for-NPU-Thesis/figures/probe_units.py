# -*- coding: utf-8 -*-
import io, json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\方案设计\V5\实验数据\all_experiment_data.json"
d = json.load(io.open(P, encoding="utf-8"))
dd = d["detection_delay.json"]
us = dd.get("unit_scores", {})
for k, v in us.items():
    n = len(v.get("scores", []))
    print("unit", k, "windows", n)
print("delays k=1", dd["delays"]["k=1"]["delays"])
