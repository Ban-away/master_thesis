# -*- coding: utf-8 -*-
"""探查 all_experiment_data.json 的结构，定位逐窗分数与机组划分。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"

with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)


def outline(obj, path="", depth=0):
    if depth > 2:
        return
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, dict):
                print("%-52s dict(keys=%d)" % (path + "/" + k, len(v)))
                outline(v, path + "/" + k, depth + 1)
            elif isinstance(v, list):
                print("%-52s list(len=%d) head=%s" % (path + "/" + k, len(v), str(v[:3])[:60]))
            else:
                print("%-52s %s = %s" % (path + "/" + k, type(v).__name__, str(v)[:40]))


outline(d)
