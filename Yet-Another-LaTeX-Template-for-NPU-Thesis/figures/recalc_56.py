# -*- coding: utf-8 -*-
"""从 1-中期考核 最终实验数据复算 5.6 节的自标定数值。"""
import json
import numpy as np

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

dd = d["detection_delay.json"]
print("detection_delay 顶层键:", [k for k in dd.keys() if k != "unit_scores"])
for k, v in dd.items():
    if k != "unit_scores":
        print("  %-22s %s" % (k, str(v)[:200]))

us = dd["unit_scores"]
print("\nunit_scores 机组:", list(us.keys()))
for u, obj in us.items():
    print("  u%-3s 键=%s  n=%d" % (u, list(obj.keys()), len(obj["scores"])))
