# -*- coding: utf-8 -*-
"""查看消融实验 json 中的验证集规模字段。"""
import json
import os

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\ablation_v3_final.json"

if not os.path.exists(P):
    print("不存在:", P)
    raise SystemExit

with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = path + "/" + k
            if isinstance(v, (dict, list)):
                walk(v, p)
            elif isinstance(v, (int, float)) and any(
                s in k.lower() for s in ("val", "n_", "count", "window", "sample", "train")
            ):
                print("%-58s %s" % (p, v))


walk(d)
print("=" * 40, "顶层键")
if isinstance(d, dict):
    for k in list(d.keys())[:12]:
        v = d[k]
        print("  %-28s %s" % (k, type(v).__name__))
