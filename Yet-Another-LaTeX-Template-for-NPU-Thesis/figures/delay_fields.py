# -*- coding: utf-8 -*-
"""检查逐窗字段取值范围，推断退化起点的定义方式。"""
import json
import numpy as np

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

us = d["detection_delay.json"]["unit_scores"]
for u, obj in us.items():
    s = np.asarray(obj["scores"], dtype=float)
    w = np.asarray(obj["wt"], dtype=float)
    t = np.asarray(obj["t_s"], dtype=float)
    print("u%-3s n=%5d  score min/med/max = %.4f / %.4f / %.4f" % (u, len(s), s.min(), np.median(s), s.max()))
    print("      wt  head=%s tail=%s  range=%.2f..%.2f" % (np.round(w[:5], 3), np.round(w[-4:], 3), w.min(), w.max()))
    print("      t_s head=%s tail=%s  range=%.2f..%.2f" % (np.round(t[:5], 3), np.round(t[-4:], 3), t.min(), t.max()))
    print()
