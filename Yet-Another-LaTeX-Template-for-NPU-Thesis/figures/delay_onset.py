# -*- coding: utf-8 -*-
"""确认 t_s 含义，并复算自标定阈值与健康段越线率。"""
import json
import numpy as np

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

DD = d["detection_delay.json"]
us = DD["unit_scores"]
units = [("11", "u11"), ("14", "u14"), ("15", "u15"), ("20", "u20")]

print("全局阈值 = %.6f\n" % DD["threshold"])
print("机组   寿命(s)    t_s值     t_s/寿命")
for u, name in units:
    obj = us[u]
    w = np.asarray(obj["wt"], dtype=float)
    t_s = obj["t_s"]
    life = w.max()
    print("%-6s %9.0f  %-9s %.4f" % (name, life, str(t_s)[:9], (float(t_s) / life if np.isscalar(t_s) else float("nan"))))
